---
name: dtd-replaces-dynamicsnow-20260924
description: "Dynamic Terrain Deformation SKSE (192402, NMN_DeformableTerrain) is live in PBR + DEEZ CS NUTZ since 2026-09-24 and RETIRES the DynamicSnow trial trio (flipped off, folders kept); it matches land textures by EXACT file name, so an Authoria Surfaces.ini covering the 489 unlisted textures of this list was added; grasssnow01 = thin grass by the author's default"
metadata:
  node_type: memory
  type: project
  originSessionId: 44b7cfb5-b3c6-4d20-af39-2729433b285f
  modified: 2026-09-26T09:41:29.669Z
---

**09-26 status:** its log shows ONLY "v0.1.0.0 loading" after three in-world sessions - because logging is
off by default: the DLL reads undocumented ini keys `EnableLogging`, `LogDraws`, `LogGeneratedShaders`,
`LogSnowCoverage`, `ProfileInterval` (prints "Landscape colour avg ms / Geometry HS DS invocations / Shader
builds per frame") that the shipped ini never sets. Whether it is active is UNPROVEN. It is the prime suspect
for "trees aren't swaying" (new since 09-24; Dynamic Wind is alive and setting targets; Bottled's Lighting.hlsl
still has TREE_ANIM; no such report on the Bottled/CS pages) via its BSLightingShader/BSUtilityShader geometry
hooks - test = one launch with it flipped off (plans `plan_dtd_off.json` / `plan_dtd_on.json` in the session
scratchpad). Tessellation trimmed 09-26 to MaxFactor 32 / TargetSpacing 4.0 (backup in `_backups\2026-09-26 -
DTD tessellation trim`).

Standalone CommonLibSSE-NG plugin (Address Library, no d3d11/dxgi imports, no Present hook - it patches
the game's render-depth call site and lighting/utility shader geometry hooks and compiles its own
tessellation shaders). No plugin, no co-save, save-safe. Ini live-reloads on save. Perf lever
`TessellationTargetSpacing` 2.0 -> 4.0 halves its cost (~1.1 ms GPU at defaults per the author).

Replaces `DynamicShader-DynamicSnow` + `DynamicShader Core` + `Authoria - Smooth Terrain - Snow Trial
Profile` (all flipped `-` in PBR and DEEZ CS NUTZ; never run both deformation systems). Smooth Terrain is
back on its tuned `[NoDelete]` ini (iSubdivisions 2, fMaxRise 20, iSmoothedQuads 3, iGradientStep 2).
Rollback = flip the four lines back. Disabled in PICTA and the three ENB profiles.

**Texture matching is EXACT** (FNV-1a of the lower-cased file name, directory and extension dropped),
not substring - so every retexture that renames its land textures is invisible to the shipped
Surfaces.ini files. Census of this order: 922 LTEX winners -> 561 distinct diffuse names, only 72 in the
shipped lists. `SKSE\plugins\NMN_DeformableTerrain\Authoria - Seasons and Landscapes\Surfaces.ini`
(15,681 B after the 09-25 comment edits, 18 sections, 489 names, agent-validated twice) assigns the rest by
class with the author's own values (snow / dirt / mud / dry-cracked / grass / leaves / needles / sand / ash /
rock blacklist). Later folder wins, so Northern Roads / GrayCowl keep their own entries. It also detects
Seasons texture-set swaps itself ("season swap from txst").

**Pre-launch re-check 2026-09-25 (skeptic pass, all held):** DLL is Address-Library version-independent,
NoStructUse; parser is std::ifstream/std::string (no line-length cap, CR trimmed, 1011-char lines fine);
every key/Type value is in the DLL's accepted set; 0 overlap with the 79 shipped names, 0 duplicates; all
489 names are winner-LTEX diffuse names in the PBR order. Module FOLDER ORDER IS UNPROVEN (ReadMe says
alphabetical, DLL uses directory_iterator; NTFS would enumerate "Authoria..." before "A_Base") - it decides
nothing today, and `Patches/<name>/Surfaces.ini` is the order-proof place for any future override (the
commented grasssnow01 block says so; the DLL logs "'x' is claimed by both [..] - the .. wins"). Backups of
the two comment edits live in `_backups\2026-09-25 - DTD Authoria Surfaces comment edits` (never leave .bak
files inside the NMN_DeformableTerrain tree). Known cosmetic overlap: DTD `SnowSparkle = 1` AND Bottled's
new Footstep Particles feature both throw snow at the feet - pick one owner if it looks doubled. Grass keeps
the original land height while Type=Snow ground is lifted up to 35 units, so grass on snow01landscape /
snow02landscape may sit inside the raised blanket (winter swaps most ground to grasssnow01 = not raised).
The v1 archive ships no `Textures/NMN_DeformableTerrain/FootprintHeight.dds`, so prints stay circular.

