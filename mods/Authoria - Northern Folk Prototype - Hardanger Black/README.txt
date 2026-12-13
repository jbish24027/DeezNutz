Authoria - Northern Folk Prototype - Hardanger Black (built 22 Oct 2026, v2 same day)

Prototype for converting Clothes of the Northern Folk (CNF): Fralia's outfit CNFVikingHardangerBlack.
  - Black Hardanger Viking attire (dress / men's tunic)
  - Knitted black stockings and boots
  - Black Hardanger headscarf (head item: unchanged mesh, UBE races added)

What is in here
  Women, vanilla races (CBBE 3BA):  meshes\clothes\MaidenDressesofNorway\...\*_f_0/_1.nif + *_f.tri
     dress and boots fitted to the 3BA body ('- Zeroed Sliders -', hidden sliders at project defaults), weights from
     the 3BA body (breast/butt/belly bones follow), every 3BA slider as a .tri morph (OBody / RaceMenu body shapes).
     The dress has Helga-style cloth physics.
  Women, UBE races:  meshes\!UBE\clothes\MaidenDressesofNorway\...  same, fitted to the in-game UBE body with
     DayOnly's own 3BA->UBE move (sampled from Authoria - UBE Converter Output), UBE sliders as .tri; dress has cloth physics.
     Records: Authoria - CNF Prototype - UBE.esp (ESL, 3 UBE armor addons) + SkyPatcher armorAddonsToAdd INI.
  Men (HIMBO):  *_m_0/_1.nif + *_m.tri  fitted with HIMBO's own Vanilla-to-HIMBO reference, HIMBO skin piece,
     HIMBO slider morphs. No cloth physics on the men's tunic in this prototype.
  Physics: meshes\authoria cnf smp\hardanger dress f.xml (12 x 8 cloth grid under the pelvis, invisible
     thigh/calf ring colliders, Helga numbers - same recipe as the 18 Oct robe physics).

v2 (user's first look: "skirt is behind invisible legs, legs should stay but have collision like Helga"):
  - 3BA and UBE dresses keep the legs (ankle to mid-thigh) under the skirt; the hips stay under the fitted skirt top.
    The dress surface is pushed clear of hips/thighs (0.6) and any skin a ray test can still see is dropped.
    Checks: 0 skin points visible from 8 sides at both weights; with hips + thighs + butt sliders all at 100%,
    11 points show on 3BA and 0 on UBE.
  - The skirt collides with the invisible thigh/calf ring colliders (margin 0.8 so it does not rest on the knees).
  - v1 files backed up in _backups\2026-10-22 - CNF prototype v1 (no legs).

v3 (user: "skirt just swishing through legs, NO collision"): the v2 XML had the leg rings AND the skirt as point
  (per-vertex) shapes, and SMP never collides two point shapes. Now the leg rings are a solid per-triangle tube
  (the shared robe builder's 22 Oct fix) against the per-vertex skirt; margin 0.8. XML only - meshes unchanged.
  The v2 XML is kept as "hardanger dress f.v2-no-collision.xml" in the v1 backup folder.

v4 (user: "skirt basically the same" after v3): turned the collision round to match Helga's dress, which works in
  this game - the legs are now round points (margin 1.2) and the skirt is the solid surface (margin 0.2,
  penetration -0.3, its faces point outward so the legs push it from inside). XML only - meshes unchanged.
  v3 XML kept as "hardanger dress f.v3-triangle-legs.xml" in the v1 backup folder.

Not changed: first-person sleeves (vanilla arms), ground models, other colours.
Requiem / Eleonora / Seasons: mesh-only change plus visual-only UBE addons; no balance, dialogue or seasonal
content, so none apply.

Placement: directly above "Clothes of the Northern Folk" in MO2; plugin directly after CNFDistribution.esp.
Enabled in DEEZ CS NUTZ - PICTA and Authoria - Preset Studio - HPH. Backups: profiles\*\*.bak-pre-cnfproto-20261022.

Rebuild (scripts in C:\1. AUTHORIA\_tools\cnf-convert):
  convert_f3ba.py <CNF _1.nif> <out dir> <tri path> [f3ba|mhimbo]   (women 3BA / men HIMBO)
  build_ube_field.py (once) then convert_ube.py <3BA _1.nif> <out dir> <!UBE tri path>
  rig_dress.py <staged mods root> <out root>  (cloth physics; positions untouched, .tri stays valid)
  render.py / visible.py / extreme.py / morphcheck.py  (pictures and clipping checks)
