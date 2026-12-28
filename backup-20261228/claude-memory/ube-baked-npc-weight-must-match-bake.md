---
name: ube-baked-npc-weight-must-match-bake
description: "Lydia brownface 2026-08-16 SOLVED: NOT weight. Her head shader's ShaderTintColor (NiOverride key 7) was 0,0,0 at load; RaceMenu only fills it on a model update. Fixed with a persistent NiOverride. Read the tint off the actor FIRST."
metadata: 
  node_type: memory
  type: project
  originSessionId: ce661f12-5b95-4ca1-814f-82df982c4898
  modified: 2026-08-16T15:58:32.338Z
---

**The bug.** UBE Lydia (0A2C8E:Skyrim.esm, race 00UBE_NordRace) loaded with a flat dark-brown
face + blank eyes on every NEW game. Console `setnpcweight 79` fixed her; scripted
setnpcweight/UpdateWeight/RegenerateHead/Disable-Enable/SetRace all did NOTHING (7 launches).
The UBE-race player and Serana (other baked UBE NPC) were fine.

**ROOT CAUSE — measured on the actor, not inferred.** Read via
`NiOverride.GetNodePropertyInt(actor, false, "00UBE_FemaleHead", 7, -1)` (key 7 = ShaderTintColor):
`0,0,0` at t+5s AND t+10s — the face-tint shader's tintColor was never written. Face composites
diffuse × FaceTint × tintColor → black tint = brown face. **RaceMenu source confirms why:**
`SKEEHooks.cpp UpdateModelSkin_Hooked → UpdateModelColor_Recursive` writes the skin tint into
every FaceGenRGBTint material ONLY when the engine calls UpdateModelSkin (a model update, e.g.
`setnpcweight`). `ActorUpdateManager.cpp` first-load path applies morphs/transforms, NOT skin
tint. So the tint is only ever right AFTER a model update. `setnpcweight` was the accidental
trigger; the number 79 was irrelevant (actor weight measured 79 = record while brown).

**Why Lydia and not Serana.** Every file matched (diffuse, shader type 4 FaceTint, flags, race,
FaceTint bake correctly derived from each record's own tint). Lydia's authored skin preset is
`HumanFemaleSkinWhite02` = 206,205,204 → her baked FaceTint is near-white → carries no colour →
her whole face tone depends on the runtime tintColor. Serana's baked tint already IS her colour,
so a black tintColor barely shows on her.

**THE FIX (landed 2026-08-16, proven by read-back `before=0,0,0 wrote=206,205,204
after=206,205,204 persisted=True`, user confirmed "it applied!").** SPID ability
(`houseCARL - Authoria - Patch - Lydia Weight Runtime`, ESL, script `Authoria_LydiaWeightFix`)
does `NiOverride.AddNodeOverrideInt(actor, true, "00UBE_FemaleHead", 7, -1, 0xCECDCC, true)` +
`ApplyNodeOverrides`. Persistent node overrides ARE re-applied by RaceMenu at load. Touches no
record → survives Reqtificator; no weight/race/rebuild. Folder/plugin still named "Weight
Runtime" — DO NOT RENAME (SPID ini + MGEF/SPEL FormIDs reference the basename); README explains.

**How to apply next time (the lesson).** On a dark UBE/custom-head NPC that a console
`setnpcweight` fixes: it is NOT weight. Read `GetNodePropertyInt(...,7,-1)` on the head shape
first. If 0 → RaceMenu tint-sync-on-first-load gap → persistent NiOverride of the record's tint
colour on the head shape. Do this before ANY file forensics. Every "file is fine" result on
2026-08-16 was true and irrelevant because the fault was a runtime shader value.

**Other state from that day:** `Authoria - Master Patch - NPCs Merge.esp` Weight 100→79 +
HairColor 0A0435→0A0434 (real merge drift, kept — harmless, correct); `Authoria - Patch - Lydia
UBE Weight.esp` (ESL, record 79) kept but redundant after next Reqtificator run; `Authoria -
Patch - Lydia PreHC Weight.esp` (ESL, PreHC weight/race) written but never enabled — delete;
2 TEST mods disabled — delete; `FemaleHead.tri` removed from `Authoria - Fix - UBE Neck Seam`
(kept: restores No Combat Expressions winning it). Backups all dated 20260815/16 in `backups\`.
Still open: her eye shapes lack tex slots 4/5 (cubemap/env mask) vs Serana → white eyes; UBE
Lydia was baked on UBE 0.53, your UBE is 0.7 (eye wetness mesh + eye shader changes).

Related: [[facegen-diagnostics]], [[racemenu-light-still-unsolved]], [[ube-neck-seam-fix]]

**2026-08-17 correction:** "Serana was fine" was an unmeasured impression. Serana's head was never the baked
UBE facegen at all — Multiform NG rebuilds it from parts (bald + dark). See [[serana-ube-multiform-bald-dark-face]].

**2026-08-17 SUPERSEDED + PARKED.** Root cause was never the tint value: her BAKED head was not loading at all
(my Lashivious type-160 retype hit the UBE races' default female lashes part -> every baked UBE NPC head
rebuilt). With the race list fixed her bake loads, and a key-7 write onto a BAKED head converts its
material and CRASHES the renderer (2 CTDs on Serana with the same write). The SPID ini of this mod is
renamed *.PARKED-20260817-...; do not re-enable. See [[serana-ube-multiform-bald-dark-face]].
