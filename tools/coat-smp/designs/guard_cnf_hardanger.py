# Authoria (2026-10-23): Northern Folk (CNF) Hardanger Black - Fralia's dress (women 3BA + UBE) and the men's tunic, guard feel
# (user: "do northern folk as well ... [the Hold Guard SMP patch] physics are how most things should behave"). Replaces the CNF
# session's robe-smp rig (Fralia's skirt clung to / stuck on her legs through four collider tries on 22-23 Oct) with this skill's
# skirt builder: one-sided front / side / back leg colliders, the guard preset. Sources = the prototype's own meshes in
# 'Authoria - Northern Folk Prototype - Hardanger Black' (that mod is the CNF session's; its old rig bones rsk_* fold into the
# pelvis and its hidden RobeLegColl is dropped). Output into 'Authoria - SMP Vanilla Coats', which outranks the prototype - a
# re-run of _tools/cnf-convert/rig_dress.py is SHADOWED until this design is rebuilt from its output.
# Women: 'BlackSmithTorso' comp 0 = the dress, shoulders -> floor (z 7); sleeves comps 1 / 2 and the bodice parts stay; comp 6
# (15 pts, z 29-34) = a detail on the skirt, rides it. Men: 'Rift farm wear' comps 3 / 4 = the tunic skirt back / front under
# the belt comp 2 (z 71-78) to z 52; comps 7 / 8 / 16 / 17 / 22-25 = the hanging tie -> pendants; trousers comps 5 / 6.
MODS = 'C:/1. AUTHORIA/mods/'
WORK = 'C:/1. AUTHORIA/_tools/coat-smp/designs/out/'
STAGE = 'C:/1. AUTHORIA/_tools/coat-smp/designs/stage/m'
XM = 'SKSE\\Plugins\\hdtSkinnedMeshConfigs\\AuthoriaVanillaCoats\\'
P = MODS + 'Authoria - Northern Folk Prototype - Hardanger Black/meshes/'
REL = 'clothes/MaidenDressesofNorway/Viking/Hardanger/Viking_Hardanger_black_'
BODY3 = dict(nif=MODS + 'Authoria - Bodyslide Output - 3BA/meshes/actors/character/character assets/femalebody_{}.nif', shape='3BA')
BODYU = dict(nif=MODS + 'Authoria - Bodyslide Output - UBE/meshes/!UBE/Body/femalebody_tangent_{}.nif', shape='BaseShape')
F_PIECES = [('Robe', 'BlackSmithTorso', ('below', 0, 76.0), 'skirt:outer'), ('Layer1', 'BlackSmithTorso', ('comps', (6,)), 'skirt:inner')]
F_COMMON = dict(subdiv=(), sk_belt=72.0, sk_anchor=74.0, ramp=10.0, slits=False, panels=2, ground_z=-1.5, drop=('RobeLegColl',), pants=None,
                expect={0: 977, 6: 15})

DESIGN = dict(
    name='GCNFHardanger', prefix='ACNFH', title='Northern Folk - Hardanger Black (Fralia) - guard feel',
    stage=STAGE, work=WORK, phys='guard',
    tex_roots=[MODS + 'Authoria - Northern Folk Prototype - Hardanger Black', MODS + 'Clothes of the Northern Folk'],
    install=MODS + 'Authoria - SMP Vanilla Coats', backups='D:/1. MOD STUFF/- ARR STUFF/coat-smp-backups',
    max_chains=12, chain_spacing=30.0, leg_zmin=6.0,
    pendant_share=0.8,
    pendant_def=dict(mass=0.35, inertia=4.5, lin=0.45, ang=0.45, friction=0.0, wind=0.0),
    pendant_lim=dict(lo=(-0.35, -0.25, -0.2), hi=(0.0, 0.25, 0.2), lin=0.0, astiff=14),
    lining_all=True, nrow=7, row_margin=[1, 1, 1.5, 2, 2.5, 3, 3],
    targets=dict(
        f3=dict(mode='nif', src=P + REL + 'f_{}.nif', out='meshes/' + REL + 'f_{}.nif', xml=XM + 'CNFHardangerF3.xml',
                pieces=F_PIECES, static=('BlackSmithTorso', '3BA'), legs_body=BODY3, **F_COMMON),
        fu=dict(mode='nif', src=P + '!UBE/' + REL + 'f_{}.nif', out='meshes/!UBE/' + REL + 'f_{}.nif', xml=XM + 'CNFHardangerFU.xml',
                pieces=F_PIECES, static=('BlackSmithTorso', 'BaseShape'), legs_body=BODYU, **F_COMMON),
    ),
)
