---
name: iwe-install-and-requiem-patch
description: Immersive World Encounters 3.6.1 + High Poly Overhaul installed 2026-08-20 with a full Requiem patch; Reqtificator re-run owed; ledger in the patch mod folder
metadata: 
  node_type: memory
  type: project
  originSessionId: 49760b71-9b15-4038-afae-35ce8876e17a
  modified: 2026-08-20T13:42:34.437Z
---

Installed 2026-08-20 (recovered from Nexus while hidden, see [[hidden-nexus-mod-download-path]]):
- "Immersive World Encounters SE" (mod folder; Immersive Encounters.esp FULL-slot + BSA + RS Children patch esp/facegen; FOMOD options CACO/Open Cities/TGC Solitude skipped - not installed).
- "Immersive World Encounters - A High Poly Overhaul" (_ImmersiveEncountersOverhaul.esp ESL, loose facegen for 14 named NPCs).
- Both + patch inserted in ALL 4 profiles (modlist/plugins/loadorder/plugingroups); IWE after Rite of Arcana in "Gameplay - Early Loaders", overhaul + RS patch in "Visuals - NPC Visuals", tails (FWMF/HAYF) verified intact.

**Patch: "Authoria - Reqtificated - Immersive World Encounters.esp"** (ESL, mod folder "houseCARL - Authoria - Reqtificated - ...", after Reqtificated - Missives, group "Authoria - Reqtificated"). Full ledger: PATCH-NOTES.md in the patch mod folder. Highlights: 172 NPCs fixed-level by mirroring Requiem's treatment of the exact vanilla WE counterparts; 10 template-flag inherits; 3 REQ_NULL retargets; WERoad01+WE24 forwarded (IWE's BSA ships their modified quest-fragment scripts - burial = script/property mismatch) with AP's alt-start conditions re-grafted; 4 city Location records merged (winner body + IWE's event-marker rows); Hektor's Crossbow + Thalmor robe copy mirrored to Requiem comparables; painted-cow giant to L70 full Requiem giant.

**Why:** IWE's 580 NPCs were the anti-Requiem pattern (309 on PCLevelMult); everything else in the mod (food, bound weapons, leveled lists, spells) turned out Requiem-compatible by construction because Sette built on vanilla FormIDs that Requiem overrides.

**Reqtificator: ALREADY RE-RUN by the user 2026-08-20** — RFTI now wins IWE NPCs carrying the patch's fixed levels (verified: Evelyna 4, prisoner-thief 25). In-game test still pending.

**Official add-on** "Immersive World Encounters AddOn - High Poly Uniques" V1.2 (mod 50999, ESL) also installed 2026-08-20, deliberately SHADOWED below the attackdr0ne overhaul (priority HPO > AddOn > IWE; esp before _ImmersiveEncountersOverhaul.esp): all 8 of its faces sit inside the overhaul's 14 (Adderick = Adrius), so it changes nothing unless priorities are flipped — flipping requires re-deriving the patch's 7 overlapping NPC overrides + a Reqtificator re-run (see PATCH-NOTES addendum).

**How to apply:** in-game test pending. Followers (Evelyna x3, Neddvir, husky) deliberately keep PCLevelMult; hunters deliberately mirror Requiem's untouched EncHunter. IWE MCM brings SkyUI count to ~126/128 - only ~2 slots left ([[mcm-128-slot-ceiling]]). Evelyna/Neddvir use vanilla follower factions so Requiem auto-registers them - no bridge-quest alias was added.
