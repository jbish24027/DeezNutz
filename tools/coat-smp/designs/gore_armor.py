# Authoria (2026-10-24): Gore's Armor (GORE.esp GorePlateCuirass -> AAGoreArmor, gore/armor/gorearmor_1.nif; men only, the
# ARMA has no female model). User: "smp on gore's necklace and armor like the SMP we already have on iron armor" -> guard feel.
# Survey (_1, _0 identical): '002' (gore_skirt) comp 0 = the loincloth, front flap island 305 (-7 deg) + back flap 301 (-177 deg),
# z 52-73.7, open at the sides; comp 1 = its waistband (z 72.5-77.7), comps 2-5 = small hip pieces -> rigid. 'belt' comp 0 =
# band (z 72-82) + the hanging tails at 11-38 deg down to z 53 -> belt tip chain. Necklace: 'Spire' (cap, z 102-105) + 'Tooth'
# (z 99-104.6) hang at the chest front (y ~9) on Spine2 -> ONE pendant hinge (pendant_join); 'Necklace' cord + 'Beads' rigid.
# Only Gore's own mod ships this mesh (no PG/BodySlide copy). Run: skill/scripts/rebuild.py <this file> [--install]
MODS = 'C:/1. AUTHORIA/mods/'
WORK = 'C:/1. AUTHORIA/_tools/coat-smp/designs/out/'
STAGE = 'C:/1. AUTHORIA/_tools/coat-smp/designs/stage/gore'
XM = 'SKSE\\Plugins\\hdtSkinnedMeshConfigs\\AuthoriaGore\\'

DESIGN = dict(
    name='GoreArmor', prefix='AGR', title="Gore's Armor (gore/armor/gorearmor) - guard feel",
    stage=STAGE, work=WORK, phys='guard',
    tex_roots=[MODS + 'Gore'],
    install=MODS + 'Authoria - SMP Gore', backups='D:/1. MOD STUFF/- ARR STUFF/coat-smp-backups',
    items=['xx7E988A Gore\'s Armor'],
    gap=(0.0, 1.5), max_chains=12, chain_spacing=30.0,
    # the tooth pendant: a short charm on one hinge, never swings into the chest (hi x = 0)
    pendant_share=0.85,
    pendant_def=dict(mass=0.3, inertia=3.0, lin=0.4, ang=0.4, friction=0.0, wind=0.0),
    pendant_lim=dict(lo=(-0.45, -0.3, -0.25), hi=(0.0, 0.3, 0.25), lin=0.0, astiff=6),
    pendant_join={'Tooth': 'Spire'},
    targets=dict(
        m=dict(
            mode='nif',
            src=MODS + 'Gore/meshes/gore/armor/gorearmor_{}.nif',
            out='meshes/gore/armor/gorearmor_{}.nif',
            xml=XM + 'GoreArmor.xml',
            pieces=[('Loincloth', '002', ('comps', (0,)), 'skirt:outer'), ('belt', 'belt', None, 'belt'),
                    ('Spire', 'Spire', None, 'pendants'), ('Tooth', 'Tooth', None, 'pendants')],
            static=('002', 'cuirass', 'HIMBO - Body', 'Beads', 'Necklace'), pants='Pants', drop=(),
            subdiv=('Loincloth', 'tip'), slits=True, slit_max_hw=80.0,
            sk_belt=72.0, sk_anchor=74.0, ramp=6.0,
            expect={'002': {0: 306}, 'belt': {0: 370}},
        ),
    ),
)
