---
name: iwe-dragon-events-removed
description: "IWE has exactly 3 dragon events, only 1 is MCM-toggleable; a 6-record ESPFE patch built 2026-08-21 kills all three without losing their non-dragon siblings"
metadata: 
  node_type: memory
  type: project
  originSessionId: 747464ca-e278-42fa-8782-5f020f644ea4
  modified: 2026-08-21T21:26:08.327Z
---

User's requirement 2026-08-21: "immersive world encounters, dragons shouldn't be included."

**Immersive World Encounters spawns a live dragon in exactly THREE places.** It defines no
dragon actor and no dragon leveled list of its own — all three pull vanilla dragons into a
quest alias. Everything else dragon-flavoured in the mod (bard songs, ghost taunts, the
refugee camp "after a dragon attack", the collect-10-dragon-bones fetch objectives) spawns
nothing.

1. **Dragon Attack on a capital city** — story node `WI_SetteCLNodeDragon` → `WI_SetteCL03`.
   The ONLY non-opt-in one. Fires on entering LocTypeCity + LocTypeHabitationHasInn, and rides
   *vanilla's* settlement-dragon timer (`WIs.updateWIDragonTimer()`), NOT IWE's own
   "min days between events" slider. MCM "WI: Dragon Events" gates it.
2. **Blades Dragon Hunt** — roadside `WE_SetteBlades02` → follow-up `SetteBladesDragonHunt`.
   The encounter is three Blades walking; the dragon only exists if the player asks to join.
   The only MCM lever is the Blades faction toggle, which also kills `WE_SetteBlades01`
   "Blade vs Thalmor" (no dragon in it).
3. **Legion / Stormcloak patrol marching on a dragon's nest** — intros
   `WE_SetteQuestIntSoldiers01Imp` / `...Sons`, follow-up quest B. Also opt-in.

**The non-obvious bit for #3:** the dragon-vs-bandit/animal branch is decided by INTRO STAGE
15. Every "I am happy to help." fragment (`TIF__05F737C9/CA`, `TIF__050A876C/D`) runs
`If GetOwningQuest().GetStageDone(15) == 1 → QuestB.Start() Else QuestA.Start()`; QuestB is the
dragon nest. Nothing in the shipped .psc sources sets stage 15 — it is not reachable by
grepping for SetStage(15). Do NOT confuse the intro's `SetteSoldiersBossAnimal` /
`SetteSoldiersBossBandit` globals (script props named ObjA/ObjB) with the QuestA/QuestB pick;
those only choose the boss type of the NON-dragon mission.

**Built: "Authoria - Patch - IWE No Dragon Events.esp"** (ESPFE, mod folder
`houseCARL - Authoria - Patch - IWE No Dragon Events`, group "Authoria - Custom Patches" after
`Authoria - Patch - IHSS - Horsepower.esp`, all 4 profiles). 6 conditions-only overrides:
`GetRandomPercent >= 200` (never true) appended to the city-attack story node and to
WE_SetteBlades02's EventConditions; `GetStageDone(intro, 15) == 0` appended to the four
"I am happy to help." responses. Every original condition kept; all 6 records had Flags = 0
(ANDed, no OR chains) so appending is safe. Ledger in the mod folder's PATCH-NOTES.md, audit
in `IWE-DRAGON-EVENTS-20260821.md`. Backups `*.bak-iwedragons-20260821`.

**Why:** MCM alone gets one of three cleanly and only removes the other two by throwing away
non-dragon content with them. The patch keeps Blade vs Thalmor and the patrols' bandit/animal
missions alive, and makes the city attack survive a new save without re-setting the MCM.

**How to apply:** in-game test pending. No Reqtificator re-run needed — no NPC, item, spell,
leveled-list or container record is touched, so it does not interact with
[[iwe-install-and-requiem-patch]]. Reverting = disable the plugin. If IWE ever updates, re-check
that intro stage 15 is still the dragon marker before trusting the soldier half.
Related: [[mo2-plugingroups-must-be-updated]], [[ask-before-batch-load-order-writes]].
