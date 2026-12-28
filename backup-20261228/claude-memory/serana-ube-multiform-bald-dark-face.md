---
name: serana-ube-multiform-bald-dark-face
description: "RESOLVED 2026-08-17: Serana bald/dark + Lydia wrong face = EVERY baked UBE NPC head was runtime-rebuilt because my Lashivious type-160 retype hit the UBE races' default female lashes part (parts-vs-bake mismatch). Fixed by removing that entry from 00UBE_NordRace + Serana record-level look + extracted hair meshes. NEVER write NiOverride key-7 tint onto a baked head (CTD). Probe file technique + all lessons inside."
metadata: 
  node_type: memory
  type: project
  originSessionId: 729703c1-5e7b-49fd-aa65-cf797d26e4b3
  modified: 2026-08-17T13:33:52.151Z
---

**Symptom (2026-08-17):** Serana bald, face darker than body, wrong glowing eyes. User asked for the
Lydia tint fix. Tested the hypothesis by measurement first; the mechanism is different.

**Architecture (measured with houseCARL, not inferred):**
- Her NPC record winner = `Requiem for the Indifferent.esp` = VANILLA Serana (NordRace, vanilla parts).
  No replacer plugin touches her. Facegen keyed to her FormID = vanilla BSA only.
- `UBE Serana - NPC Replacer` (Nexus 184078, Multiform variant) never overrides her record. It ships facegen
  keyed to `SeranaMultiformNG.esp\00000801` (vampire) / `00000802` (cured), a SkyPatcher ini (race ->
  `00UBE_NordRace`), an outfit ini, and overrides Multiform's two form NPCs (0x801/0x802) with the UBE look
  (RftI carries that correctly).
- `Serana Multiform NG` DLL (v1.1.1, disassembled `ApplyPresetToActor`): sets her `faceNPC` = form, copies
  race/height/weight/bodyTint/tint layers/hair colour/face texture, `TESNPC::ChangeHeadPart(hair)` on HER OWN
  record, `Actor::DoReset3D`. Does NOT copy brows/eyes/lashes or face morphs.
- Result: her own record = vanilla brows/eyes/marks + OriSerana hair -> engine rebuilds the head from parts.
  Hair part model `meshes\!UBE\OriSerana\Hair.nif` is ABSENT from the VFS AND from the mod archive (checked
  the .rar) -> bald. Rebuilt face has no facetint -> dark. OriSerana eye part has no texture set -> odd eyes.
- Steam-encrypted exe .text: could not read the engine's rebuild-vs-load decision. Fix removes every trigger.

