---
name: hayf-feeding-and-immortal-horses
description: HAYF feeding tools are craft-only at the stables workbench; the 10 ownable horses were all mortal and are now Essential via SkyPatcher inis living INSIDE the HAYF patch mod folder
metadata: 
  node_type: memory
  type: project
  originSessionId: 27fa381b-8a8f-4e13-b13a-437ed465d585
  modified: 2026-08-23T17:31:34.863Z
---

2026-08-23. Two HAYF findings, both verified against the live load order.

**Feeding tools are craft-only.** `Horse Feeding Tools` is referenced by exactly two records in the whole order: its own recipe and the feeding magic effect. No vendor, no container, no leveled list. Route: stable hand dialogue grants the three powers (Sound of Flute / Feed My Horse / Open the Packsaddle), then craft the tools at the **Stables Workbench** — 5 placed, one per city stable (Whiterun, Windhelm, Riften, Markarth, Katla's Farm = Solitude). Recipe is bucket + basket + blue/red/purple mountain flower, and the bucket and basket are craftable at the same bench. Feeding consumes 5 red apples (health) / 5 green apples (stamina) / 5 red + 2 carrots (speed). The feed effect has four blocking conditions — sneaking, running, sprinting, swimming — so "the power does nothing" is almost always the player moving. Requiem-safe: the script's food properties are the same FormIDs Requiem's food overhaul overrides.

**Every ownable horse was mortal.** Not essential, not protected: the 5 city stable horses you buy, the 3 Hearthfire horses (Buttercup/Matilda/Sojourn), Frost, and Francis (Winterhold, 3DNPC). Already Essential and left alone: Thogull, all CC wild horses + unicorn, all Witcher Horses 2.0 unique mounts incl. their Shadowmere, Arvak.

**Fix (installed):** three SkyPatcher inis under `SKSE\Plugins\SkyPatcher\npc\Authoria - Immortal Horses\` — `Skyrim.esm.ini`, `HearthFires.esm.ini`, `3DNPC.esp.ini` — each a `filterByNpcs=...:setEssential=true` line. **They live inside the `Authoria - Patch - Horses Are Your Friends` mod folder**, not a mod of their own, so no modlist/profile edits were needed and nothing changed in all 4 profiles. Look there, not for a separate mod, when hunting for them later.

**Why SkyPatcher over the patch ESP:** the 5 city horses' record winner is a hand-built Authoria Requiem patch and the Hearthfire three are already overridden by the HAYF patch — putting the flag in the ESP would have meant re-verifying after every Reqtificator run, per [[hayf-install-and-patch]]. SkyPatcher applies over whatever wins, so RFTI regeneration can't undo it. All 10 confirmed APPLIED via `housecarl_skypatcher_read`, zero conflicts or ITM.

Aside spotted while verifying: the vendor `OriSeranaUBE\OriSeranaUBE.esp.ini` has 2 lines SkyPatcher may skip — a `#` comment marker instead of `;`, and `filterByNPCs` casing. The Authoria Serana fix ini is separate and clean. See [[serana-ube-multiform-bald-dark-face]].
