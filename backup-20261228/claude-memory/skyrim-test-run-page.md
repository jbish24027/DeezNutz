---
name: skyrim-test-run-page
description: "Authoria Test Run" artifact (https://claude.ai/artifact/Lvrp9gzu4e41mYA4makGGz) = the user's clickable Skyrim test checklist, Works/Problem + notes, self-saving; built 11-16 from the Fallout "Fallen World Test Run" page
metadata:
  type: reference
---

Source file (durable since 11-26): `C:\1. AUTHORIA\_tools\game-test-driver\test-run-page\authoria-test-run.html`; auto-run notes live in its `var AUTO` map (label "Auto run 11-26"); items live in its `var ITEMS` array (data copy in `skytest/data.js`).
Built 11-16 from WHAT TO TEST.txt (Desktop) at the user's request ("like the Fallout one"); 47 checks, confirmed items in the footer.
Read the user's marks back with Artifact action "read" (state JSON is the `<script id="state">` block).
**How to apply:** when new fixes land, add rows here and keep Desktop WHAT TO TEST.txt in step; republish to the same URL with `url`.

**12-09:** live page edited in place with mcp__claude-artifacts__edit_version (slug a162c0ae-2733-4568-a352-a62c22056443; keeps the user's marks; no full read needed): 4 new rows (needshud, innfreeze, seranabanter, hammerfell), new AUTO notes (sos, guards, men, prisoner, nsr updated), label 'Auto runs 11-26 to 12-09'. Local source mirrored (backup .bak-20261209). Now 52 rows.
12-09 later: second in-place edit (men, prisoner, hammerfell notes; devotion + lucienhelgen file-check notes); local mirrored.

**12-09 afternoon:** live version `1796840851-dc2e`+1 (get_artifact before editing). Added: tekla (4 Northern Folk dresses pass jump test; Beltestakk shows a leg at the side a few s after landing), keys (Right Shift shoulder swap works). Hold tour `results\20261209-1241-tour2` clean, 12 places. Route `cnf1` = dress jump test (IDs FE243801/0D/2D/0F), `keys1`. Rows left with no automatic note all need the user's eyes/ears: faces, smoke, wayfarer, ivbos, carry, ride, luna, baby items, kaidanstory, misc. Runner numeric scan codes work as `key 54`; `coc RiverwoodOrigin` does not exist (use `coc Riverwood`).
**12-09 late:** tours tour3 (`results\20261209-1447-tour3`) + tour4 (`20261209-1534-tour4`) clean = 41 places; misc AUTO note added. cnf2: wedding dress + Romerike/Setesdal/red Beltestakk/Nordland sleeves pass; Beltestakk slit closes ~10 s after a jump (design has slits=True). "White pelt" in Falkreath/Riften inns = snow leopard hide in sun, capture clips HDR - NOT a bug. Bad coc names (do not reuse): Blackreach01, SolitudeRadiantRaiments, DLC1HunterHQ01, WinterholdCollegeHallofElements, RiverwoodOrigin; `coc Riverwood` lands at a shrine outside town (no chimneys) - smoke stills are a dead end (3 tries). Route trick: `consolekeep <cmd>` + `clickat X Y` + snap = More Informative Console shows the clicked object.
**12-09 evening:** partywalk route (Save17 party moved to coc Riverwood, 30 walk legs) clean: 3 talks in 23 min, no stuck poses. tour2night (22:00) clean on rerun. Hammerfell hem closed (see smp-empty-panel note).
**12-10:** user asked why the counter stayed at 18: it only counted rows THEY marked. Added AUTOPASS list (25 ids) so unmarked rows that passed my machine test count too (pill 'N passed Claude's test'); user marks still win. When a new row passes a machine test, add its id to AUTOPASS. Live version 1796894651-5804.
