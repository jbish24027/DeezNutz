# Fallen World FO4 — 2026-07-02 Session Log

**Class:** ARCHIVE field note. What changed in the DEEEEZNUTZ profile on 2026-07-02 and why. Operational recipes distilled into [FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md](FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md); 2K face setup into [FALLOUT4_2K_FACE_STACK_GUIDE.md](FALLOUT4_2K_FACE_STACK_GUIDE.md).

## 1. Root-Caused The Week-Long LMCC/CoTaP Failure

Prior sessions' winner-audit scripts read modlist.txt backwards, so base LMCC's
828 loose 1K textures were beating every 2K replacement at runtime while the
audits reported the opposite. Under a 2048 tint buffer, that made LMCC
brows/freckles/moles selectable-but-not-painting and drove weeks of dead-end
"fixes" (bUnlockTints, F4EE JSON injection, generated textures) that never
actually reached the game.

Fix: reordered the LMCC block (2k Face makeup > Kirs 2K > LMCC-2k-loose >
2k-FIXED BA2 > base LMCC), put FW 2K Face Config above LooksMenu, promoted
"FW CoTaP Presets - Stable Makeup Tints" over the Clear Tint State diagnostics.
USER CONFIRMED: CoTaP and LMCC both working in game.
Backup: `modlist-before-priority-inversion-fix-20260702.txt`.

## 2. Restored HiPoly/Heather Stack (broken by 07-01 isolation sweep)

- DC guard purple head-back: `X-SensuousCore.esp` needs `malebhed_*` textures;
  re-enabled `FW HiPoly Male HeadRear Texture Patch`. USER CONFIRMED fixed.
- Heather lost her overhaul: `HiPolyFaces.esp` (master of her overhaul esp) had
  been removed with the HiPoly mod. Re-enabled HiPoly Faces REDUX, re-added
  HiPolyFaces.esp after LooksMenu.esp, remounted only `HiPolyFaces - Main.ba2`,
  F4EE JSONs stay neutralized. USER CONFIRMED fixed.
  Backup: `before-heather-hipoly-restore-20260702`.

## 3. Installed Rusty Face Fix 1.2.1 (Nexus 31028)

Caravan Guard dark-neck diagnosis: SF Merchants ships no facegen (by design,
whole SF series) → runtime heads → engine discoloration bug. Ruled out FG body
and HiPoly HDPT causes by decoding the esp records. Installed legacy 1.2.1,
"Everybody" + ESL. Backup: `before-rusty-face-fix-20260702`.

## 4. Installed 3 New Mods + Patches

Backup: `before-abc-lmf-pcht-install-20260702`. All plugins inserted before
the previs block; masters verified pre-wire; winner checks passed.

- **Appletree Bakery and Creamery v10.3** (40388): main BA2 file +
  `Leah - IAF Apple Tree Patch.esp` (IAF is in the list) +
  `Commandable Brahmins.esl` (moo.txt copied to `Stock Folder` game root) +
  **No World Edits ESP replacer ACTIVE** as separate mod
  "Appletree Bakery - No World Edits ESP" — chosen because the main esp edits
  Diamond City greenhouse + adds an orchard, previs-flicker bait under PRP.
  Disable that mod to get the orchard back.
- **Lots More Food 1.3** (106373): `LotsMoreFood.esp` + 2 BA2s. Its BOS/Baka/
  Address Library/F4SE requirements were already installed.
- **Player Comments and Head Tracking 2.65** (22166): main + UFO4P patch +
  Tales from the Commonwealth patch + Settler & Companion Dialogue Overhaul
  patch. Skipped patches whose targets aren't installed (Start Me Up,
  Icebreaker, Beast Master, Nora Spouse, SKKSynthetic, Immersive Generic
  Dialogues, Combat Zone Restored). Configure via MCM.

## 5. Sanity Sweep — PASSED

No ghost plugins; no real missing masters (DLC-only flags are false positives
— plugins.txt omits hardcoded DLC); plugins/loadorder consistent; archives all
resolvable, no dupes; SS2 chain ordered (WSFW < SS2 < Ch2 < Ch3, HUDFramework
present, 16 SS2/WSFW BA2s mounted, SS2_XDI Patch active); WSFW Script Override
winning its BA2 conflict; previs block intact as the last 4 plugins.

## 6. FG "Crumpled Body" — RESOLVED (chargen physics artifact, not a bug)

