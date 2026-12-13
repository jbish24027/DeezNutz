# Authoria (2026-10-24): cloth physics on the MEN's Clothes of the Northern Folk outfits that CNF - Immersive Distribution's
# SkyPatcher INIs hand to men (61 men, 41 meshes, 20 geometry families; Hardanger Black men's already done in
# guard_cnf_hardanger_m.py). User: "the jacket from NORTHERN FOLKS THAT IS ASSIGNED" (Olfrid) -> "do physics for all 19 men's
# Northern Folk cuts, Olfrid's first". Coat builder, guard feel (vanilla_clothes.PHYS_COAT). Sources = the ORIGINAL CNF meshes
# (they win today; no HIMBO conversion yet - a later conversion must be rebuilt through this file). Output -> Authoria - SMP
# Vanilla Coats (outranks CNF), staged in stage/cnfm. Colour variants of one cut share geometry: one design each, same numbers.
# Run:  python skill/scripts/coat/rebuild_coat.py <this file> <design ...|all> --bodies=m
# Runs with build_coat_rig.py's names in scope (PHYS_FLOW, ..., os, np).
HERE = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, '/') + '/'
MODS = 'C:/1. AUTHORIA/mods/'
BACKUPS = 'D:/1. MOD STUFF/- ARR STUFF/coat-smp-backups/'
WORK = HERE + 'out/'
PRESET = None
CNF = MODS + 'Clothes of the Northern Folk/meshes/'
TEX_ROOTS = [MODS + 'Clothes of the Northern Folk']
STAGE_M = HERE + 'stage/cnfm/'
STAGE_F = HERE + 'stage/f/'
STAGE = STAGE_F
MOD_M = MODS + 'Authoria - SMP Vanilla Coats/'
MOD_F = None
XM = 'SKSE\\Plugins\\hdtSkinnedMeshConfigs\\AuthoriaNorthernFolk\\'
B = 'clothes/MaidenDressesofNorway/'

# guard feel, the same numbers as the vanilla coats (vanilla_clothes.py 2026-10-23)
_GL = lambda out, side, tw, k, s, ls: dict(lo=(-out, -side, -tw), hi=(0.02, side, tw), lin=0.0, stiff=(k, k, k),
                                           llo=(0, 0, -s), lhi=(0, 0, round(s * 0.15, 2)), lstiff=(0, 0, ls), ldamp=(0, 0, 0.1), adamp=(0.1, 0.1, 0.1))
PHYS_COAT = dict(SK_DEF=dict(mass=0.16, inertia=15.5, lin=0.15, ang=0.4, friction=0.0, wind=0.3, gravity=0.95),
                 SK_LIM1=_GL(0.45, 0.3, 0.05, 2.0, 0.9, 50.0), SK_LIM=_GL(0.37, 0.25, 0.04, 2.5, 0.75, 100.0),
                 SK_LIM_LOW=_GL(0.3, 0.2, 0.03, 3.0, 0.6, 200.0), LINK=(0.5, 0.7))
LEGS_ONCE = 0.9


def _coat(prefix, title, rel, xml, shape, sel, expect, pants, pants_comp, belt, **extra):
    """one CNF men's coat: the skirt cut from `shape` by `sel`, hinged 2 under its top at belt + 2"""
    return dict(prefix=prefix, title=title, phys=PHYS_COAT, bag=False, tip_collide=False, tip_legs=(),
                gap=(0.0, 1.5), free_max=0.85,
                m=dict(src=CNF + rel + '_{}.nif', out=STAGE_M + 'meshes/' + rel + '_{}.nif', stage=STAGE_M, xml=XM + xml,
                       pieces=[('Saia', shape, sel, 'skirt:outer')],
                       expect=expect, static=(shape,), pants=pants, pants_comp=pants_comp, drop=(),
                       subdiv=('Saia',), slits=True, sk_belt=belt, sk_anchor=belt + 2.0, ramp=8.0, leg_max_nz=LEGS_ONCE,
                       lining_ride=True, field_interp=2.0, cap_pelvis_min=0.05, **extra))


# ---------------------------------------------------------------- Bunad Telemark, long sleeves (Olfrid Battle-Born, Vulwulf Snow-Shod)
# 'ThalmorRobes' comp 0 = the coat: outer tail 325 (back + sides, z 42-82.8), lining 212 (41.6-75.5), front facings 165 / 345
# (open at the front, +-40 deg), tiny 519 / 522; sleeves 701 / 717 (|x| 31, to z 72) + bodice islands stay. 'BarkeepBody' comp 0 =
# waistcoat (lower edge ~78), comp 1 = knee breeches (z 27-79) = the legs; 'BODY' = hands / calves.
_TELEMARK_SL = ('islands', 0, {165: 14, 212: 58, 325: 110, 345: 14, 519: 3, 522: 3}, (), 78.0)
DESIGNS = {
    'TelemarkRedBlueSl': _coat('ANT1', 'Northern Folk - Bunad Telemark red/blue long sleeves (men)',
                               B + 'Bunad/Telemark/Bunad_Telemark_redblue_sleeves_m', 'TelemarkRedBlueSleevesM.xml', 'ThalmorRobes',
                               _TELEMARK_SL, {0: 725}, 'BarkeepBody', 1, 72.0, slit_max_hw=60.0),
    'TelemarkBlackSl': _coat('ANT2', 'Northern Folk - Bunad Telemark black long sleeves (men)',
                             B + 'Bunad/Telemark/Bunad_Telemark_black_sleeves_m', 'TelemarkBlackSleevesM.xml', 'ThalmorRobes',
                             _TELEMARK_SL, {0: 725}, 'BarkeepBody', 1, 72.0, slit_max_hw=60.0),
}

