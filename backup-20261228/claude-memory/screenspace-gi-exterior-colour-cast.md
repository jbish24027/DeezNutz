---
name: screenspace-gi-exterior-colour-cast
description: "USER-FOUND 2026-08-22: Screen Space GI was the real cause of the exterior colour cast that six rounds of weather/volumetric plugin dimming never touched. All that dimming was REVERTED to authored. SSGI pinned off in SettingsUser.json - the in-menu toggle does NOT persist."
metadata:
  node_type: memory
  type: project
---

**Screen Space GI was the mechanism.** The user found it by toggling it in game,
after I had spent two rounds on the wrong layers.

**Why it fooled every data-side fix:** SSGI is indirect bounce light computed in
screen space. It lands on GEOMETRY and never on the sky, which is exactly the
signature we kept chasing ("whole scene washed, sky through the trees correct").
It reads the world's own albedo, so no weather record, volumetric-lighting record,
image space, or region list can influence it. It was running at `GIStrength 1.0`
with `DiffuseCubemapMult 1.0` and `UseDynamicCubemapsAsFallback true`. Dimming the
light made it WORSE in relative terms — with the direct and ambient light greyed,
the bounce was proportionally more of the picture, which is why the user said the
10% blanket "almost felt worse".

**★ THE TOGGLE DOES NOT PERSIST.** After the session where they proved it, the
saved `SettingsUser.json` still read `Enabled: true` / `EnableGI: true` — the file
had last been written in an EARLIER session. An in-menu fix here is lost on the
next launch. **Pinned durably 2026-08-22** by editing INSIDE the existing 15-key
block (`Enabled: false`, `EnableGI: false`); backup
`SettingsUser.json.bak-pre-ssgi-off-20260822`. NEVER hand-write a short block —
partial blocks are rejected wholesale and the feature runs ON
([[cs-aio-build-update-traps]]). To keep the ambient-occlusion darkening and drop
only the colour bounce, set `EnableGI` false and `Enabled` true.
See also `CS-SETTINGS-NOT-SAVING-20260822.md` for the wider persistence picture.

**Everything the cast caused, now reverted:** the whole Astralite dimming project
(rounds 2-6, ~17,000 record edits) was undone on the user's instruction the same
day — see [[astralite-dawn-dusk-tone-down]].

**THE LESSON THAT COST THE MOST:** the complaint was always "lighting/colouring
around exteriors", and I treated it as a DATA problem for six rounds because the
data was what I could search. The renderer is a first-class suspect, not a
last resort, and a feature toggle is the cheapest experiment available. When a
fix at the data layer produces NO visible change, that is the signal to stop
editing data — not to edit more of it.
