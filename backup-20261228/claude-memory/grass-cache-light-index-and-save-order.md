---
name: grass-cache-light-index-and-save-order
description: "NGIO .cgid files store RUNTIME FormIDs (light index at bake time); an ESL inserted before a grass plugin shifts them, but stale IDs still render - not a cause of missing grass. The engine's true plugin order (full + light arrays) comes from any .ess header via _tools/save-forensics/save_plugins.py"
metadata: 
  node_type: memory
  type: project
  originSessionId: 7374e35a-cd61-494e-b240-44c5cbc22b4b
  modified: 2026-09-03T12:19:56.942Z
---

**Facts (2026-09-03, proven from files):**
- Every grass type in a `.cgid` is written as model path + float + the grass record's RUNTIME FormID (light form = FE + 12-bit index of the plugin at bake time) + 3 flag bytes + blocks (28-byte header, u32 count, u32 stride 16, count x 32 bytes). Bake of Blackreach at 06:17 wrote Grassreach as `FE7CAxxx`; the 05:55 save's light list has `FS_BlackreachGrass.esp` at index 0x7CA exactly.
- MO2's plugins.txt position is NOT the engine index: masters are hoisted, CC files sit in front, and my hand-counted model was off by 18. The only reliable source is the game's own list: the .ess header carries the full-plugin array and the light-plugin array in engine order. Tool: `python _tools\save-forensics\save_plugins.py <save.ess> [out.json]` (needs `pip install lz4`, already installed).
- Rovan's Market Stall (light, plugins.txt line 427, installed 06:53) pushed every light plugin after it by one: NGIO's log shows Seasonal Landscapes' cliff forms go `0xfe470xxx` -> `0xfe471xxx` between the 06:22 and 07:08 sessions, and Grassreach went 7CA -> 7CB.
- **Stale IDs do NOT hide grass.** The Tamriel cache (07-18, 08-20) names Seasonal Landscapes as FE:3E8/457 and Witchy Wilderness as FE:3FE/46D; today those indices hold Simple Snow Improvements, JS Instruments, SelectYourSeason, Gildergreen Grows (no GRAS at all), and they had already moved by 08-18 when near grass was verified correct in the winter-far-grass investigation. Even full-plugin indices in the July cache no longer match (Gray Fox Cowl grass filed under Campfire.esm's index). So the engine resolves cached grass by the stored model path, or falls back to it. **Proven directly 2026-09-03 08:18:** the user found and stood in Blackreach grass and saved; that save's light list has FS_BlackreachGrass.esp at 0x7CB while every cache file still says 0x7CA. An ESL inserted before a grass plugin does NOT invalidate a grass cache. Only terrain, grass records, models or NGIO placement settings do.

**Why:** I nearly prescribed a full Tamriel re-bake plus a "re-bake after every ESL insert" rule on the FormID theory. Files disproved it before it cost the user hours.

**How to apply:**
- When a bake "does nothing", check the walk (CRDW), the file the engine requests (season suffix or base), and WHERE the player stands before touching FormIDs. See [[blackreach-grass-northern-roads-cells]].
- Need the true load index of anything (Wheeler rawIDs, cache IDs, log FormIDs)? Parse a save, do not count plugins.txt. Related: [[save-file-forensics-for-visual-bugs]], [[wheeler-rawids-die-on-esl-change]], [[grass-cache-partial-regen-method]], [[crdw-cache-staleness]].

**2026-11-12 full .cgid layout (parsed end to end, byte-exact):** u32 type count; per type: u32 name length, model path, f32, u32 runtime FormID, 3 flag bytes, u32 block count; per block: 7 x f32 (bound centre xyz + half extents), u32 instance count, u32 stride (16), count x 32 bytes. Each instance starts with 4 HALF-FLOATS = world x, y, z, 1.0. So "is there cached grass at this spot, and which model" is a 30-line Python check (struct '<3e'), no bake needed. Used on Tamriel 3,-3 (Whiterun gate): the 10-25 Smooth cache has only sparse Sedum on `LFieldGrass01NoGrass` ground (reads as bare); the July cache had Seasonal Landscapes Field_Green/Clover there.