# Viking Setesdal / Telemark men's shapes sit 52-120 units off the body with an identity global-to-skin (the game places them
# through the skin binds): smpkit to_world moves them onto the body from the male skeleton's bind pose (opt-in, 2026-10-24).
C.SKIN_FIX_SKELETON = MODS + 'XP32 Maximum Skeleton Special Extended - XPMSSE/meshes/actors/character/character assets/skeleton.nif'

# (family, prefix, mesh folder, colour variants, shape, selector, expect, pants shape, pants comp, belt, extra keys)
# Surveys 2026-10-24 (all colour variants of a cut share its geometry; 'expect' stops the build if one does not):
#  Bunad Valdres long sleeves = the Telemark coat cut (other island ids); Bunad Romerike burgundy = the same coat to z 21.
#  Viking tunics: comp 0 = tunic, its front / back panel islands cut at the belt; comp 1 (Setesdal / Hardanger: comp 2) = the
#  trousers. Riding pieces taken INTO the skirt: Nordland ties c7 / c8, Beltestakk + Sigdal front apron c2, Romerike tie c6,
#  Setesdal + Hardanger front panel c1 (509 pts, hangs below the tunic to z 39-49). Belt / buckle comps stay rigid.
_F = [
    ('ValdresSl', 'ANV', 'Bunad/Valdres/Bunad_Valdres_{}sleeves_m', ('black', 'purple', 'sanguine', 'brown'), 'ThalmorRobes',
     ('islands', 0, {154: 14, 200: 58, 304: 110, 327: 14, 489: 3, 491: 3}, (), 78.0), {0: 725}, 'BarkeepBody', 1, 72.0,
     dict(slit_max_hw=60.0, lining_min_gap=2.0)),   # v4: _0 side lining rests 0.09-0.29 from the breeches: those points do not collide
    ('RomerikeSl', 'ANR', 'Bunad/Romerike/Bunad_Romerike_{}sleeves_m', ('burgundy',), 'ThalmorRobes',
     ('islands', 0, {211: 20, 280: 97, 402: 157, 443: 20, 605: 3, 607: 3, 849: 34}, (), 78.0), {0: 856}, 'BarkeepBody', 1, 72.0,
     dict(slit_max_hw=90.0)),      # v2: its open front measures wider than 60 from the coat's own axis
    ('VNordland', 'AVN', 'Viking/Nordland/Viking_Nordland_{}_m', ('black', 'blackred', 'blackorange', 'blackgrey', 'blue'),
     'Olden farmwear', ('islands', 0, {551: 438, 552: 338}, (7, 8), 76.0), {0: 1025, 1: 347, 7: 43, 8: 43}, 'Olden farmwear', 1, 72.0, {}),
    ('VBeltestakk', 'AVB', 'Viking/Beltestakk/Viking_Beltestakk_{}_m', ('mossy', 'white', 'grey'),
     'Falkreath farmwear', ('islands', 0, {551: 227, 552: 147}, (2,), 74.0), {0: 685, 1: 333, 2: 263}, 'Falkreath farmwear', 1, 70.0, {}),
    ('VSigdal', 'AVS', 'Viking/Sigdal/Viking_Sigdal_{}_m', ('blackpurple',),
     'Falkreath farmwear', ('islands', 0, {551: 235, 552: 147}, (2,), 74.0), {0: 693, 1: 333, 2: 263}, 'Falkreath farmwear', 1, 70.0,
     dict(slit_max_hw=60.0)),
    ('VRomerike', 'AVR', 'Viking/Romerike/Viking_Romerike_{}_m', ('raven', 'burgundy'),
     'Rift farm wear', ('islands', 0, {1071: 112, 1074: 120, 1272: 97, 1281: 99}, (6,), 72.0), {0: 1309, 1: 335, 6: 53}, 'Rift farm wear', 1, 67.0, {}),
    ('VSetesdal', 'AVT', 'Viking/Setesdal/Viking_Setesdal_{}_m', ('white', 'yellow', 'grey'),
     'Rift', ('islands', 0, {982: 112, 985: 120, 1183: 97, 1192: 99}, (1,), 74.0), {0: 1298, 1: 509, 2: 335}, 'Rift', 2, 70.0, {}),
    ('VHardangerRB', 'AVH', 'Viking/Hardanger/Viking_Hardanger_{}_m', ('redblack',),
     'Rift farm wear', ('islands', 0, {1151: 112, 1154: 120, 1352: 97, 1361: 99}, (1,), 72.0), {0: 1298, 1: 509, 2: 335}, 'Rift farm wear', 2, 65.0, {}),
]
for fam, pre, rel, cols, shape, sel, exp, pants, pc, belt, extra in _F:
    extra = dict(extra); gap = extra.pop('gap', None)
    for i, col in enumerate(cols):
        d_ = DESIGNS[fam + col.capitalize()] = _coat(f'{pre}{i + 1}', f'Northern Folk - {rel.split("/")[-1].format(col)} (men)', B + rel.format(col),
                                                rel.split('/')[-1].format(col) + 'M.xml', shape, sel, exp, pants, pc, belt, **extra)
        if gap: d_['gap'] = gap
