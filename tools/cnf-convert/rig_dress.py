"""Helga-style cloth rig on the converted Northern Folk dresses (3BA + UBE), reusing the 2026-10-18 robe SMP builder
(_tools\\robe-smp\\build_robes.py: 12-column grid under NPC Pelvis, cloth below the hip, sleeves stay on the arms,
invisible thigh/calf ring colliders sized from the matching body). Point positions are never changed, so the .tri
morph files written by the converters stay valid.
usage: python -I rig_dress.py <staged mods root> <out mods root>"""
import os, sys, json, xml.dom.minidom as md
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\robe-smp")
sys.path.insert(0, r"C:\1. AUTHORIA\_tools\magic-pariah-mm-rig")
import build_robes as R
import importlib.util as _u
_sp = _u.spec_from_file_location('robe_make_xml', os.path.join(r'C:\1. AUTHORIA', '_tools', 'robe-smp', 'make_xml.py')); X = _u.module_from_spec(_sp); _sp.loader.exec_module(X)

XML = r"meshes\authoria cnf smp\hardanger dress f.xml"
F3BA_BODY = r"C:\1. AUTHORIA\mods\Authoria - Bodyslide Output - 3BA\meshes\actors\character\character assets\femalebody_%s.nif"
UBE_BODY = r"C:\1. AUTHORIA\mods\Authoria - Bodyslide Output - UBE\meshes\!UBE\Body\femalebody_tangent_%s.nif"
TARGETS = [
    ('f3ba', r"meshes\clothes\maidendressesofnorway\viking\Hardanger\Viking_Hardanger_black_f", ['BlackSmithTorso'], ('file', F3BA_BODY, None)),
    ('ube', r"meshes\!UBE\clothes\maidendressesofnorway\viking\Hardanger\Viking_Hardanger_black_f", ['BlackSmithTorso'], ('file', UBE_BODY, None)),
]

def helga_collision(text):
    """3rd look (user 22 Oct: "skirt basically the same"): triangle legs vs point skirt still let the skirt through.
    Copy the Helga dress recipe the user's game already shows working (Fuse00 Helga_Dress.xml): legs are the POINT
    shape (spheres, margin 0.8 there; 1.2 here because our ring tube is sparser than her pants mesh), the skirt is the
    TRIANGLE shape, margin 0.2, penetration -0.3 (its faces point outward, legs push from inside), no weight filter."""
    import re
    i = text.index('<per-triangle-shape name="%s">' % R.COLL); j = text.index('</per-triangle-shape>', i) + len('</per-triangle-shape>')
    legs = text[i:j].replace('per-triangle-shape', 'per-vertex-shape')
    legs = re.sub(r'<margin>[^<]*</margin>', '<margin>1.2</margin>', legs)
    legs = re.sub(r'\s*<penetration>[^<]*</penetration>', '', legs)
    text = text[:i] + legs + text[j:]
    i = text.index('<per-vertex-shape name="BlackSmithTorso">'); j = text.index('</per-vertex-shape>', i) + len('</per-vertex-shape>')
    sk = text[i:j].replace('per-vertex-shape', 'per-triangle-shape')
    sk = re.sub(r'<margin>[^<]*</margin>', '<margin>0.2</margin>', sk)
    sk = re.sub(r'<penetration>[^<]*</penetration>', '<penetration>-0.3</penetration>', sk)
    sk = re.sub(r'\s*<weight-threshold [^>]*>[^<]*</weight-threshold>', '', sk)
    text = text[:i] + sk + text[j:]
    assert text.count('<per-triangle-shape name="BlackSmithTorso">') == 1 and text.count('<per-vertex-shape name="%s">' % R.COLL) == 1
    return text


if __name__ == '__main__':
    stage, out = sys.argv[1], sys.argv[2]
    R.MODS = stage
    rep = []
    for mod, base, cloth, body in TARGETS:
        print('===', mod, base)
        rig, rows, r = R.build(os.path.join(out, mod), mod, base, cloth, body, XML, 'robe', print)
        rep += r
    X.SHAPES = {XML: (['BlackSmithTorso'], R.ROBE_ROWS, 'Northern Folk Hardanger dress')}
    bones = sorted({b for f in rep for b in f['bones'] if not b.startswith(R.PREFIX + '_')})
    text = X.xml_text(XML, bones)
    # legs stay under this skirt (user 22 Oct): slimmer collider margin so the skirt does not rest on the knee rings
    # 2nd look (user 22 Oct: "skirt just swishing through legs, NO collision"): two point shapes never collide in SMP.
    # The shared robe builder now writes the leg rings as a solid per-TRIANGLE tube against the per-vertex cloth.
    assert '<per-triangle-shape name="%s">' % R.COLL in text, 'robe make_xml no longer writes the triangle leg tube'
    i = text.index('<per-triangle-shape name="%s">' % R.COLL); j = text.index('<margin>1.5</margin>', i)
    text = text[:j] + '<margin>0.8</margin>' + text[j + len('<margin>1.5</margin>'):]
    text = helga_collision(text)
    md.parseString(text.encode('utf-8'))
    for mod in ('f3ba', 'ube'):
        p = os.path.join(out, mod, XML); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8', newline='\r\n').write(text)
    json.dump(rep, open(os.path.join(out, 'rig_report.json'), 'w'), indent=1)
    print('xml bones', text.count('<bone name='), 'constraints', text.count('<generic-constraint bodyA='))