**Post-launch log (`NMN_DeformableTerrain.log`, read BEFORE any relaunch):** good = "Installed
BSLightingShader/BSUtilityShader geometry hooks and the Main_RenderDepth field update (call site .., opcode
E8)", "Installed the post-opaque hook for kicked snow", "Bound vertex shader is NOT what the game's struct
describes .. Reflecting the bound one." (that is how it handles CS-replaced shaders), a "Surfaces: N
profiles covering N textures .. from 4 modules and 0 patches" summary (expect ~37 profiles / 568 names),
"Snow raise: enabled=1 height=35 weather=0", "SnowCoverage ready". Bad = "call site is not a call",
"No .. - using defaults (tessellation disabled)", "claimed by both", "unknown key", "ShaderRegistry: ..
not hooked". DTD has no reverse-Z awareness: Reverse Z stays off until tested with it deliberately.

**Seasons winter reality:** the winter form-swap sends most of Skyrim's ground to `grasssnow01` (357
swap lines), which the author files under [Grass] (thin prints, no knee-deep snow); only
`snow01landscape` / `snow02landscape` are Type=Snow. An optional block in the Authoria file (commented
out) makes `grasssnow01` deep snow - the lever if the user wants trenches on winter ground.

Related: [[dynamicsnow-nexus-plan]], [[batch-install-20260924]].

**09-26 14:20:** still no tree sway on launch 7 with DTD on (its log still shows only the loading line). DTD flipped OFF in DEEZ CS NUTZ - PBR and DEEZ CS NUTZ for the launch 8 A/B (place.py plan_dtd_off.json; plan_dtd_on.json restores; backups *.bak-dtdoff-20260926). If sway returns, DTD is the cause; then choose sway vs deformation or report to the author.

**10-24 double-check (verified on disk):** DTD is DISABLED (`-`) in ALL nine profiles. The installed DLL
is still the v1.0 build (21 Sep, 1,114,624 B, logs "v0.1.0.0"); the SkyWim plan note of 10-12 saying
"folder updated to 1.2, stays disabled" is WRONG - nothing in the mod folder changed after 26 Sep. The 1.1
archive (26 Sep, DLL 1,115,136 B) sits in `1. SKYRIM FILES` but was never installed; 1.2 (Nexus 11 Oct:
perf optimisation, no indoor updates, ENB terrain blending compat, arrow dents, 1.7/VR) was never
downloaded. The sway A/B (launch 8) was never concluded, so "DTD kills tree sway" is still unproven. The
hand-authored `Authoria - Seasons and Landscapes\Surfaces.ini` is in its own subfolder and survives an
update if the update is merged, not replaced. Smooth Terrain + its [NoDelete] ini stay enabled (not in the
two Requiem Reforged profiles).

**10-24 UPDATED TO 1.2 AND ENABLED in all four DEEZ CS NUTZ profiles** (PICTA, PBR, PICTA x ASTRALITE, base; still off in DEEEZ NUTTZZZ, PICTA EXPERIMENT, HPH, Requiem Reforged x2). Ini is the
1.2 file with MaxFactor 32 / TargetSpacing 4.0 re-applied; new keys (road-snow exclusion, extended actor
range 2304, arrow dents) at defaults. Authoria Surfaces.ini kept, 0 overlap with base. Reverse Z is ON in
CS and DTD 1.2 says nothing about it - first suspect if deformation/depth looks wrong. Tree sway still
unproven. Read NMN_DeformableTerrain.log after the first launch. Nexus MCP needed `login` re-run before
`download_file` worked (stale cookies gave "CDN URL alinamadi"). Note: notes/installs-and-updates/DTD-UPDATE-12-20261024.md.