Two sessions (Codex + Claude) chased persistent "crumpled" female chest/torso
geometry visible in the character-creation bathroom. Every file came back clean:
installed FG core is byte-identical to official ZeX FG 1.88, skeleton identical
to ZeX 6.0 Basic, skin weights validated, bind-vs-skeleton pose math within float
noise. Every mod toggle "did nothing" (OCBP, ZeX sliders, F4EE morphs/BodyGen,
mesh swap to pristine, textures, 10 animation/behavior mods).

**User root-caused it:** the crumple is chargen-ONLY. OCBP does not simulate in
the creation menu → CBP breast/butt bones freeze at skeleton rest → FG mesh
(sculpted for the gravity-settled position) creases. In gameplay physics settles
the bones and the body looks correct. Explains everything: nothing was broken,
and physics never runs in that bathroom regardless of what's disabled. Recipe +
"don't reopen" note added to [FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md](FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md)
"Body/BodySlide/Physics Gotchas". Full forensic trail:
`D:\Fallen World\handoffs\Claude-FG-crumple-handoff-20260702.md`.

Side fixes made during the hunt (kept, both real defects independent of the crumple):
- `femalebody_sk.dds` was absent from the whole VFS — X-SENSUOUS ships it
  un-renamed as `femalebody_1_sk.dds`. Copy-renamed inside `FG Pending -
  X-SENSUOUS Textures`. (Missing subsurface map → engine substituted default on
  the skin every frame.)
- LooksMenu preset `overwrite\F4SE\Plugins\F4EE\Presets\0 0.json` had corrupt
  saved BodyMorphs (`Shoulder Tweak = -2.27`); nulled `BodyMorphs`, backup
  `.bak_claude` beside it.

Also found+fixed: BodySlide `<OutputDataPath>` pointed at the DISABLED mod
`FG BT bodyslide`, so the user's rebuilds never reached the game for days.
Repointed to `FallenWorldBodyslide - FG`. CustomPreset body (SHA `0DF617FA...`)
confirmed active and winning. All 10 test-disabled mods + their 3 plugins
(Enhanced Movement.esm, 00-Movements101.esp, DynamicDismemberSystem.esp) restored
to original positions. Backups: `*.bak_claude4`.

## 7. Installed 4 More Mods (Ellen + tanktops + eyes + Cheat Terminal)

Backups: per-file `.bak_claude` / `.bak_claude2`. All plugins before previs block,
masters verified, winner checks passed.

- **Ellen the Cartographer** (15962) + **PaTRaN Ellen Replacer** (87449) +
  **Ellen eXoPatch** (93767) + **Ellen Longwalker Perk** (93767 alt). PaTRaN has
  a 4th master `KSHairsFemsheppingRadbeetle.esp` — already installed, so OK.
- **Baggy Tank-Tops**: FG 1.75 Redux (38004) esp already ships **slot 36**
  (`BOD2=0x40`) as the user wanted — no patch needed; kept the original CBBE
  mod (36225, slot 33) BELOW it only for the materials/textures the Redux needs.
  Added a SliderGroups XML putting the 3 tank sets into `FW AAF - Fusion Girl
  BodyTalk`.
- **TeoB Remastered Standalone Eyes 2k** (73874) placed above the existing
  Kaleidoscope AiO (same esp bytes; the 2k textures are the actual gain).
- **Cheat Terminal 1.77** (13285) — user wanted the fuller-featured version back.
  NOT ESL-flagged (2226 records exceed ESL FormID range; script-heavy, compaction
  risks breaking bindings). Plugin budget after: 233/254 full slots.

## Open Threads

- Appletree orchard content sacrificed for previs safety (toggle documented above).
- If any LMCC extra looks wrong-colored (not absent), candidates: raise
  `FW 2K Face Loose Overrides - LMCC` over the makeup pack for that path, or
  fix formats in `FW LMCC Corrected 2K Tint Masks` (currently demoted, DXT5
  normals / DXT1 speculars are format-wrong).
- HiPolyFaces.esp startup quest auto-runs a player head-swap notification on
  new games — expected, but first suspect if male-face weirdness returns.
- PCHT, Appletree, and Lots More Food not yet runtime-tested in game.

Full forensics: `D:\Fallen World\Codex Notes\CLAUDE_FINDINGS_MODLIST_PRIORITY_INVERSION_2026-07-02.md`
