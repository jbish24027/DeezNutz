"""BodySlide-style batch build without the BodySlide GUI (user asked 2026-10-30).
Preset '- Zeroed Sliders -' = every slider at the set's own defaults (small for _0, big for _1); BuildMorphs on -> .tri.
NIF: source bytes with the vertex positions patched inside NiSkinPartition (skinned) / BSTriShape (rigid); normals untouched;
BODYTRI NiStringExtraData appended exactly as BodySlide does. Sources are never modified."""
import os, sys, struct, re, xml.etree.ElementTree as ET
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nifbin as N

BS = chr(92)


def read_osd(path):
    b = open(path, 'rb').read(); o = 12
    magic, ver, n = struct.unpack('<III', b[:12]); out = {}
    for _ in range(n):
        L = b[o]; name = b[o+1:o+1+L].decode('latin1'); o += 1 + L
        c, = struct.unpack('<H', b[o:o+2]); o += 2
        a = np.frombuffer(b, np.dtype([('i', '<u2'), ('v', '<f4', 3)]), c, o); o += c * 14
        out[name] = (a['i'].astype(int), a['v'].astype(float))
    return out


def parse_osp(path):
    root = ET.parse(path).getroot(); sets = []
    for ss in root.iter('SliderSet'):
        of = ss.find('OutputFile')
        S = dict(name=ss.get('name'), folder=ss.find('DataFolder').text, source=ss.find('SourceFile').text,
                 outpath=ss.find('OutputPath').text, outfile=of.text, genw=of.get('GenWeights') == 'true',
                 shapes=[(sh.get('target'), sh.text) for sh in ss.findall('Shape')], sliders=[])
        for sl in ss.findall('Slider'):
            S['sliders'].append(dict(name=sl.get('name'), small=float(sl.get('small')), big=float(sl.get('big')),
                                     invert=sl.get('invert') == 'true', uv=sl.get('uv') == 'true',
                                     data=[(d.get('target'), d.get('local') == 'true', d.text.strip()) for d in sl.findall('Data')]))
        sets.append(S)
    return sets


def write_tri(path, shapes):
    """shapes: [(name, {morph: (idx array, diff (n,3))})] -> 'PIRT' file like BodySlide's (sorted shapes, sorted morphs)."""
    shapes = [(n, {m: d for m, d in ms.items() if len(d[0]) and np.abs(d[1]).max() > 0}) for n, ms in shapes]
    shapes = sorted([s for s in shapes if s[1]], key=lambda s: s[0])
    parts = [b'PIRT', struct.pack('<H', len(shapes))]
    for sname, morphs in shapes:
        e = sname.encode('latin1'); parts.append(bytes([len(e)]) + e + struct.pack('<H', len(morphs)))
        for m in morphs:                           # slider order of the .osp
            idx, d = morphs[m]
            o = np.argsort(idx, kind='stable'); idx, d = idx[o], d[o]
            mult = float(np.abs(d).max()) / 32767.0
            q = np.round(d / mult).astype('<i2')
            keep = (q != 0).any(1)                    # BodySlide drops entries that quantise to zero
            idx, q = idx[keep], q[keep]
            me = m.encode('latin1'); parts.append(bytes([len(me)]) + me + struct.pack('<fH', mult, len(idx)))
            rec = np.zeros(len(idx), dtype=np.dtype([('i', '<u2'), ('v', '<i2', 3)])); rec['i'] = idx; rec['v'] = q
            parts.append(rec.tobytes())
    parts.append(struct.pack('<H', 0))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'wb').write(b''.join(parts))


class Nif:
    def __init__(self, path):
        self.path = path; self.b = open(path, 'rb').read(); self.h = N.parse_header(self.b); B = self.h['blocks']
        self.shape = {}
        for t, o, s in B:
            if t == 'BSTriShape':
                L = N.bstri_layout(self.b, o, s, self.h['bsver'])
                name = self.h['strings'][L['name']]
                sp = None
                if L['skin'] >= 0:
                    d, p = N.skininst_refs(self.b, B[L['skin']][1]); sp = N.skinpart_layout(self.b, B[p][1])
                self.shape.setdefault(name, []).append((L, sp))

    def _layout(self, name):
        (L, sp), = self.shape[name]
        return sp if (sp is not None and sp['nverts']) else L

    def base(self, name):
        lay = self._layout(name)
        a = np.frombuffer(self.b, np.uint8, lay['nverts'] * lay['vsize'], lay['vert_off']).reshape(lay['nverts'], lay['vsize'])
        return a[:, :12].copy().view('<f4').reshape(-1, 3).astype(float)

    def patched(self, newpos):
        buf = bytearray(self.b)
        for name, pos in newpos.items():
            (L, sp), = self.shape[name]
            for lay in ([sp] if sp is not None and sp['nverts'] else []) + ([L] if L['nverts'] else []):
                a = np.frombuffer(buf, np.uint8, lay['nverts'] * lay['vsize'], lay['vert_off']).reshape(lay['nverts'], lay['vsize'])
                a[:, :12] = np.asarray(pos, '<f4').view(np.uint8).reshape(-1, 12)
        return bytes(buf)


