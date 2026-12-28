---
name: nodelete-block-only-three-profiles
description: The 29 [NoDelete] mods exist in only 3 of the 6 profiles, so a mod whose [NoDelete] copy is newer runs at an OLDER version in the other 3 - check per profile before assuming a version
metadata:
  node_type: memory
  type: project
---

Authoria has 6 profiles. The 29 `[NoDelete] *` mods appear in the modlist of only three:
**DEEZ CS NUTZ, DEEZ CS NUTZ - PBR, PICTA EXPERIMENT** (4283 / 4284 / 4280 lines).
They are absent entirely from **Authoria - Requiem Reforged - Main Profile**,
**- NSFW Profile** and **DEEEZ NUTTZZZ** (4196 lines each).

**Why it matters:** several `[NoDelete]` mods are NEWER copies of a mod that also exists under its
plain name lower in the order, and they sit near the TOP of modlist.txt (lines ~45-51), so they win
the file conflict. Measured case 2026-08-30: `[NoDelete] Bobbing Framework` + `Configs` are **2.0**
at priority ~50, while the plain `Bobbing Framework` + `Configs` at ~1425 are **1.2**. The three CS
profiles therefore run Bobbing Framework 2.0; the other three run 1.2.

**How to apply:** never read a version from `mods/<name>/meta.ini` alone and call it the live
version. Grep the target profile's modlist for a `[NoDelete]` twin first, and remember lower line
number = higher MO2 priority. When adding content that requires the newer version, insert it
DISABLED in the profiles that lack the `[NoDelete]` twin rather than enabling everywhere - done
this way for `Authoria - Bobbing Framework Presets - Additions` on 2026-08-30.

Related: [[stale-duplicate-output-mod-trap]], [[plugin-census-wrong-while-mo2-open]],
[[never-run-loot-manual-order]].
