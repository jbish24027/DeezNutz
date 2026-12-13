# Authoria (2026-10-23): PILOT of the guard feel (user: the HDT-SMP Hold Guard / Militiaman patch, Nexus 195650, is "how most
# things should behave including mens outfits - all in output not bodyslide projects"). Monk Robes = Eldawyn's green Hooded
# Robes (MonkRobesColorGreenAA: clothes/monk/monkrobes_1 / monkrobes_f_1). Men (HIMBO) + women 3BA + women UBE, built straight
# on the finished meshes that win today:
#   men  : HIMBO Vanilla Armors                         (same source as robe_monkrobes2.py, round 2 of 10-18)
#   f3   : CBBE 3BA Vanilla Outfits Redone - Prebuilt   (3BA; no physics before)
#   fu   : Authoria - Bodyslide Output - UBE 2.9.10     (UBE; a later BodySlide build of it is shadowed by this mod - rebuild here)
# Women's mesh (both bodies, same topology): 'robes' comp 0 = robe front island 89 (1036) / back 1334 (484) shoulders -> floor
# (z 6), inner hem 928 (18); sleeves 651 / 794 hang to z 68 at +-90 deg (left out by island); comps 1-6 = the sash + buttons
# hanging at the front left (z 41-73) -> pendants as on the men's. Body shape = neck / feet only ('3BA' / 'BaseShape'): legs from
# the body mesh that wins (3BA: Authoria - Bodyslide Output - 3BA; UBE: Authoria - Bodyslide Output - UBE femalebody_tangent).
# Run: skill/scripts/rebuild.py <this file> [m f3 fu] [--install]
MODS = 'C:/1. AUTHORIA/mods/'
WORK = 'C:/1. AUTHORIA/_tools/coat-smp/designs/out/'
STAGE = 'C:/1. AUTHORIA/_tools/coat-smp/designs/stage/m'
XM = 'SKSE\\Plugins\\hdtSkinnedMeshConfigs\\AuthoriaVanillaCoats\\'
H = MODS + 'Highly Improved Male Body Overhaul -HIMBO- Vanilla Armors/meshes/'
F3 = MODS + 'CBBE 3BA Vanilla Outfits Redone - Prebuilt/meshes/'
FU = MODS + 'Authoria - Bodyslide Output - UBE 2.9.10/meshes/'
MALE = dict(nif=MODS + 'Highly Improved Male Body Overhaul -HIMBO-/meshes/actors/character/character assets/malebody_{}.nif', shape='HIMBO - Body HP')
BODY3 = dict(nif=MODS + 'Authoria - Bodyslide Output - 3BA/meshes/actors/character/character assets/femalebody_{}.nif', shape='3BA')
BODYU = dict(nif=MODS + 'Authoria - Bodyslide Output - UBE/meshes/!UBE/Body/femalebody_tangent_{}.nif', shape='BaseShape')
SEL_M = ('islands', 0, {4120: 2187, 1838: 801, 1219: 58}, (), 76.0)
SEL_F = ('islands', 0, {89: 1036, 1334: 484, 928: 18}, (), 76.0)
COMMON = dict(subdiv=(), sk_belt=72.0, sk_anchor=74.0, ramp=10.0, slits=False, panels=2, ground_z=-1.5, drop=(), pants=None)

DESIGN = dict(
    name='GMonkRobes2', prefix='AMR2', title='Monk Robes (clothes/monk/monkrobes) - guard feel',
    stage=STAGE, work=WORK, phys='guard',
    tex_roots=[MODS + 'Highly Improved Male Body Overhaul -HIMBO- Vanilla Armors', MODS + 'CBBE 3BA Vanilla Outfits Redone - Prebuilt',
               MODS + 'Authoria - Bodyslide Output - UBE 2.9.10'],
    install=MODS + 'Authoria - SMP Vanilla Coats', backups='D:/1. MOD STUFF/- ARR STUFF/coat-smp-backups',
    max_chains=12, chain_spacing=30.0, leg_zmin=6.0,
    pendant_share=0.8,
    pendant_def=dict(mass=0.35, inertia=4.5, lin=0.45, ang=0.45, friction=0.0, wind=0.0),
    pendant_lim=dict(lo=(-0.35, -0.25, -0.2), hi=(0.0, 0.25, 0.2), lin=0.0, astiff=14),
    lining_all=True, nrow=7, row_margin=[1, 1, 1.5, 2, 2.5, 3, 3],
    targets=dict(
        m=dict(mode='nif', src=H + 'clothes/monk/monkrobes_{}.nif', out='meshes/clothes/monk/monkrobes_{}.nif', xml=XM + 'MonkRobes2M.xml',
               pieces=[('Robe', 'robes', SEL_M, 'skirt:outer'), ('Sash', 'robes', ('comps', (1, 2, 3, 4, 5, 6)), 'pendants')],
               static=('robes', 'HIMBO - Body'), legs_body=MALE, expect={0: 4074, 1: 345, 2: 309}, **COMMON),
        f3=dict(mode='nif', src=F3 + 'clothes/monk/monkrobes_f_{}.nif', out='meshes/clothes/monk/monkrobes_f_{}.nif', xml=XM + 'MonkRobes2F3.xml',
                pieces=[('Robe', 'robes', SEL_F, 'skirt:outer'), ('Sash', 'robes', ('comps', (1, 2, 3, 4, 5, 6)), 'pendants')],
                static=('robes', '3BA'), legs_body=BODY3, expect={0: 1848, 1: 49, 2: 39}, **COMMON),
        fu=dict(mode='nif', src=FU + '!UBE/clothes/monk/monkrobes_f_{}.nif', out='meshes/!UBE/clothes/monk/monkrobes_f_{}.nif', xml=XM + 'MonkRobes2FU.xml',
                pieces=[('Robe', 'robes', SEL_F, 'skirt:outer'), ('Sash', 'robes', ('comps', (1, 2, 3, 4, 5, 6)), 'pendants')],
                static=('robes', 'BaseShape'), legs_body=BODYU, expect={0: 1848, 1: 49, 2: 39}, **COMMON),
    ),
)