def add_bodytri(b, tri_value):
    """append a NiStringExtraData 'BODYTRI' block to the root NiNode (block 0) the way BodySlide does."""
    h = N.parse_header(b); B = h['blocks']
    nl = b.index(b'\n') + 1; o = nl + 4 + 1                # version, endian
    o_uv = o; o += 8                                        # user version, num blocks
    o += 4
    for _ in range(3):
        L = b[o]; o += 1 + L
    o_nt = o; nt, = struct.unpack_from('<H', b, o); o += 2
    types = []
    for _ in range(nt):
        L, = struct.unpack_from('<I', b, o); o += 4; types.append(b[o:o+L].decode('latin1')); o += L
    o_idx = o; nb = len(B); o += 2 * nb + 4 * nb
    o_ns = o
    strings = list(h['strings'])
    ti = types.index('NiStringExtraData') if 'NiStringExtraData' in types else None
    i_name = strings.index('BODYTRI') if 'BODYTRI' in strings else len(strings)
    if i_name == len(strings):
        strings.append('BODYTRI')
    i_val = len(strings); strings.append(tri_value)
    out = bytearray(b[:o_uv + 4])                           # up to and including user version
    out += struct.pack('<I', nb + 1)
    out += b[o_uv + 8:o_nt]
    if ti is None:
        ti = nt; types2 = types + ['NiStringExtraData']
    else:
        types2 = types
    out += struct.pack('<H', len(types2))
    for t in types2:
        e = t.encode('latin1'); out += struct.pack('<I', len(e)) + e
    idx = list(struct.unpack_from('<%dH' % nb, b, o_idx)) + [ti]
    sizes = list(struct.unpack_from('<%dI' % nb, b, o_idx + 2 * nb)) + [8]
    t0, off0, sz0 = B[0]
    assert t0 == 'NiNode'
    sizes[0] += 4
    out += struct.pack('<%dH' % (nb + 1), *idx)
    out += struct.pack('<%dI' % (nb + 1), *sizes)
    out += struct.pack('<II', len(strings), max(len(s) for s in strings))
    for s in strings:
        e = s.encode('latin1'); out += struct.pack('<I', len(e)) + e
    o_g = o_ns + 8
    for _ in range(len(h['strings'])):
        L, = struct.unpack_from('<I', b, o_g); o_g += 4 + L
    ng, = struct.unpack_from('<I', b, o_g)
    out += b[o_g:o_g + 4 + 4 * ng]
    end_hdr = o_g + 4 + 4 * ng
    assert end_hdr == B[0][1], (end_hdr, B[0][1])
    rb = b[off0:off0 + sz0]
    nextra, = struct.unpack_from('<I', rb, 4)
    rb2 = rb[:4] + struct.pack('<I', nextra + 1) + rb[8:8 + 4 * nextra] + struct.pack('<i', nb) + rb[8 + 4 * nextra:]
    out += rb2
    last_end = B[-1][1] + B[-1][2]
    out += b[off0 + sz0:last_end]
    out += struct.pack('<ii', i_name, i_val)
    out += b[last_end:]
    return bytes(out)


def build(S, shapedata, out_root, preset=None, log=print):
    """preset: {slider: (small, big)} overrides; default = the set's own small/big."""
    preset = preset or {}
    folder = os.path.join(shapedata, S['folder'])
    nif = Nif(os.path.join(folder, S['source']))
    osds = {}

    def diff(ref):
        f, key = ref.split(BS, 1)
        if f not in osds:
            osds[f] = read_osd(os.path.join(folder, f))
        return osds[f].get(key)
    sh_names = {t: n for t, n in S['shapes']}
    base = {n: nif.base(n) for t, n in S['shapes'] if n in nif.shape}
    missing = [n for t, n in S['shapes'] if n not in nif.shape]
    if missing:
        log('  NOTE shapes listed but not in nif: %s' % missing)
    morphs = {}
    plan = []
    for sl in S['sliders']:
        for target, local, ref in sl['data']:
            d = diff(ref)
            if d is None:
                raise KeyError('no osd entry %s' % ref)
            if sl['uv']:
                continue
            plan.append((sl, target, d))
            if len(d[0]):
                morphs.setdefault(target, {})[sl['name']] = d
    outdir = os.path.join(out_root, S['outpath'])
    os.makedirs(outdir, exist_ok=True)
    rel = re.sub(r'^meshes' + re.escape(BS), '', S['outpath'], flags=re.I) + BS + S['outfile'] + '.tri'
    stats = {}
    for wt in (('0', 'small'), ('1', 'big')) if S['genw'] else (('', 'big'),):
        newpos = {n: p.copy() for n, p in base.items()}
        for sl, target, (idx, dv) in plan:
            v = preset.get(sl['name'], (sl['small'], sl['big']))[0 if wt[1] == 'small' else 1]
            if sl['invert']:
                v = 100 - v
            if v == 0 or not len(idx):
                continue
            n = sh_names[target]
            if n in newpos:
                newpos[n][idx] += dv * (v / 100.0)
        b = add_bodytri(nif.patched(newpos), rel)
        fn = os.path.join(outdir, S['outfile'] + ('_' + wt[0] if wt[0] != '' else '') + '.nif')
        open(fn, 'wb').write(b)
        stats[wt[0]] = sum(int((np.abs(newpos[n] - base[n]).max(1) > 1e-9).sum()) for n in base)
    tri_shapes = [(sh_names[t], m) for t, m in morphs.items()]
    write_tri(os.path.join(outdir, S['outfile'] + '.tri'), tri_shapes)
    return stats, len(tri_shapes)
