"""Reborn 3BA SMP armour (built by bsbuild.py) -> UBE 2.0 (the !UBE lane), 2026-10-30.
Same garment move as convert_ube.py (DayOnly's 3BA->UBE field, cleared off the UBE body, UBE slider .tri), but for meshes
that carry a Hair/Cloth-physics rig:
  - body pieces ('3BA*') are dropped and the in-game UBE body ('BaseShape') is kept where they were;
  - proxy shapes (collision/driver, 'XXX Legs Front' ...) move with the field but keep their weights, no clearing, no morphs;
  - garment shapes that use only skeleton bones are re-skinned from the UBE body; garment shapes that use rig bones
    ('WAL Skirt00 1' ...) keep their own weights (the rig drives them);
  - every non-skeleton node of the source (the rig chains) is recreated under the same parent, the HDT xml string is carried.
usage: python -I convert_ube_smp.py <3BA _1.nif> <out mesh dir> <tri data path> <hdt xml path>"""
import os, sys, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\cnf-convert")
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\coat-smp\skill\scripts")
import bslib as B
from smpkit import core as C
import convert_ube as U
from convert_f3ba import vnormals, write_tri, neighbours, smooth_field, BA3_NIF

PELV = 'NPC Pelvis [Pelv]'
PROXY_RE = re.compile(r'^([A-Z]{3} [A-Z]|SoS )')


from pyn.nifconstants import NO_SHADER_REF


def has_shader(G):
    return G.s.properties.shaderPropertyID not in (NO_SHADER_REF, 0xFFFFFFFF, -1)


def kind(name):
    if name == 'VirtualGround': return 'ground'
    if name.startswith('3BA'): return 'body'
    if PROXY_RE.match(name): return 'proxy'
    return 'garment'


