---
name: wanderers-fair-stage-trim-20261016
description: "2026-10-16 fair stage trim (user picks): 5 dancers, singers lead+left, band lute+drum, no orchestra; built by _tools/wanderers-fair/build_patch_v2.py on top of the No Reseat patch (Layers=99 trick keeps the cull Table valid), 49 refs InitiallyDisabled in the Holidays and Fair Requiem patch; paper lanterns no longer cast shadows; SSE FPS Stabilizer OFF + fades pinned 15/12/4.5 in all profiles (it sat on its bottom rung at 4K = the 'cannot see far' cause); NEW GAME needed; in-game check owed"
metadata:
  type: project
---

**Why:** the fair still ran 17-21 real fps inside vs 26-29 outside after the 10-15 script fixes (no arrival storm any more, but a
12 fps streaming minute), and the user called the 43 dancers excessive. Separately the user "could not see far": SSE FPS
Stabilizer (TargetFps 60) never reaches 60 at native 4K, so it sat on its bottom rung and wrote fLODFadeOutMult 3/3/1.5 and
fBlockLevel0Distance 10000 into SkyrimPrefs ([[lod-distance-keys-owned-by-runtime-writers]]).

**Fair structure (quest 0014BD, two scripts):** audio script arrays Band 3 (lute 0014C1, drum 0014C5, flute 0014C9), Orchestra 9
(001619..001629), Singers 3 (lead 0016B3, left 0016B6, right 0016B9), Dancers2 43 (0C00C5..0C00EF, six rings of ~7),
FolkDancers 2, Archers 4, Cameos 2, CrowdLayers 6 refs; cull script Actors2 184 + Layers 184 + Table 5742 words (bit i = actor i
seen from a square) - so NEVER remove entries from Actors2 (index shift breaks the Table); set Layers[i]=99 instead (never on).
Songs address instruments via InstrumentIdles, not band indices; singer lines loop over Singers.Length -> shrinking is safe.

**Built:** `_tools\wanderers-fairuild_patch_v2.py` + `fair_trim_config.json` (kept ring 0C00CC-0C00D0 nearest the stage),
splices the VMAD arrays in place (QUST VMAD has a 52-byte fragment tail after the scripts - keep it). 49 refs flagged
InitiallyDisabled with houseCARL apply into `Authoria - Patch - Holidays and Fair - Requiem.esp` (manifest disable_ops.json).
Lanterns: SLSF1 Cast_Shadows (0x200) cleared on lantern_round_blue / lantern_tall_red (4 shapes each) - copies in the Requiem
patch mod folder (higher MO2 priority than the fair). Stabilizer: FPSStabilizerEnabled=0 in BOTH ini copies; fades pinned in
SkyrimCustom.ini + SkyrimPrefs.ini of all 8 profiles. Backups `_backups6-10-16 - Fair stage trim + stabilizer off`.

**How to apply:** after any fair update rebuild in order: build_patch.py (new table) -> build_patch_v2.py -> install; check the 49
refs still exist. Quest array changes need a NEW GAME. If the fair audio misbehaves, the first suspect is an empty Orchestra array.
Related: [[wanderers-fair-fps-20261014]], [[wanderers-fair-script-flood-plan-20261015]].

**Update 2026-10-17 04:31:** v2 had emptied the Orchestra array to 0 entries, which the game refuses (see [[vmad-empty-array-fails-to-initialise]]). v3 installed: `_tools\wanderers-fair\build_patch_v3.py <config> <pre-trim esp> <out>` keeps the 9 orchestra refs listed (they stay InitiallyDisabled, every use is Is3DLoaded-guarded); md5 b20f098ab086b10baf2957d20c32245b; v2 backed up as `...esp.v2-empty-orchestra-20261017`. OPEN: user reports no purchase UI at a fair stall. Verified NOT the cause: the capped cull Table (every keeper visible in all 3x3 squares around their counter), keeper setup (Protected+Invulnerable, vendor faction rank 0, hours 0-24), my 49 disables (none are keepers). Purchases go through the counter activators ("Browse <stall>", script SkyrimFairStallCounter -> keeper.ShowBarterMenu(); the not-3D/dead branch is silent). Waiting on: what was activated, whether a prompt showed, whether a Whiterun merchant barters on the same save (barter .swf winner = Vel'dun UI 1.0.6).

**Update 2026-10-17 05:00:** the missing purchase UI was the keeper's VOICE, not the fair scripts: see [[vendor-voice-outside-default-list-no-trade-line]]. Fixed in the Holidays and Fair Requiem patch (face lists trimmed 203->201 / 250->214). Needs a NEW GAME; counters ("Browse") always worked. In-game confirmation owed.
