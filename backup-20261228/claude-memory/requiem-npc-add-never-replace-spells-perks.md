---
name: requiem-npc-add-never-replace-spells-perks
description: "HARD RULE when Requiem-patching an NPC: ADD Requiem traits/perks to the actor's spell and perk lists, never ReplaceAll. A 2026-08-21 IFD Lydia patch replaced 4 NPCs' ActorEffect and silently deleted the mod's own Flames/Healing/Firebolt; only an adversarial audit caught it."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 1bcb2901-aac4-42f0-ad1e-5f7b71ffb826
  modified: 2026-08-21T19:23:41.581Z
---

When patching an NPC for Requiem, the actor's `ActorEffect` (spell list) and `Perks` list must be extended,
not rewritten. Use `verb: Add` per entry. **Never `ReplaceAll`, and never "clear then set the trait".**

**What went wrong (2026-08-21).** A Requiem pass on Improved Follower Dialogue - Lydia set each NPC's
ActorEffect to a single `REQ_Trait_Tempering_*` entry. That deleted the mod's own spells from four actors:
the bandit assassin lost Firebolt + Flames + Healing, and Eselda, Fenrar and Eorald each lost Flames +
Healing. It also wiped four real Requiem perks off the assassin (OneHanded Weapon Mastery 1-2, Novice +
Apprentice Destruction) and a `VampireFeed` perk off four actors. The same pass got Falcius RIGHT (kept his
2 spells, added the trait) — that inconsistency is what proves it was a slip, not a design call. Nothing in
`check_errors`, the Reqtificator run, or the patch's own read-back flagged it; it took an adversarial
regression audit comparing the patch against the mod's shipped records.

**Why it matters beyond content loss.** Those spell FormIDs are Requiem's OWN repurposed spells
(`012FCD` = REQ_Destruction1_Fire_ConcAimed, `012FCC` = REQ_Restoration1_Healing_ConcSelf,
`012FD0` = REQ_Destruction2_Fire_Aimed). Deleting them removes Requiem-appropriate content, not vanilla
cruft. And restoring spells without the matching mastery perk is half a fix — under Magic Redone the
mastery perk gates the cost, so the caster barely functions.

**What IS correct to drop / not to add:**
- `REQ_NULL_*` perks (e.g. `079342` Armsman40, `079344` Armsman60, `079389` AgileDefender40) — inert, drop freely.
- `RFTI_*` perks, incl. `0CF788` RFTI_All_ActorValueModifier — Reqtificator OUTPUTS. Never hand-stamp;
  the build pass adds them (measured: +45 perks per actor on the 14:17 run).

**How to apply.** After any NPC Requiem patch, diff the patch against the MOD'S OWN record for every actor
and assert that no shipped spell or non-REQ_NULL, non-RFTI perk disappeared. A cheap python SPLO/PRKR
diff over the two plugin files does it in seconds; do not trust a per-record read-back, which only shows
what you wrote. Fixed the same day by re-adding every lost entry; verified 0 losses across all 8 actors.

Related: [[ifd-lydia-install-plan]], [[reqtificator-254-master-cap]], [[never-override-explicit-choices]]
