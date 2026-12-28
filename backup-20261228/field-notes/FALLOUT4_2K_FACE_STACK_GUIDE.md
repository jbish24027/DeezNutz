# Fallout 4 — 2K Face Stack Guide (For Dummies, Human Edition)

**Class:** GUIDE field note. How to install and wire the 2K face texture stack (LooksMenu + LMCC + CoTaP + 2K makeup) using the MO2 interface — no scripts, no editing profile files by hand. Based on the Fallen World fix of 2026-07-02 (the "Install, Step By Step" part, written for the July Fusion Girl / X-SENSUOUS profile). The second half covers what was learned afterwards: the stack rebuilt on 2026-10-31 after the reinstall, skin/neck-seam/header laws (2026-07-03..04), facegen (PaTRaN, VEFS) and the earlier `D:\fo4` skin experiments. Coverage through 2026-11-07. Mod IDs verified against the installed archives. Same-topic Skyrim note: [SKYRIM_ASSETS_MESHES_AND_FACEGEN.md](SKYRIM_ASSETS_MESHES_AND_FACEGEN.md).

## The One Rule That Explains Everything

LooksMenu paints makeup/brows/freckles onto the face using a "tint buffer".
The buffer size (set in `f4ee.ini`) and the face detail textures MUST match:

- 2048 buffer + 2K textures = everything paints correctly.
- 2048 buffer + 1K textures = the classic failure: the option shows in the
  LooksMenu list, you can select it, but **nothing appears on the face** —
  or you get brownface.
- If even ONE mod's 1K files are winning the conflict, those specific
  options break while everything else works. "Some brows work and some
  don't" is almost always a **mod ORDER problem, not a broken mod**.

## The One MO2 Rule You Must Not Get Backwards

MO2 has two panels and each has its own ordering:

- **LEFT panel (mods):** decides which FILES (textures, meshes, inis) win.
  **Lower in the list = higher priority number = WINS.** A mod overwrites
  everything above it. (If your priority column is sorted weird, click the
  "Priority" column header until priority 0 is at the top.)
- **RIGHT panel, Plugins tab:** decides which PLUGIN (.esp/.esm/.esl) wins
  record conflicts. Same idea: **lower in the list = loads later = WINS.**

Texture problems (this guide) are almost always LEFT panel. The only right
panel job here is CoTaP.esp placement.

## Shopping List

| # | Mod | Get it here | Notes |
|---|-----|-------------|-------|
| 1 | LooksMenu | https://www.nexusmods.com/fallout4/mods/12631 | The engine for all of this |
| 2 | X-SENSUOUS Body and Face | https://www.nexusmods.com/fallout4/mods/50793 | Skin baseline (2K faces + FG/CBBE body skins). Two parts: Core + Textures |
| 3 | Looks Menu Customization Compendium | https://www.nexusmods.com/fallout4/mods/24830 | MAIN file only. NOT the "2k Face Textures" optional, NOT the HD DLC fix |
| 4 | Looks Menu Compendium 2k Textures FIXED | https://www.nexusmods.com/fallout4/mods/66769 | The good 2K versions of LMCC's textures (comes as a BA2) |
| 5 | 2k Face makeup | https://www.nexusmods.com/fallout4/mods/65832 | 2K makeup + face details. When it asks, overwrite everything |
| 6 | Kirs freckles upscale | https://www.nexusmods.com/fallout4/mods/57574 | 2K Kirse freckles |
| 7 | CoTaP Standalone | https://www.nexusmods.com/fallout4/mods/99684 | We only use its CoTaP.esp — its loose textures are 1K, don't let them in |
| 8 | CoTaP 2k BA2 Repository | https://www.nexusmods.com/fallout4/mods/87712 | Download "CoTaP - Standalone - 2k BA2 (Recommended)" |
| 9 | PaTRaN's CoTaP Presets | https://www.nexusmods.com/fallout4/mods/89548 | The LooksMenu presets that use CoTaP |
| 10 | Rusty Face Fix | https://www.nexusmods.com/fallout4/mods/31028 | Download the **legacy 1.2.1** file, NOT 2.0.2. In the installer pick **"Everybody"** |
| — | Bethesda Archive Extractor (BAE) | https://www.nexusmods.com/fallout4/mods/78 | Tool, used once in step 4 |

