# Authoria (2026-10-23): Northern Folk Hardanger Black - the MEN's tunic, guard feel (see guard_cnf_hardanger.py for the dress).
# 'Rift farm wear' comps 3 / 4 = tunic skirt back / front behind the belt comp 2 (z 71-78), hem z 52; comps 7 / 8 / 16 / 17 /
# 22-25 = the hanging tie (pendants); trousers comps 5 / 6. Source: the prototype's HIMBO mesh (no rig before).
MODS = 'C:/1. AUTHORIA/mods/'
WORK = 'C:/1. AUTHORIA/_tools/coat-smp/designs/out/'
STAGE = 'C:/1. AUTHORIA/_tools/coat-smp/designs/stage/m'
XM = 'SKSE\\Plugins\\hdtSkinnedMeshConfigs\\AuthoriaVanillaCoats\\'
P = MODS + 'Authoria - Northern Folk Prototype - Hardanger Black/meshes/'
REL = 'clothes/MaidenDressesofNorway/Viking/Hardanger/Viking_Hardanger_black_'

DESIGN = dict(
    name='GCNFHardangerM', prefix='ACNFM', title='Northern Folk - Hardanger Black men\'s tunic - guard feel',
    stage=STAGE, work=WORK, phys='guard',
    tex_roots=[MODS + 'Authoria - Northern Folk Prototype - Hardanger Black', MODS + 'Clothes of the Northern Folk'],
    install=MODS + 'Authoria - SMP Vanilla Coats', backups='D:/1. MOD STUFF/- ARR STUFF/coat-smp-backups',
    max_chains=12, chain_spacing=30.0, leg_zmin=6.0,
    pendant_share=0.8,
    pendant_def=dict(mass=0.35, inertia=4.5, lin=0.45, ang=0.45, friction=0.0, wind=0.0),
    pendant_lim=dict(lo=(-0.35, -0.25, -0.2), hi=(0.0, 0.25, 0.2), lin=0.0, astiff=14),
    lining_all=True, nrow=5,
    targets=dict(
        m=dict(mode='nif', src=P + REL + 'm_{}.nif', out='meshes/' + REL + 'm_{}.nif', xml=XM + 'CNFHardangerM.xml',
               pieces=[('Robe', 'Rift farm wear', ('comps', (3, 4)), 'skirt:outer'),
                       ('Tie', 'Rift farm wear', ('comps', (7, 8, 16, 17, 22, 23, 24, 25)), 'pendants')],
               static=('Rift farm wear', 'HIMBO - Body'), drop=(), pants='Rift farm wear', pants_comps=(5, 6), pants_zmax=73.0,
               subdiv=(), sk_belt=71.0, sk_anchor=73.0, ramp=8.0, slits=True, expect={3: 219, 4: 209, 5: 174, 6: 161}),
    ),
)