def main(src1, out_dir, tri_rel, hdt, log=print):
    stem = os.path.basename(src1)[:-6]
    skel3 = B.skeleton_G(C)
    nif, shapes = C.load(src1)
    C.to_world(shapes)
    names = {s.name for s in shapes}
    # --- rig nodes (everything that is not a skeleton bone, the root or a shape)
    cust = {}
    for k, nd in nif.nodes.items():
        if k in skel3 or k == nif.rootName or k in names: continue
        cust[k] = (C.tb2m(nd.global_transform), getattr(nd.parent, 'name', None))
    log('  rig nodes: %d' % len(cust))
    # --- UBE data
    _, zs = C.load(U.UBE_ZERO); zero, _ = B.bind_pose(C, zs[0], skel3)
    game = {}
    for w in '01':
        _, gs = C.load(U.UBE_GAME % w); game[w] = gs[0]
    ub = game['1']; up = {w: B.bind_pose(C, game[w], skel3)[0] for w in '01'}
    ut = ub.tris; un = vnormals(up['1'], ut)
    skel = dict(skel3)
    skel.update({nm: np.linalg.inv(C.tb2m(xf)) for nm, xf in ub.s2b.items()})
    if PELV in skel3:
        log('  pelvis moved 3BA -> UBE skeleton by %.3f' % np.abs(skel[PELV][:3, 3] - skel3[PELV][:3, 3]).max())
    fz = np.load(os.path.join(r"C:\1. AUTHORIA\_tools\cnf-convert", 'ube_field_vox.npz')); FP, FD = fz['P'], fz['D']
    _, b3 = C.load(BA3_NIF); body3 = next(s for s in b3 if s.name == '3BA'); C.to_world([body3])
    j3 = B.knn(zero, body3.pos, 1)[1][:, 0]; bb_move = zero[j3] - body3.pos
    sliders = U.ube_sliders(len(zero))
    ub_bones = set(ub.s2b)
    bn3 = vnormals(body3.pos, body3.tris)

    def field_move(G):
        gp3 = G.pos
        d, j = B.knn(FP, gp3, 12)
        wv = np.where(d < U.FIELD_R, 1.0 / np.maximum(d, 0.1) ** 2, 0.0)
        cover = wv.sum(1) > 0
        fmove = np.einsum('nk,nkc->nc', wv, FD[j]) / np.maximum(wv.sum(1, keepdims=True), 1e-9)
        bmove, _ = B.transfer(body3.pos, bb_move, gp3, k=10)
        move = np.where(cover[:, None], fmove, bmove)
        move = smooth_field(move, neighbours(len(gp3), G.tris), 4)
        return gp3 + move, move, cover

    done = []                                              # (G, kind, base position at UBE weight-1 pose minus pres1, weights, morphs, pres, s2b)
    for G in shapes:
        k = kind(G.name)
        if k == 'body': continue
        if k == 'ground':
            done.append((G, k, G.pos.copy(), [C.top4(w) for w in G.w], None, None, dict(G.s2b))); continue
        gp, move, cover = field_move(G)
        custom_bones = [b for b in G.bones if b not in skel3]
        reskin = (k == 'garment') and not custom_bones
        feet = gp[:, 2] < 13.0
        if k == 'garment' and custom_bones:
            log('  %-24s rig garment %5d pts, field move only (mean %.2f max %.2f)' % (G.name, len(gp), np.linalg.norm(move, axis=1).mean(), np.linalg.norm(move, axis=1).max()))
        elif k == 'garment':
            # keep the clearance the author gave this layer over the 3BA body (capped at CLEAR) instead of a fixed push, so
            # layers that sit tight on each other (pants under a skirt) are not pushed through one another
            d3, j3b = B.knn(body3.pos, G.pos, 1); d3 = d3[:, 0]; j3b = j3b[:, 0]
            depth3 = np.einsum('ij,ij->i', G.pos - body3.pos[j3b], bn3[j3b])
            target = np.minimum(depth3, U.CLEAR)
            d1, j1 = B.knn(up['1'], gp, 1); d1 = d1[:, 0]; j1 = j1[:, 0]
            depth = np.einsum('ij,ij->i', gp - up['1'][j1], un[j1])
            push = np.where((d1 < 4.0) & (d3 < 4.0) & ~feet, np.maximum(target - depth, 0.0), 0.0)
            gp = gp + un[j1] * push[:, None]
            log('  %-24s garment %5d pts, field covers %d, move mean %.2f max %.2f, pushed %d (max %.2f), %s' % (
                G.name, len(gp), cover.sum(), np.linalg.norm(move, axis=1).mean(), np.linalg.norm(move, axis=1).max(),
                (push > 0).sum(), push.max(), 'reskinned from UBE body' if reskin else 'own weights'))
        else:
            log('  %-24s proxy   %5d pts, move mean %.2f max %.2f' % (G.name, len(gp), np.linalg.norm(move, axis=1).mean(), np.linalg.norm(move, axis=1).max()))
        if reskin:
            dw, jw = B.knn(up['1'], gp, 4)
            wv = 1.0 / np.maximum(dw, 0.05) ** 2; wv /= wv.sum(1, keepdims=True)
            gw = []
            for i in range(len(gp)):
                if feet[i]:
                    gw.append(C.top4(G.w[i])); continue
                acc = {}
                for kk in range(4):
                    for bnm, x in ub.w[jw[i, kk]].items(): acc[bnm] = acc.get(bnm, 0) + x * wv[i, kk]
                gw.append(C.top4(acc))
            s2b = dict(ub.s2b)
            for b in {b for w in gw for b in w}:
                if b not in s2b and b in G.s2b: s2b[b] = G.s2b[b]
        else:
            gw = [C.top4(w) for w in G.w]
            s2b = dict(G.s2b)
            for b in G.bones:
                if b in ub_bones: s2b[b] = ub.s2b[b]
        dm, jm = B.knn(zero, gp, 6)
        wm = 1.0 / np.maximum(dm, 0.05) ** 2; wm /= wm.sum(1, keepdims=True)
        pres = {w: np.einsum('nk,nkc->nc', wm, (up[w] - zero)[jm]) for w in '01'}
        gmorph = {nm: np.einsum('nk,nkc->nc', wm, arr[jm]) for nm, arr in sliders.items()} if k == 'garment' else None
        done.append((G, k, gp - pres['1'], gw, gmorph, pres, s2b))
    # --- UBE skin where the 3BA body pieces were
    bodies = [s for s in shapes if kind(s.name) == 'body']
    keep_t = np.zeros(len(ut), bool)
    if bodies:
        sp = np.vstack([s.pos + B.transfer(body3.pos, bb_move, s.pos, k=6)[0] for s in bodies])
        keep_t = (B.knn(sp, up['1'], 1)[0][:, 0] < U.SKIN_MARGIN)[ut].any(1)
    if keep_t.any():
        import visible as V
        band = np.zeros(len(zero), bool); band[np.unique(ut[keep_t])] = True
        band &= (up['1'][:, 2] > 50.0) & (up['1'][:, 2] < 78.0)
        vis = np.zeros(len(zero), bool)
        for G, k, g0, gw, gm, pr, s2b in done:
            if k == 'garment': vis |= V.visible_mask(up['1'], g0 + pr['1'], np.asarray(G.tris), band)
        keep_t &= ~vis[ut].any(1)
        log('  dropped UBE skin showing through at the hips: %d points' % vis.sum())
    vk = np.unique(ut[keep_t]); rm = -np.ones(len(zero), int); rm[vk] = np.arange(len(vk))
    log('  UBE skin: kept %d of %d triangles (%d body pieces replaced)' % (keep_t.sum(), len(ut), len(bodies)))
    # --- write
    os.makedirs(out_dir, exist_ok=True)
    for w in '01':
        out = os.path.join(out_dir, stem + '_' + w + '.nif')
        W = C.Writer(nif, out); W.skel_G = dict(skel)
        W.custom_G = {k: v[0] for k, v in cust.items()}; W.parent = {k: v[1] for k, v in cust.items()}
        if cust and not os.environ.get('DBG_NOCUST'):
            if PELV not in W.out.nodes: W.out.add_node(PELV, C.m2tb(W.skel_G[PELV]), W.out.root)
            order = sorted(cust, key=lambda n: (len(chain(cust, n)), n))
            for nm in order:
                G_, par = cust[nm]
                if par not in W.out.nodes:
                    if par in cust: raise RuntimeError('parent order ' + nm)
                    W.out.add_node(par, C.m2tb(W.skel_G[par]), W.out.root)
                Gp = cust[par][0] if par in cust else W.skel_G[par]
                W.out.add_node(nm, C.m2tb(np.linalg.inv(Gp) @ G_), W.out.nodes[par])
        for G, k, g0, gw, gmorph, pres, s2b in done:
            if os.environ.get('DBG_KINDS') and k not in os.environ['DBG_KINDS'].split(','): continue
            pos = g0 if pres is None else g0 + pres[w]
            W.emit(G.name, pos, G.uv, G.norm, G.tris, G.s.flags, C.part_ids(G, [G]), gw, s2b,
                   shader_from=G if has_shader(G) else None)
        if len(vk) and not os.environ.get('DBG_NOBASE'):
            W.emit('BaseShape', up[w][vk], ub.uv[vk], ub.norm[vk] if ub.norm is not None else None, rm[ut[keep_t]],
                   game[w].s.flags, C.part_ids(ub, [ub])[keep_t], [ub.w[i] for i in vk], ub.s2b, shader_from=game[w])
        if hdt and not os.environ.get('DBG_NOEXTRA'):
            C.NiStringExtraData.New(W.out, name='HDT Skinned Mesh Physics Object', string_value=hdt, parent=W.out.root)
        if not os.environ.get('DBG_NOEXTRA'): C.NiStringExtraData.New(W.out, name='BODYTRI', string_value=tri_rel, parent=W.out.root)
        W.out.save(); log('  wrote %s' % out)
    tri = [(G.name, gm) for G, k, g0, gw, gm, pr, s2b in done if gm is not None] + \
          ([('BaseShape', {nm: a[vk] for nm, a in sliders.items()})] if len(vk) else [])
    write_tri(os.path.join(out_dir, stem + '.tri'), tri)
    log('  wrote %s.tri (%d shapes)' % (stem, len(tri)))


def chain(cust, n):
    c = []
    while n in cust:
        c.append(n); n = cust[n][1]
    return c


if __name__ == '__main__':
    main(*sys.argv[1:5])
