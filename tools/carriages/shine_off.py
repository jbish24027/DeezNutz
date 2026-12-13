"""Carriage wood shine off (2026-10-22). User: "fix the carriage wood (remove the shine, keep the Skyking wood)".
The Skyking material grafted onto every carriage (skyking_ac_sc.py, snazzy_skyking.py) is an EnvironmentMap shader
(glossiness 80, dynamic1pxcubemap + _m mask); under Community Shaders' dynamic cubemaps it reads bleached white-grey.
Every shape whose diffuse is a Skyking carriage texture (or the farmhouse wood wall on the static prisoner cart) gets a
Default shader: type 0, Environment_Mapping flag cleared, the trailing env-map-scale float dropped. Textures, specular,
vertex colours and everything else stay byte-identical. Metal, lanterns, weapons and horse eyes keep their shine.
usage: python -I shine_off.py <mod root> [--write]   (dry run by default)"""
import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nifmat import Doc, shapes, raw_types, tobytes_ordered

WOOD = ('textures\\skyking\\carriage\\', 'textures\\architecture\\farmhouse\\woodwall01')
ENV_MAPPING = 0x80          # SLSF1 Environment_Mapping
TAIL = 60                   # texture set ref .. lighting effect 2 (SSE stream 100), then the type-specific data


def fix(path, write):
    d = Doc(path); types = raw_types(path); done = set()
    for s in shapes(d):
        if s['s']['stype'] != 1 or not s['tex0'].startswith(WOOD) or s['sh'] in done:
            continue
        t, b = d.blocks[s['sh']]
        assert len(b) == s['s']['tso'] + TAIL + 4, (path, s['name'], len(b))      # EnvironmentMap: one float (env map scale)
        nb = bytearray(b[:-4])
        struct.pack_into('<I', nb, 0, 0)
        struct.pack_into('<I', nb, s['s']['f1o'], s['s']['f1'] & ~ENV_MAPPING)
        d.blocks[s['sh']] = [t, nb]; done.add(s['sh'])
    if done and write:
        before = Doc(path)
        open(path, 'wb').write(tobytes_ordered(d, types))
        after = Doc(path)
        assert len(after.blocks) == len(before.blocks) and after.strings == before.strings
        for i, ((ta, ba), (tb, bb)) in enumerate(zip(before.blocks, after.blocks)):
            assert ta == tb
            if i not in done:
                assert ba == bb, (path, i, ta)
        for s in shapes(after):
            if s['sh'] in done:
                assert s['s']['stype'] == 0 and not s['s']['f1'] & ENV_MAPPING
    return len(done)


if __name__ == '__main__':
    root, write = sys.argv[1], '--write' in sys.argv
    files = shaders = 0
    for dp, _, fs in os.walk(root):
        for f in fs:
            if f.lower().endswith('.nif'):
                n = fix(os.path.join(dp, f), write)
                files += bool(n); shaders += n
    print('%s: %d meshes, %d shader blocks set to Default' % ('WROTE' if write else 'dry run', files, shaders))
