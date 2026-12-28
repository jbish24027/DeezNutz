---
name: july-look-was-amon-enb-dof
description: "HARD-WON 10-13: the 'July ReShade look' the user loves = AMON ENB REBORN's automatic ADOF (Kitsuune) depth of field + the ORIGINAL Northman II preset (ReShade MagicDOF OFF); ReShade's MagicDOF is NOT it"
metadata:
  node_type: memory
  type: project
  originSessionId: 5d4e206c-02a2-415b-a991-88488f69ab10
  modified: 2026-10-13T09:28:16.055Z
---

Evidence: July 25 the user had me restore the stock Northman II 1.0 preset (MagicDOF not in Techniques, Scroll Lock
toggles it). July profile `DEEEZ NUTTZZZ` ran real ENB = AMON ENB REBORN (`EnableDepthOfField=true`, enbdepthoffield.fx =
"Advanced Depth of Field Kitsuune Edition", autofocus; its .fx.ini dated 07-12). User 08-31: "the dof was automatic when I
was on my enb and reshade profile" and, after MagicDOF was switched on, "overblown and just wrong, not what it was
showing before". The Northman Nexus page says it was built for AMON ENB REBORN. ENB DOF draws before the UI, so July
never smeared the UI.

Built 10-13 for the Picta lane: mod `Authoria - Picta - July Depth of Field (AMON ADOF)` (above the darkening override;
+ PICTA / Preset Studio, - DEEZ CS NUTZ / PBR / PICTA EXPERIMENT) = AMON's enbdepthoffield.fx with its 4 includes
inlined (session scratchpad `s21_dofmod.py`; fxc fx_5_0 compile OK), AMON's July enbdepthoffield.fx.ini byte copy, white
`Textures\BokehMaskAtlas.png` placeholder. `picta_darken_v3_full.py` now FORCES `EnableDepthOfField=true` +
`[DEPTHOFFIELD] FocusingTime=0.5 / ApertureTime=5.0`. Installer `_tools\picta-bridge\install_july_dof.py`. Lane ReShade =
original Northman (see [[reshade-before-ui-plugin]]). CC BY-NC-ND shader: never put it in a friend bundle.

How to apply: when the user says "the DOF" or "July look", mean this ENB DOF, not ReShade's MagicDOF. First in-game
test owed (E11 log: enbdepthoffield.fx loaded, no compile errors). Related: [[picta-111-update-20261012]].