Supporting (only if you use them): Fusion Girl body (LoversLab, Team ZeX),
ZeX Skeleton (https://www.nexusmods.com/fallout4/mods/45688), HiPoly Faces
REDUX (https://www.nexusmods.com/fallout4/mods/58950 — only for HiPoly-based
NPC overhauls like the Heather one; see notes at the bottom).

## Install, Step By Step

**Step 1 — Install LooksMenu and X-SENSUOUS** normally through MO2.

**Step 2 — Set the tint buffer to 2048.**
In the MO2 left panel, double-click **LooksMenu** → **Filetree** tab → open
`F4SE\Plugins\f4ee.ini` → find and change:

```ini
uTintWidth=2048
uTintHeight=2048
```

Save. (If you ever reinstall/update LooksMenu, redo this — that's why a
separate tiny override mod containing just this ini, placed BELOW LooksMenu
in the left panel, is the more permanent option.)

**Step 3 — Install LMCC** (main file only).

**Step 4 — Turn the 2k FIXED pack into loose files.** This is the trick that
makes everything work:

1. Install "Looks Menu Compendium 2k Textures FIXED" normally (it's a BA2).
2. Open its BA2 with BAE and extract it to an empty folder.
3. Zip that folder, then in MO2 install the zip as a new mod — call it
   something like **"LMCC 2k Textures LOOSE"**.

Why: LMCC ships 828 LOOSE 1K textures, and loose files ALWAYS beat files
inside a BA2 no matter what order the mods are in. The only thing that can
beat a loose 1K file is a loose 2K file.

**Step 5 — Install 2k Face makeup and Kirs freckles upscale.**

**Step 6 — Drag the left panel into this order** (remember: LOWER = WINS):

```text
Looks Menu Customization Compendium      <- highest of the block, loses to everything below
Looks Menu Compendium 2k Textures FIXED
LMCC 2k Textures LOOSE                   <- your extracted mod from step 4
Kirs freckles upscale 2K
2k Face makeup                           <- bottom = wins everything
```

**Step 7 — Check you got it right (30 seconds, no game launch).**
In the left panel, double-click **Looks Menu Customization Compendium** →
**Conflicts** tab. It should show basically ALL of its files as **losing**
(overwritten by your 2K mods). If LMCC is winning anything under
`textures\...\FaceDetails`, your order is wrong — it must lose everything.

Second check: MO2 **Data** tab (right panel) → browse to
`F4SE\Plugins\f4ee.ini` → the "Mod" column shows who provides it → open it
and confirm 2048. Then browse to
`textures\actors\character\Character Assets\FaceDetails\Kirse10\Brows01.dds`
— the Mod column must show one of your 2K mods, never plain LMCC.

**Step 8 — CoTaP.**
1. Install the 2k BA2 Repository file and the CoTaP Standalone.
2. In CoTaP Standalone, hide or delete its loose `textures` folder if it has
   one (double-click the mod → Filetree → right-click `textures` → Hide) —
   only the esp should be live. The 2K BA2 mod supplies the textures.
3. Right panel → Plugins tab: drag **CoTaP.esp** BELOW
   `LooksMenu Customization Compendium.esp` and below any patch that also
   edits the Human race record. Lower = wins the race record = CoTaP's full
   tint list (with LMCC rows merged) is what the game uses.
4. Install PaTRaN's presets.

**Step 9 — Rusty Face Fix.** Install the legacy 1.2.1 file; in the FOMOD
pick **Everybody** and ESL. This automatically repairs the engine's
"brown/dark face on NPCs" bug on save load — you'll want it because NPC
face-replacer packs that don't ship pre-baked faces (like the Synthetic
Facelift series) trigger it constantly.

**Step 10 — Test in game.** New game or `slm 14` in console → Brows → pick a
TrophiHunter / Kirse / Xenius brow: it should appear on the face instantly.
Markings → Kirse freckles / JTesmer moles: same.

## Troubleshooting

| What you see | What it means | What to do |
|---|---|---|
| Option shows in LooksMenu but nothing paints on the face | A 1K texture is winning that file | Left panel: find the file in the Data tab, see which mod wins, drag your 2K mod below it |
| Brownface on everyone | Buffer/texture mismatch on SHARED paths (SkinTone, lipstick...) | Make sure no generated/janky mod overrides shared vanilla tint paths; only authored 2K packs |
| One NPC has a dark head or a hard dark line at the neck; fixed by save+load | Engine's runtime face bug | That's what Rusty Face Fix is for; make sure you installed 1.2.1 "Everybody" |
| Purple/magenta patch on a head or body | A plugin points at a texture that no active mod provides | Find which mod you disabled recently and re-enable it, or provide the texture |
| Brow/freckle options completely missing from the menu | A plugin loading after CoTaP.esp is overriding the Human race record | Right panel: drag CoTaP.esp lower |

## Do NOT Do These (All Tested, All Failed)

- Don't set `bUnlockTints=1` in f4ee.ini hoping it fixes non-painting tints.
  It doesn't.
- Don't try to fix LMCC via LooksMenu's F4EE tint JSON injection. Bulk
  injection caused new-game hangs, twice.
- Don't "upscale" or regenerate face textures yourself with image tools —
  wrong DDS formats caused brownface. Use the authored 2K packs listed above.
- Don't install LMCC's own optional 2K textures or the HD DLC fix — the
  FIXED pack + makeup pack replace them properly.

## Side Notes (July profile; mechanisms still valid)

- HiPoly Faces REDUX is only in the list for the Heather Casdin HiPoly
  overhaul (https://www.nexusmods.com/fallout4/mods/70197, needs
  HiPolyFaces.esp active). The July safe configuration kept only
  `HiPolyFaces - Main.ba2` mounted, its Textures.ba2 OFF so X-SENSUOUS stayed
  the skin, and its three F4EE JSON files neutralized to `[]` (the Textures.ba2
  later had to stay mounted for the seamless kit; see below).
- X-SensuousCore.esp references `malebhed_*` (back-of-head) textures that
  X-SENSUOUS doesn't ship — the local mod "FW HiPoly Male HeadRear Texture
  Patch" provides them. If male NPCs get purple head-backs, that mod got
  disabled.
- Full forensic history (wiped 2026-10-30): `D:\Fallen World\Codex Notes\CLAUDE_FINDINGS_MODLIST_PRIORITY_INVERSION_2026-07-02.md`

## The stack as rebuilt on 2026-10-31 (profile "Fallen World", all layers verified 2K; untested in game as of 2026-11-05)

After the reinstall the face is vanilla 1K by default (no X-SENSUOUS, no CoTaP, no RFF). With no 2K skin or makeup, every PaTRaN preset mixes 1K and 2K layers and brownfaces.

Order, first line wins: FW CoTaP Face Texture Specular Fix (+CoTaP path) > FW CoT 2K Upscale Fixed Loose (+CoTaP path) > FW CoTaP 2K Fill-ins > FW f4ee 2048 Tint Buffer > FW CoTaP Standalone LMMC (cds74 version) > PaTRaN CoTaP Standalone Looksmenu Presets > (PaTRaN NPC replacers, disabled) > EXTRA hair colors > TBOS-AntoHairPack > Unfair Skin AIO 2K Face (Vanilla, K Makeup, No Eyes) > Real HD Face Textures 2k (Main + Missing + FH). Plugins: `CoTaP.esp` right after `LooksMenu Customization Compendium.esp`; `ExtraHairColors.esp` + `TBOS-AntoHairPack.esp` after `ParagonHairs.esp`. Base LMCC `textures` folder renamed `textures.mohidden`. After this all 109 PaTRaN presets/NPCs resolved every diffuse/mask layer at 2K.

Traps:
- **Base LMCC's 828 loose 1K files hide its own 2K BA2** (loose beats BA2). Keep them hidden.
- The PaTRaN "(cds74 ver)" plugins need the "cds74 ver LMMC" `CoTaP.esp`, which adds tint slots 45352–45367 (CoTaP Brow 1–16).
- `CoTaP.esp` references 36 `textures\CoTaP\` paths no download ships. A fill-in mod copies the Real HD / Unfair 2K versions there. **Never fill them with vanilla 1K.**
- Unfair "Fair" skintone ships 975 baked NPC FaceCustomization textures that clash with Fallout Anomaly's facegen: use the Vanilla variant.
- **Race-record conflict:** `FallenWorld_Frozen_Fixes.esp` (loads ~610) overrode HumanRace after CoTaP.esp. It is LMCC's 1320-tint record plus real edits (DATA, AHCM/AHCF, 19 TTEC). A 3-way merge patch (`FW CoTaP Race Patch.esp`, ESL, 25 masters; base = Frozen with its real edits reverted) loads right after it: Frozen's record plus CoTaP's 67 inserted tint slots = 1387 TETI, max 45367. Rebuild it whenever Frozen_Fixes, CoTaP or LMCC update. If faces break, check first: that patch is the last HumanRace override, LMCC loose still hidden, f4ee at 2048, nothing 1K outranks the 2K mods. Check "who wins HumanRace" on any list with CoTaP (see the troubleshooting row "options missing").
- Rusty Face Fix is not in this profile.

## CoTaP Standalone install rule (D:\fo4, 2026-04-28)

For the standalone workflow (`CoTaP.esp` + `CoTaP - Textures.ba2`, textures live at the custom `Textures\CotaP\` path) **do not install "Collection of textures and presets" (Nexus 30019)**. Its loose textures at the vanilla `Character Assets` path hit shared TXSTs: male NPCs get rust faces, female NPCs get pitch-black faces (shared files like `Bruising01_d.dds`, `CheekBlemish*.dds`, `AGCP*.dds`). The screenshot guide that says to install them is for the non-standalone 15-NPC-plugin workflow. Install the standalone BA2 + the `cds 7.4` LMMC `CoTaP.esp` (ESL, masters Fallout4.esm + LMCC) + preset JSONs (`F4SE/Plugins/F4EE/Presets/`) + optionally Unfair Skin. Diagnostic: rust males plus black females after a CoTaP install = loose vanilla-path textures; disable that mod first. The plugin's 1,091 vanilla-path TXST refs are optional overlays; missing ones only make those overlays unavailable.

## Header laws, skin and neck seam (Fallen World July, 2026-07-03..04; the mod stack is gone, the rules are not)

- **DDS header law: face-stack files consumed by the chargen bake (face diffuse, FaceDetails, tint masks) need LEGACY headers (fourcc DXT5 / BC5U).** A DX10-header face diffuse gave instant brownface. Other loaders (body, load-hang masks) behaved the other way. Rule: match the header style of the working neighbours of whichever loader consumes the file, and dump the header before shipping. texconv: legacy = omit `-dx10`; DX10 = pass `-dx10`. DIY upscales/conversions caused brownface repeatedly.
- **The "neck seam" on a Fusion Girl was the head-rear mesh drawing X-SENSUOUS part 2's `femalebhed_d.dds`, which is a teal-white ghost ARTWORK, not skin.** Chain: FG `FemaleheadRear.nif` covers the neck and upper-back bib; its TXST is empty, so it falls to `basehumanfemalerear.bgsm` → `Femalebhed_d/n/s`. Proof: rendered neck pixels were blue-dominant (74/77/78; skin was 114/101/97). Vanilla FO4 has no bhed file (head-rear maps into the body texture); bhed is a CBBE/FG convention. Fix: copy FG Core's `femalebhed_d/n/s` (uppercase `.DDS` for _n/_s: lowercase globs miss them) over it, tone-baked ×(1.008,1.022,1.035) BC1 legacy. **Photo-mode screenshots land in `overwrite\Root\Photos`; sample rendered pixels numerically with PIL instead of reasoning from texture statistics.** Raw texture-stat equality does not equal rendered equality (head, head-rear and body use different shading paths): matching body to face in texture space made it worse (bright neck, dark back); body and bhed must move together in ±5% steps checked against screenshots. Warm face that stops at the JAW is makeup, not a seam; only a boundary at the clavicle or upper back counts.
- HiPoly REDUX "Seamless Kit" worked after: skin.json ONLY in F4SE; the 2K compatibility pack (Nexus 58950 file 299343: 2K SeamMask_d / SeamMaskMulti_d / Seamlesshead_n) because HFR's stock masks are 1K against a 2048 tint buffer; BA2 1.6 meshes (the FG overlay meshes flapped); a face diffuse baked as `base × lerp(1, gain, SeamMaskMulti alpha)` in legacy DXT5, and a head specular hem scaled toward the body's measured values (the spec step was the visible border). The user accepted the residual hairline as the engine floor: stop iterating. Rejected variants: back-region warm layer, distribution-matching affine, flattened normals (skin went matte).
- **F4EE tint JSON injection into the CoTaP 3,945-entry tint table is banned**: it scrambled tint addressing (dead lip/blemish sliders, brownface at confirm, morph mangle on MCM apply) and correlated with new-game load hangs (intermittent, "russian roulette"). The "Seamless Neck (Any Diffuse)" effect can only be delivered by the offline bake.
- **LooksMenu skin overrides are forbidden in this setup** ("Body → Skin" or anything calling `BodyGen.SetSkinOverride`, including HFR's MCM seamless flow): they reliably reset or mangle the player's face morphs here. Solve skin needs at file/record level (loose winners, BGSM edits, small plugin override). Recovery when morphs reset: reload the saved preset on top.
- **Rusty Face Fix "Everybody" deadlocks the new-game chargen confirm whenever runtime female face textures mismatch pre-baked facegen** (after any face-texture change): both frozen Papyrus logs ended at `RustyFaceFix.FixActorHead()` + `Cannot find limb 'Head1'`. Law: character creation with RFF OFF, hard save, then enable RFF for play (mid-save enable is its designed use). New-game post-confirm also runs a workshop/SS2 settlement-init storm (45+ DailyUpdates, ~2 min of chug): normal, give it time.
- Darling Skin (Cridow, Nexus 76049) was tried as an HFR-compatible FG skin: with X-SENSUOUS Core's loose skin BGSMs still active, CC-confirm froze twice. Disabling Core also removed its BA2's 356 shared 2K tint masks, so the 2048 buffer baked vanilla 1K masks (brownface on both sexes); a loose copy of those masks fixed it. **Rule: a skin mod's BA2 can be the load-bearing provider of the shared 2K mask layer; keep those masks alive on any skin swap.** Warm Darling tone was rejected as spray-tan against the pale calibration (Pale used).
- Wrist/hand seam (D:\fo4 2026-05, Vanilla Opulence): if the body is redirected by a BGSM (CBBE NPC HeadRear Fix Remake points the body at its own textures), hide the skin mod's `basefemalehands_d/n/s.dds` so hands fall back to the body's tone. Never hide the body skin BGSM itself: VO body and hands then do not match and the seam gets far worse.

## Brownface and skin replacers (D:\fo4 JBISH TESTING, 2026-05-04)

- Valkyr Face Texture Fair Skin (1K and HD) and Oni face/body retexture produced a brown player face even on a NEW save; vanilla and Vanilla Opulence were fine. The user always starts a new save, so never suggest facegen, showracemenu or baked-save causes for a player brown/black face: it is texture, material or format. Cause unsolved (lead: `basehumanFemaleskinHead.bgsm` specular). Do not recommend non-vanilla-tone replacers without finding the mechanism.
- Guard against double tint: a mass facegen bake on top of CoTaP/PaTRaN double-tinted everyone.

## Chargen hover toggle (unsolved, 2026-05-24)

In Vault 111 chargen with LooksMenu the face shows rosy SSS and lip gloss while a top-level slot is hovered and loses it inside sub-menus, on every preset. **Boosting the BGSM baseline (`SubsurfaceLightingRolloff` 0.5→1.5, `SpecularMult`, `Smoothness` ×1.5 in `basehumanFemaleskinHead.bgsm`) failed**: the baseline stacked with the on-select boost into an oily look; reverted by `.mohidden`. Do not propose BGSM boosts again. Open hypotheses: wetness set by F4EE on hover, a chargen quest/IMOD change, or the LooksMenu SWF. Tools: decompile `Interface/LooksMenu.swf` (JPEXS FFDec), inspect `F4EE.dll` exports, test `Actor.SetWetness`. A related camera-angle theory (highlights bounce off-frame in the sub-menu camera) was recorded and not confirmed. BGSM v2 byte offsets used (verify before reuse): header 63 bytes, 9 length-prefixed texture strings, then rim/backlight, `SubsurfaceLighting` byte, rolloff float at 0x153, specular color 3×f32, `SpecularMult` at 0x164, `Smoothness` at 0x168.

## Facegen for NPC replacers (PaTRaN, VEFS; 2026-11-05..06)

- **PaTRaN NPC replacers run on runtime faces by design** (ACBS flag 0x04 "Is CharGen Face Preset"). Plain PaTRaN plugins also revert fields from UFO4P/FWHardcore/SF/HiPoly (VMAD, AIDT, perks), so the installed form is a set of per-winner patch ESLs (`FW PaTRaN Face Patches`, 17 ESLs, 63 NPCs, master list = the winner's masters + the winner so its bytes copy verbatim) carrying only face subrecords (PNAM HCLF MWGT NAM7 FMIN QNAM MSDK/MSDV TETI/TEND MRSV FMRI/FMRS) plus the chargen flag; 0 non-face diffs against the winners. Rebuild when a winner changes. THBrows 2.0 goes below the face stack; Cait uses the Vanilla variant (Barbie needs the missing `pmp_hair`); Kim Hairstyle (Nexus 76952) was a missing master.
- **Do NOT mass-bake those NPCs' faces.** MOFAM (June 2026, same CoTaP-Standalone-cds74 + PaTRaN design): every female shares ONE skin (Unfair = body, CoTaP = face; `Unfair Skin 2k.esp` loads BEFORE `CoTaP.esp` on purpose so CoTaP wins `basefemalehead`). The correct VEFS output was 121 NIFs and only 15 baked textures; a broad rebake of ~550 females brownfaced everyone (double tint), tint-stripping made it worse (dark, pinched geometry) and dropping the Orphans child textures broke children. The player's neck seam was fixed IN GAME with LooksMenu → Seamless Skin (zero files); LooksMenu per-save skin overrides can be silently cleared by preset application, so check LooksMenu → Skin before any file work. NPC seams, if revisited, are a narrow alignment job, never a rebake. Read the install's own agent notes (`AGENTS.md`, `z-GUIDE\...`, `TOOLS\custom_*.md`) before touching faces: ignoring them caused a multi-hour catastrophe on 2026-06-12/13.
- **VEFS (Vault-Tec Enhanced FaceGen System, Nexus 86374) on the Fallen World list:** `Rules\UserRules.json` was reset to `{}` so default missing-only mode applies (it skips chargen-flagged NPCs); the force-bake rules file is kept as `.disabled`, never re-enable. A run = missing-only for NPCs with NO facegen, never "Fix Face Textures". Run 2026-11-06: 736 NPCs queued (Fens 261 — Fens ships no facegen; 3DNPC 173 + Settler 28; SS2 Ch3 66; StrengthInSteel 35 ...) because Fallout Anomaly's "FaceGen Output v2" (5,751 faces) never covered them. Output mod `FW VEFS FaceGen Output` (empty-loader ESL `MY FaceGen Output.esp` + Main.ba2 736 NIFs + Textures.ba2 2,580 DDS, BA2 v1; tints 2048 legacy DXT5 diffuse + BC5 msn/s against FA's 1024 BC7/BC5), plugin right after `FaceGen Output FW.esp`. Untested in game: watch Fens/3DNPC female faces for brownface.
- VEFS mechanics: it swaps `steam_api64.dll` to the NG build for CK 1.11.246 (verify the OG hash afterwards: `81321A5C...`); needs Creation Kit Platform Extended, whose `winhttp.dll` collides with xSE PluginPreloader F4, so CKPE stays DISABLED except for the bake; launch with `ModOrganizer.exe -p "Fallen World" run -e "FaceGen Generator"` with the sandbox disabled; RootBuilder syncs leftovers into `overwrite\Root` (move them out). The MO2 profile's `custom_overwrites` routes FaceGen output to a mod.
- A tool blocked on "no Creation Kit installed" (2026-10-31) was unblocked 2026-11-05 by runtime-face patches, not by a bake.