**Fix built (mod `houseCARL - Authoria - Patch - Serana UBE Face`, plugin `Authoria - Patch - Serana UBE
Face.esp` ESL, MGEF 0x800 + SPEL 0x801, script `Authoria_SeranaFaceFix`):**
1. SkyPatcher `npc\OriSeranaUBE - Authoria Fix\OriSeranaUBE.esp.ini`:
   `filterByNpcs=Dawnguard.esm|2B6C:race=UBE_AllRace.esp|5A184:copyVisualStyle=SeranaMultiformNG.esp|801:skin=OriSeranaUBE.esp|83A:weight=50`
   (folder sorts after the mod's own `OriSeranaUBE` folder so race is UBE before the copy).
2. Byte copies of installed (neck-pinned) 00000801.nif/.dds as `FaceGeom/FaceTint\Dawnguard.esm\00002B6C`.
3. SPID ability probe: prints `[SeranaFace]` lines (head diffuse/facetint paths via NiOverride key 9 idx 0/6,
   hair shapes via NetImmerse.HasNode, base head parts, race, weight, key-7 tint) and writes the persistent
   tint (vampire 0xA0B1B1 / cured 0xA6A098) ONLY if key 7 reads 0.
Notes file: `C:\1. AUTHORIA\SERANA-FACE-FIX-NOTES.md`. Wiring script: scratchpad `wire_serana.py`.

**Status 2026-08-17 10:35:** WIRED into all 4 profiles (enabled in DEEZ CS NUTZ + DEEEZ NUTTZZZ, listed disabled
in the two legacy Requiem Reforged profiles; mod right after the Lydia runtime patch, plugin right before PG_1.esp;
backups in `backups\serana-face-wire-20260817-102956`). skypatcher_read confirms race/skin/weight applied +
copyVisualStyle directive recognized. SkyPatcher ini split into 2 lines (race first). In-game test pending;
the [SeranaFace] probe output decides the next step. MO2 left a windowless zombie process after the user
closed it; killed it (PID 26492) before writing profile files.

**Lessons:** (1) "brownface" on a runtime-swapped NPC: check WHICH head is on the actor (facetint path,
node names) before reaching for the tint override; (2) a facegen-only replacer's HDPT model paths can be
dangling by design - any ChangeHeadPart/rebuild path exposes it; (3) `housecarl_asset_status` + archive
listing settles "was the mesh ever shipped" in two calls; (4) capstone is available (python) - DLL log
strings + Address-Library ID immediates (24246/24750 ChangeHeadPart, 39181/40255 DoReset3D) recover an
SKSE plugin's behaviour without source; the game exe itself is Steam-encrypted on disk.

Related: [[ube-baked-npc-weight-must-match-bake]], [[facegen-diagnostics]], [[never-override-user-diagnosis]]

**Round 2 (2026-08-17 11:30, post first in-game test).** Test: not dark, STILL BALD, generic face; user
realized Lydia's "fixed" face is also not her sculpted bake -> BOTH UBE NPCs render runtime-rebuilt heads.
5-agent workflow findings: INI layer clean (bUseFaceGenPreprocessedHeads absent = ON); Lydia record==bake
1:1 by part EditorID (baked shape names = part EDITORIDs, not Name fields); NO ValidRaces exclusions
anywhere ("Authoria - Vorstag Headpart Races.esp" already injects all UBE races into the vanilla hair
list); the only hard fault = !UBE\OriSerana\Hair.nif is the model of ALL THREE hair parts and shipped
nowhere; the 10:36 test was a NEW GAME and Multiform NG never logged applying (so SkyPatcher carried the
look); engine research: documented rebuild triggers = missing facegen file OR bake-vs-record part
mismatch, race is NOT compared. "Wrong face on rebuild" mechanism: the unique face diffuse lives only
inside the bake; head part records carry the generic UBE head TXST.
FIXES LANDED: (1) extracted the 3 baked hair shapes into standalone HDPT models Hair/HairHL/Hairline.nif
(structure mirrored from Lydia's WORKING Soledad F.nif: NiNode Scene Root + Spine2/Head bones + skinned
BSDynamicTriShape closure; built with _tools/smp-audit/niflib.py block surgery; dual-parser verified) and
repointed _OriSeranaUBE_HL/_Hairline Model.File in the ESL (masters now + OriSeranaUBE.esp) -> rebuilds
can never be bald again; (2) housecarl_nif_set fixed the cross-keyed slot-6 facetint in my copied
00002B6C.nif; (3) probe v2 covers Lydia too and writes Data\Authoria_FaceProbe.txt (overwrite folder,
readable without screenshots; baked head => tex0 = NPC-specific diffuse + tex6 = FaceGenData\FaceTint
path; rebuild => generic !UBE\Head diffuse); (4) moved stale "UBE Converter 3.esp.ini.bak-natsplit"
out of the SkyPatcher tree (it double-applied pre-natsplit armor values since 08-13 - SkyPatcher globs
ALL filenames, .bak/.txt included - trap worth remembering).
NEXT: read Authoria_FaceProbe.txt after the user's session. If Lydia STILL rebuilds despite full
alignment, prime suspect = custom RacemenuHeadpartsExcluder.dll (repoints 21,458 parts' race lists at
load; ini enabled=0 is the safe A/B switch).

**Round 3 — ROOT CAUSE (2026-08-17 12:00).** Probe file proved both NPCs rebuild (head tex0 = generic
!UBE\Head diffuse) and exposed `[160]00UBE_HumanFemaleLashes` in BOTH runtime part lists. `Type=160` comes
from MY `Authoria - Fix - Lashivious Lash Meshes.esp` (retypes all 85 lash parts to pseudo-type 160 so the
25 variants coexist in RaceMenu — deliberate). Collateral: 00UBE_HumanFemaleLashes is ALSO the UBE races'
default female head part; at type 160 nothing supersedes it -> every female UBE NPC carries a part no bake
contains -> parts-vs-bake mismatch -> EVERY baked UBE NPC head rebuilds (this is what actually broke Lydia
on 08-16; the tint fix only recolored the rebuild; double lashes were a visible symptom). Serana also kept
vanilla MarksFemaleHumanoid00NoGash (copyVisualStyle merges by type; donor has no marks part).
FIXES (in `Authoria - Patch - Serana UBE Face.esp`): (1) 00UBE_NordRace override removes the lashes entry
from the female default list (player is UBE BRETON — untouched; only Lydia/Serana/Multiform forms/2 chargen
dummies on this race, all with own lashes); (2) Serana record-level OriSerana look (4 parts, race, hair
colour, skin, weight 50, tint layers, FaceMorph removed) forwarded over RFTI — RE-VERIFY AFTER EVERY
REQTIFICATOR RERUN; (3) vampire-variant race clean (head+mouth only).
LESSONS: (a) retyping head parts to invalid types breaks baked facegen for every NPC whose RACE lists such
a part as default — check race default part lists before retyping; (b) runtime GetNthHeadPart enumerates
the fully AGGREGATED list (race defaults + record + extra parts) — the probe's part dump is the ground
truth the static record read can't give; (c) runtime-generated head shapes are named by part EDITORID.
In-game confirmation pending (expect headparts(12) + NPC-specific tex0 in the probe file).

**Round 4 — CRASH + CONFIRMATION (2026-08-17 14:40).** Two CTDs near Serana (11:48, 14:24): render thread on
her 00UBE_FemaleHead, material converted to FacegenTint(RGB), fault deref of a texture pointer holding my
tint floats. Probe file proved the round-3 fix WORKS (baked OriSerana diffuse + real FaceTint path,
headparts(12)) and that MY key-7 tint write converted the baked head's material -> CTD. RULE: NEVER write
NiOverride ShaderTintColor (key 7) onto a BAKED facegen head — only runtime-rebuilt heads tolerate it (that
is the only reason the 08-16 Lydia fix "worked"). It was PERSISTENT -> re-applied from the save each load.
FIXES: probe script now read-only + REMOVES the stale persistent key-7 override on both actors and
QueueNiNodeUpdate; Lydia Weight Runtime SPID ini PARKED (renamed *.PARKED-20260817-...). Awaiting user's
crash-free confirmation.

**RESOLVED (user confirmed 2026-08-17 ~15:00): "lydia and serana are fixed!"** Final probe: both heads are the
BAKES (Lydia tex0 !UBE\Lydia\Head diffuse + FaceTint\Skyrim.esm\000A2C8E.dds; Serana OriSerana diffuse + all hair
shapes; headparts(12) each; no overrides; no crashes). Probe ability left ON (read-only, self-cleans stale
overrides). Root-cause fix = the race default-lashes removal; everything else is belt-and-braces. Standing
rules from this case: (1) before retyping/renaming head parts, check every RACE default part list that carries
them; (2) diagnose "which head is on the actor" with the file-writing probe (NiOverride key 9 slot 0/6 +
GetNthHeadPart) BEFORE touching tint; (3) never write ShaderTintColor to a baked head; (4) SkyPatcher globs
every filename in its tree (.bak/.txt included).
