# Authoria (2026-10-24): Gore's final armor (GORE.esp AAGoreFinalArmor, gore/finalarmor/gorefinalarmor_1.nif; men only).
# Survey (_1, _0 identical): 'OverSkirt' (396 pts, z 31.7-83.3) + 'Chainmail' (360 pts, z 23.3-77.9, hangs below it) = two closed
# low-poly skirt layers all round -> outer / inner, subdivided. 'Belt' comp 0 = band (lower edge ~75.8) rigid, comp 1 = the strap
# hanging at the front left (-77 deg, down to z 62.8) -> belt tip (tail_split). 'Pendant' = 17 chain links hanging at the
# front right (56 deg, z 65-79) ON the over-skirt -> 'ride' (moves with the cloth under it). 'Chain' (links round the belt),
# cuirass, fur, brooch rigid. The author's Pendant / fur shapes carry a 0.0034 rad global-to-skin tilt (smpkit to_world allows it).
# Only Gore's own mod ships this mesh. Run: skill/scripts/rebuild.py <this file> [--install]
MODS = 'C:/1. AUTHORIA/mods/'
WORK = 'C:/1. AUTHORIA/_tools/coat-smp/designs/out/'
STAGE = 'C:/1. AUTHORIA/_tools/coat-smp/designs/stage/gore'
XM = 'SKSE\\Plugins\\hdtSkinnedMeshConfigs\\AuthoriaGore\\'

DESIGN = dict(
    name='GoreFinalArmor', prefix='AGF', title="Gore's final armor (gore/finalarmor/gorefinalarmor) - guard feel",
    stage=STAGE, work=WORK, phys='guard',
    tex_roots=[MODS + 'Gore'],
    install=MODS + 'Authoria - SMP Gore', backups='D:/1. MOD STUFF/- ARR STUFF/coat-smp-backups',
    nrow=7, max_chains=9, chain_spacing=40.0,   # subdivided low-poly layers: <= 80 bones per shape without panels
    row_margin=[1, 1, 1.5, 2, 2.5, 3, 3], leg_zmin=6.0,   # trousers end at z 10.3: cut below them so _0 / _1 keep the same legs
    targets=dict(
        m=dict(
            mode='nif',
            src=MODS + 'Gore/meshes/gore/finalarmor/gorefinalarmor_{}.nif',
            out='meshes/gore/finalarmor/gorefinalarmor_{}.nif',
            xml=XM + 'GoreFinalArmor.xml',
            pieces=[('OverSkirt', 'OverSkirt', None, 'skirt:outer'), ('Chainmail', 'Chainmail', None, 'skirt:inner'),
                    ('BeltTail', 'Belt', ('comps', (1,)), 'belt'), ('Pendant', 'Pendant', None, 'ride')],
            static=('_Cuirass_1', 'Belt', 'Chain', 'HIMBO - Body', 'Fur border', 'Brooch', 'Fur top'), pants='Pants', pants_zmax=80.0, drop=(),
            subdiv=('OverSkirt', 'Chainmail', 'tip'), slits=True,
            sk_belt=75.5, sk_anchor=77.5, ramp=10.0, tail_split=75.5,
            expect={'Belt': {1: 77}},
        ),
    ),
)
