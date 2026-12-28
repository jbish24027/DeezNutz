---
name: vendor-voice-outside-default-list-no-trade-line
description: HARD-WON 10-17 - the generic trade line lives in quest DialogueGeneric, whose dialogue conditions require the speaker's voice type to be in the DefaultNPCVoiceTypes form list; a vendor whose voice (own or inherited via a Traits template / leveled face list) is MaleWarlock, a Unique* or a creature voice gets no trade line, no rumours, no hellos. Fair keepers hit this; fixed by trimming the fair's face lists.
metadata:
  type: project
---

"No trade line when talking to a merchant" with a correct vendor faction = check the VOICE first. Quest DialogueGeneric (Skyrim.esm, winner Update.esm) carries the services branch and has quest-level dialogue conditions: `GetIsVoiceType DefaultNPCVoiceTypes == 1` (42 generic voices) plus the commanded-actor pair. The barter INFOs themselves are not voice-gated (only faction + GetOffersServicesNow), so the gate is invisible at the INFO level. An NPC with NO voice set is fine: the race default voice is used. Voice comes through the Traits template, so a leveled face list can hand a vendor a bad voice at random.

**Why:** the Wanderer's Fair keepers (2.0.1.3) take Traits from SkyrimFairFacesFemale/Male (203/250 vanilla NPCs); 38 entries carry MaleWarlock, MaleUniqueGhost, FemaleUniqueGhost, FemaleUniqueAzura, CrDraugrVoice, MaleUniqueDBGuardian or Galmar's voice, so ~14% of male keepers rolled mute. The user hit one ("talked to the keeper and there was no trade line").

**How to apply:** for a mute merchant, read the NPC's Voice and its Traits chain (Template + TemplateFlags, down to the leveled list entries) and test each against DefaultNPCVoiceTypes (03B4A5:Skyrim.esm). Fix by overriding the face list (done 10-17 in `Authoria - Patch - Holidays and Fair - Requiem.esp`: 201/214 entries kept; backup in `_backups\2026-10-17 - Fair keeper voices`) or giving the vendor an explicit generic voice when it has no Traits template. New game needed for already-rolled keepers. The fair's counters ("Browse") bypass dialogue via ShowBarterMenu() and always work. See [[wanderers-fair-stage-trim-20261016]], [[holidays-wanderers-fair-install]].
