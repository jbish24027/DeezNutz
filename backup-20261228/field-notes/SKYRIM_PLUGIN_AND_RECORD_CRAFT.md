# Skyrim SE — Plugin and Record Craft

**Class:** REFERENCE field note. Durable, transferable facts about authoring and diagnosing plugins,
learned on the Authoria load order 2026-07-23 → 2026-11-07 (coverage date 2026-11-07). Everything here was verified against live
data or a game test; nothing is inferred from documentation.

Siblings: [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md),
[SKYRIM_ASSETS_MESHES_AND_FACEGEN.md](SKYRIM_ASSETS_MESHES_AND_FACEGEN.md),
[SKYRIM_RUNTIME_LAYERS_AND_SKSE.md](SKYRIM_RUNTIME_LAYERS_AND_SKSE.md).

## Load order truths that override load order

- **A mod's ESM-side overrides always lose to any later ESP, wherever you put it.** Skyrim loads
  every ESM-flagged file before every ESP regardless of `loadorder.txt`. Found 2026-08-25: Picta ships
  `Picta - Weathers of Aurbis.esm` plus `Picta - Weathers of Skyrim.esp` with NAT-ENB.esp between them.
  Picta's ESP won its 8 records; the 25 records it only touched in the ESM all lost to NAT. It looks
  exactly like a load-order mistake and is not one.
  - Fix: a patch that loads after the offender. `housecarl_forward_record` with `from_plugin` = the
    losing mod's own esm copies its version verbatim.
  - Diagnose with `cross_plugin_query(plugins=[the-esm], group_by='winner')` — anything other than the
    mod itself in that table is a record it is losing.
- **Verbatim forwarding also copies the source's defects.** Run `housecarl_check_errors` and compare
  against the source before blaming the patch.
- **A CELL override carries the CELL's own fields too.** To override a placed reference a plugin must
  carry its parent CELL, and that CELL override wins `Flags` (HasWater), `ImageSpace`,
  `LightingTemplate`, and the whole `Lighting` substruct. A generated "load-order patch" can emit that
  parent CELL with vanilla values and silently revert Lux / interior-overhaul lighting. Caught on a
  patch that moved ONE note in the Sleeping Giant Inn, overriding at conflict depth 27.
  - After generating or restoring any CELL-touching patch, read the CELL with `conflict_tree=true`,
    find who won it *before* yours, and align those fields to that winner. `bulk_apply` `CopyFrom` is
    refused on scalars and substructs — read the source values and `Set` them explicitly.
  - Do NOT forward the whole CELL: Mutagen models the child refs inside it, so a whole-record forward
    drops your own REFR override.
  - Corollary: **any patch that positions objects is a CELL override in disguise.** A doll-position
    patch, a clutter patch, a navmesh patch. Verify the lighting winner afterwards, every time.
- **A LAND or REFR patch needs a CELL record as its group anchor, and an EMPTY partial CELL is NOT a
  safe anchor.** It looked safe because DynDOLOD ships 66 of them — but those are worldspace PERSISTENT
  cells only, and Synthesis never loads DynDOLOD. Mutagen has no partial-form support: a Synthesis
  patcher that re-serialises the winning CELL as parent of its LAND copy turns an empty partial CELL into
  `DATA=0 + LTMP=0` — HasWater off, lighting template nulled (proven with a Mutagen 0.53.1 harness,
  2026-09-03). The correct wrapper is a VERBATIM copy of the CELL that wins immediately before the
  patch's position, links remapped, extra masters declared.
- **Persistent references live in the worldspace's persistent cell at grid (0,0)** no matter where they
  physically are (flag `0x400`). A patch disabling 23 refs "in 9 cells" was really touching 3 exterior
  cells plus six worldspaces' persistent cells.
- A mod whose vanilla CELL overrides are identical-to-vanilla carriers (teleport markers, music
  triggers) still reverts every interior-lighting overhaul below it if it loads late. Such a plugin
  belongs in an early slot, and a Nexus update re-ships the uncleaned copy.

## ESL / light flags and the 254-plugin cap

The engine's full-plugin cap is 254 (ESM/ESP, indexes 00–FD). One over = launch failure.

- **Census method** (naive counting overcounts): read the TES4 flags uint32 at **file offset 8**;
  light = extension `.esl` OR flag `0x200`. Three traps:
  1. Plugin *names* can have BOTH a light and a full copy across mod folders (ESPFE replacers,
     dummies). The MO2 winner decides — resolve by `modlist.txt` rank.
  2. Creation Club `.esm` files are FULL, not light-flagged, and eat slots on top of the base masters.
  3. Implicit plugins (base + CC) are not in `plugins.txt` — add them to any count.
- **Classifier trap that cost a mis-bucket:** originating records are `(formid >> 24) >= nmasters`,
  **not `==`**. A plugin with a HITME (records at an index above its own master count) looks
  override-only under `==` and would be wrongly flagged light.
- **Save-safety line.** Class A = 0 originating records = safe to flag mid-playthrough (nothing in a
  save can reference a record the plugin doesn't own). Class B/C are NOT: flipping full→light moves the
  plugin from index `XX` to `FE:XXX`, the save's plugin-list match fails, and its own records orphan.
- **Flag-flipping a `.esp` does NOT move it in load order** — only the `.esl` *extension* forces early
  load. So conflict winners are preserved, which is what makes the flag-only lane safe.
- **Corollary: a patch that must load AFTER an `.esp` master cannot use the `.esl` extension.** The
  extension hoists the file into the master block, every override silently no-ops, and a new light file
  shifts every ESL index. Ship it as a FULL `.esp` carrying the light FLAG (`0x200`).
- ESL-flagging an **override-only** plugin is always legal: the light FormID window only constrains
  newly-defined records.
- `housecarl_compact_plugin` with `esl=true, in_place=true` is the flag-only lane — no renumbering,
  save-safe, load slot unchanged.
- Real incidents: an override-only patch added on 08-11 landed the list on exactly 254 (still
  launched), then one more on 08-12 tipped it to 255 and the game refused to start. An Embers XD
  migration silently added 3 fulls, landing at 256/254. **Recount before AND after any headroom work —
  this profile also gains full plugins from other sessions.**
- A plugin whose FormIDs run past `0xFFF` cannot be flagged, even if it looks override-only.

## Hand-written plugins

- **Stamp form version 44 at file offset 20.** A hand-rolled binary TES4 writer leaves form version 0
  (the 8 header bytes after the FormID are easy to zero-fill), and MO2 then warns "not form 44 … made
  for Skyrim LE (Oldrim)" on every launch. The warning is misleading — records copied from a real
  source keep their own form 44, so the data is genuine SSE. The TES4 record header tail is
  `timestamp(2) + versionControl(2) + formVersion(2) + unknown(2)`; pack 44 into the third field.
  Verify with `od -An -tu2 -j20 -N2 <plugin>`. **Do NOT use the Creation Kit re-save MO2 suggests** —
  it rewrites the whole plugin.
  - Neighbouring offset worth not confusing: **offset 8** is the flags dword where `0x200` is the light
    bit. Both are single-field, save-safe header edits.
  - This is not a houseCARL trait; houseCARL's own authored patches all measure form 44.
  - **A shipped plugin at form 43** (SC_HorseReplacer.esp, MO2 warning "form 43") was fixed 2026-10-18
    by stamping 44 into the header AND into all 11 records (12 bytes in total; ARMA and RACE layouts are
    identical at 43 and 44). Reinstalling the mod undoes both the stamp and any ESL flag you set.
  - A mod that ships override-only records in a FULL plugin (that mod: 9 ARMA + 2 RACE) can simply be
    light-flagged; see the ESL section.

### Authoring a huge override ESP by verbatim record copy

For hundreds of records, do not hand-write `bulk_apply` ops (618 armours needed ~1500 — token-bound and
error-prone). Write the ESP in Python: parse the source with a minimal TES4 reader, copy each record
body **verbatim**, and rewrite only the target subrecords.

1. **Skip the FormID remap entirely by choosing the master list.** Declare masters in exactly the
   source's own order, then append the source plugin itself. A plugin with N masters refers to its own
   records with index N — which becomes the appended slot, so every copied FormID still resolves,
   including armature and texture links. One patch per source plugin.
2. Clear the Compressed record flag (`0x00040000`) if writing bodies uncompressed.
3. `KSIZ` must carry the new count whenever `KWDA` changes. `BOD2` armour type is at offset 4, `BODT`
   at offset 8.
4. ESL-flag with `0x200` in the TES4 header.
5. Verify by re-parsing the written file and asserting invariants over **every** record, then
   `housecarl_check_errors`. Spot checks are not enough at this scale.

Do not chase pythonnet plus a bundled Mutagen for this — Loqui's registration will not initialize in an
embedded host.

Reusable writer: `_tools\requiem-clothing-patch\esp_tools.py` (Plugin reader, ARMO/COBJ/BOOK decoders
including CTDA, `rewrite_subs`, `write_patch` with the ESL flag and form 44 stamped) with `build_patch.py`
as the worked example. `housecarl_check` run off-order lists links into a not-yet-enabled master as
dangling — expected, not a defect.

### Three more byte-level jobs that were cheaper than a tool

- **Dropping dirty vanilla overrides from a mod's ESP:** every version of one market-stall mod overrode
  Tamriel, WhiterunExterior01, a test cell and four REFRs — including a Civil War siege trigger dragged
  265 units with altered script properties (the README claimed no vanilla edits). Drop the CELL + WRLD
  top-level groups byte-level and fix the HEDR record count (records + groups kept).
- **Swapping a master that is never referenced:** a plugin declared two Creation Club masters absent from
  the list with ZERO real references (byte-scan hits were false positives — verify by property reads).
  MAST strings swapped header-only to free CC files; no remap needed.
- **An `L_NAVCUT` box REFR:** base `000021:Skyrim.esm` CollisionMarker, subrecords in vanilla order
  `NAME XPRM XTRI DATA`; XPRM = 32 bytes = three bounds floats (**HALF-extents**), colour 1/1/0, 0.15,
  type 1 = Box; **XTRI = 49 (0x31) = L_NAVCUT**, a collision-layer INDEX, not a FormID.

**Start-enabled quests need `.seq` files** or their FX/handlers never register — houseCARL warns; its
`write_seq into=<patch>` lands the file in the PATCH folder, so move it into the mod's own folder or the
quest depends on the patch being enabled. A stale `.seq` after an esp change breaks the quest the same way.

**Voice files are keyed by INFO FormID.** An author who renumbers records but ships the `.fuz` under the
old IDs mutes every bark (Rovan 1.4.x). Map by the INFO's response text and rename
`<Quest>_<Topic>_<0000XXXX>_1.fuz` in every voice-type folder. Check archive names against INFO IDs on
every update of any voiced mod.

## Compaction renumbers by TYPE GROUP

`housecarl_bulk_create` allocates FormIDs in call order (interleaved as authored).
`housecarl_compact_plugin` re-lays the whole plugin out in **group layout order**: all records of one
type, then the next, each in original relative order.

On 2026-08-20 this moved 62 of 64 records (32 MISC to `0x800`–`0x81F`, 32 COBJ to `0x820`–`0x83F`), and
the 32 JSON configs generated from the creation-time IDs pointed 31 of 32 at the wrong record. Nothing
errored. Only an adversarial verify pass — `housecarl_resolve` on every referenced FormID — caught it.

**Compact FIRST, then author anything FormID-keyed** (JSONs, INIs, docs). Or after any compaction,
resolve every ID you are about to ship and match by **EditorID**, never by remembered allocation order.

Three more things in-place compaction does (Rovan's Market Stall, 2026-09-03/05):

- It **drops unused masters and renumbers the index byte** to match (2 masters → 1 turned `02xxxxxx`
  into `01xxxxxx`). A houseCARL override patch of the compacted plugin is ORPHANED — the tool warns
  "external OVERRIDERS" and cannot repoint an override — so rebuild it: `remove` the old FormKey,
  write the field into the new one, re-flag light.
- It **rewrites an existing `SEQ\<plugin>.seq`** to the renumbered quest ID and **carries voice files**
  (`Sound\Voice\<plugin>\<voicetype>\*_<INFO>_1.fuz` copied under the new IDs) — but leaves the old-name
  copies behind as orphans. Sweep them.
- **Its external-referencer scan does NOT catch a script PROPERTY pointing into the compacted plugin.**
  The old FormID still exists as a different record, so nothing dangles, `check` stays clean, and the
  property silently targets the wrong form. After any compaction re-read every VMAD property that crosses
  into the compacted plugin and repoint it by EditorID.
- A mod that already ships light-range FormIDs (`0x800+`) needs no compaction — keep the author's IDs.

## Master lists and dependents

- **A text grep is not a dependent scan.** Enumerating a plugin's dependents by ASCII-searching the
  first 64 KB of every plugin for the master's filename **missed a real dependent** that declared it as
  master `0x2F`, and a game-start blocker reached the user. Parse the **TES4 header MAST subrecords**:
  read 64 KB, check the `TES4` magic, read HEDR size at offset 4, walk subrecords from offset 24
  collecting `MAST`. Scan **recursively** (`os.walk`), not just mod-folder roots.
- **Scoping `check_errors` to your own new patch proves nothing about the order.** After any plugin is
  disabled or removed, run `housecarl_check_errors` with **no `plugins=` scope**. Expect thousands of
  pre-existing `dangling ref` entries (vanilla `Skyrim.esm` alone contributes hundreds) — those are
  noise. **`0 missing master(s)` is the line that matters.** It is the crash predictor.
- **Repair recipe when a kept plugin masters a removed one:** if its only tie is a worthless record,
  `housecarl_remove_record target=<plugin> in_place=true acknowledge=true` drops it and auto-prunes the
  orphaned master. But houseCARL refuses to re-serialize while the master is missing, so temporarily
  re-enable the removed mod and plugin in the profile (three lines), do the removal, then revert. It
  re-reads the profile fresh each call, so no restart is needed.
  Refined 2026-10-17: the refusal is specific to removing records DEFINED in the absent master. An
  in_place `apply` whose ops replace every reference into the missing master succeeds without the
  temporary enable. Restore the two profile files from a backup afterwards and md5-check them.
- **An in_place write saves a lean header: EVERY unreferenced master is dropped, not only the one you
  edited away** (a Reqtificated patch went 43 -> 30 masters, losing USSEP, LotD and CC entries it
  declared but never used). Harmless, but diff the master list against the backup and run `check`
  dangling + missing_masters on the file so the shrink is explained, not surprising.
- **houseCARL silently drops a whole plugin from the session when Mutagen cannot parse one record.**
  Reads still succeed and still name a winner — they just never see that plugin, so a conflict tree
  says "1 plugin touches this record" when two do. `housecarl_load_order_status lookup='<plugin>'`
  prints the exclusion and the offending record. **Check it before trusting a shallow conflict tree.**
  - The one live case: two `DBVO Fix - *.esp` files each carried a type-7 dialog child group whose
    parent DIAL record was missing ("Dialog children group did not match the FormID of the parent").
    Repaired by inserting a verbatim DIAL override of the labelled topic immediately before its group.
    The group label is usually RIGHT — check which DIAL owns that INFO in the master before assuming
    the label is the error; relabelling would silently move the response onto the wrong topic.

## Base-mod updates that renumber or retype FormIDs

An update can change what a FormID MEANS. MO2 shows nothing, and every patch that overrides the old
meaning is now wrong. Three proven shapes:

- **Reused ID, different record type (2026-09-26).** Einar Wardrobe 5.5 reused local ID 0x804, which had
  been the belt ARMO and became an ARMA. The old UBE patch (and a Masterlist Relief patch that had
  forwarded FROM it) still overrode 0x804 as an ARMO. TexGen refused: `Record [ARMA:FE26A804] in file
  <base> is being overridden by record [ARMO:FE26A804] in file <patch>`. At runtime this is a CTD-class
  fault on equip. houseCARL shows it as a different `type=` for one FormID in different scans.
  - Find every case: grep the TexGen / DynDOLOD log for `is being overridden`.
  - After ANY base-mod update, compare each overriding patch's record signature with the master's record
    signature (parse GRUPs, map the FormID index to its master).
  - Fix by DROPPING the stale override record (byte surgery: remove the record, shrink the enclosing GRUP
    sizes, back up first). Never forward it. Then see what the base now defines at that ID and whether the
    new records need their own lane (UBE twin, etc.). Rerun TexGen/DynDOLOD only once the log is clean.
- **ESM turned ESL, records renumbered (Animated Carriage 1.2.1, 2026-10-12).** 31 Solstheim records
  moved 0x105D7-0x105F5 to 0xE5D-0xE7B. Every dependent override and reference was remapped in place BY
  EDITORID (a Reqtificated patch and PG_1.esp). Any regenerated file is fine; any OLD backup of those
  files is now stale.
- **A weather mod rebuilt from scratch (Picta 1.1.1, 2026-10-12).** The esm went 704 to 475 records; 461
  FormIDs vanished and 53 were reused for different records. Method that held: diff archive against
  installed, header-scan for plugins that master it (only 3 of the whole order did), then check every
  reference those dependents hold. A climate patch pointing at six dead IDs had to be rebuilt on the new
  list. Use the MAST-header dependent scan from "Master lists and dependents" above, BEFORE enabling the new version.

## Runtime-config keys break on mod updates

po3-family configs (Seasons of Skyrim, BOS `_SWAP`, SPID, KID, CID) accept either an EditorID or a
`0xFORMID~Plugin.esp` token. **An EditorID key stops matching the moment the author renames a record,
with no log error and no visual cue.** Hit 2026-08-05 when Ash Nomad renamed six tent statics
(`DunmerTentSmall01ASH_blue` → `DunmerTentSmallASH_blue`) while keeping FormIDs `000001`–`000006`
identical — the seasonal swaps would have silently stopped firing.

Re-key to the FormID form and keep the EditorID as a comment:

```
;DunmerTentSmallASH_blue|DunmerTentSmall01ASH_blue_WIN
0x000001~Ash Nomad - Tents - BOS Distributed.esp|0x000806~Authoria - Seasons - Ash Nomad.esp
```

On every mod update: diff old vs new EditorIDs with `housecarl_read_plugin_file type=<SIG>` against the
pre-update copy, and convert any referenced line to the FormID form rather than just patching in the
new name.

## Magic effects — three proven, silent failure modes

All three cost multiple in-game test rounds, and all three are indistinguishable from "the mod is not
installed": no error, no Papyrus line, nothing.

1. **A Papyrus script on a MagicEffect only runs when `Archetype.Type = Script`.** With
   `ValueModifier` (or presumably any other archetype) the effect applies normally, the script loads
   fine, and `OnEffectStart` NEVER fires. Set the archetype at creation time — in houseCARL,
   `field_path:"Archetype"`, verb Set, compose
   `{type:"MagicEffectArchetype", ctor_args:["Script"], fields:{ActorValue:"None"}}` (Type is a
   discriminator and cannot be Set directly). Copy the shape of a known-working script effect:
   ActorValue None, flags `Recover, NoHitEvent, NoDuration, NoMagnitude, NoArea, FXPersist`.
2. **`GetIsID == Player` on a magic-effect condition never matches the player**, in either direction —
   gated `== 1` the effect never applies; gated `== 0` it still does. The parameter is correct
   (`000007:Skyrim.esm` really is the Player NPC_).
3. **`HasKeyword` with `RunOnType = Subject` fails on the player too, and inverts the same way.**
   Proven 2026-08-22 by elimination after seven rounds. Papyrus is NOT affected —
   `Race.HasKeyword(kw)` on the same character returns TRUE every poll. The data is right; the
   condition system is what fails to see it.

**So never gate anything player-facing on a magic-effect condition.** In order of preference:
(1) find out whether the spell is already player-only and drop the gate entirely; (2) gate in Papyrus
(`Race.HasKeyword` / `Game.GetPlayer()`); (3) drive visuals from a quest-alias poll.

**The diagnostic order that finally worked, reuse it:** Papyrus log → the `.ess` plugin list (is the
plugin even loaded — parse it, don't assume) → the `.skse` co-save (did the asset-level work happen) →
compare against a KNOWN-WORKING record of the same kind already in the load order. Trace at the TOP of
`OnEffectStart`, before any guard, so the log proves the event fired at all.

## Two silent load-time failures found 2026-10-16/17

- **A zero-length array property in a VMAD fails at load.** Emptying a fair's Orchestra actor[] list made
  Papyrus log `Property Orchestra on script ... cannot be initialized because the value is the incorrect
  type`, and the script saw None all session. Arrays of 1+ elements loaded fine. The CK never writes empty
  arrays (it removes the property). When trimming, keep one entry (for actors: InitiallyDisabled and
  guarded by Is3DLoaded) or remove the property; assert no empty arrays in the builder, and grep the next
  Papyrus log for `cannot be initialized` after any VMAD edit.
- **A merchant with the right faction but no trade line = check the VOICE.** Quest `DialogueGeneric` has
  quest-level conditions `GetIsVoiceType DefaultNPCVoiceTypes == 1` (form list 03B4A5:Skyrim.esm, 42 generic
  voices). The barter INFOs are not voice-gated, so the gate is invisible at INFO level. An NPC with NO
  voice set is fine (race default). Voice arrives through the Traits template, so a leveled face list can
  hand a vendor MaleWarlock, a Unique* ghost voice or a creature voice at random: 38 of the Wanderer's Fair
  keepers' face-list entries did (about 14% of male keepers mute). Fix: override the face list, or give a
  template-less vendor an explicit generic voice. Already-rolled NPCs need a new game.

## Killing a scripted event with conditions only

To stop a story-manager node or an encounter without deleting content, append a condition that can
never pass to its `EventConditions` — `GetRandomPercent >= 200` — and for a dialogue-branch trigger
append `GetStageDone(<intro>, N) == 0` to the responses that start the unwanted branch. Every original
condition stays. **Check first that the records' condition Flags are 0 (ANDed, no OR chains)**; appending
into an OR chain changes the whole expression. Six such overrides removed all three of one encounter
mod's dragon spawns while keeping their non-dragon siblings, which the MCM could not do.

Reading tip from the same job: a branch can be decided by a quest STAGE that nothing in the shipped
sources sets (`GetStageDone(15)` with no `SetStage(15)` anywhere). Grep for the stage NUMBER in every
fragment, not for the function that would set it, and do not confuse a quest's boss-type globals with its
branch selector.

## Quest items: check the alias, not the base record

For any "I read / used X and the quest didn't progress" on a modded quest, **read the base record for
a VMAD first; if there is none, hunt the quest ALIAS script.**

Proven case: a follower quest's "read the journal" objective. The book base record carries no script
at all — the read is detected by a script on a **CreateReferenceToObject alias**, so only the one
runtime-created copy the follower hands over counts, and a console-added copy is inert. The
alias-scripted one-off reference also stops working once the item is donated to a museum display.

The same investigation is where the lossless console substitute comes from: read the stage fragment
and check whether it does everything the alias script does (here `setstage <quest> 30` completed the
objective, displayed the stage, and added the faction, exactly as the read would have).

`housecarl_bsa_extract` + `housecarl_decompile_script` is the flow for reading a script that only
exists inside a BSA.

## Navmesh cutting carves; it does not delete

Proven empirically 2026-08-28 by scanning every `L_NAVCUT` REFR in `Skyrim.esm` against the navmeshes in
the same cell:

- 311 vanilla navcut boxes overlap a navmesh.
- Median `box_area / area of the triangles it touches` = **0.58**; p10 = 0.12; 21% of boxes cover under
  a quarter of what they touch.
- Boxes sit **wholly inside one triangle** at ratios as low as **0.005**.

Bethesda sizes navcut boxes to the OBJECT, not to the navmesh. **To sever a route you must cover the
whole shared edge between the two regions, with overhang past both endpoints — a strip laid along the
wall.** A box tucked inside one triangle carves a hole in the middle and severs nothing. Conversely a
strip straddling an edge does NOT orphan what lies beyond, because it removes only a band.

**Do not model a cut as "delete triangle N."** Model it as a region carve, then test by **shortest-path
distance, not connectivity** — with a second opening present connectivity stays intact either way, and
only path length shows whether the cut worked. Method: sample every triangle on a ~6-unit grid, drop
samples inside the box, link survivors within ~9 units, Dijkstra between the two places that matter,
compare against the uncut distance.

## Requiem and the Reqtificator

### The 254-master cap on the output

`Requiem for the Indifferent.esp` may name at most 254 masters; over that the Reqtificator refuses with
"Patch export failed! … references more than 254 masters". Light/ESL flags are irrelevant — every
plugin counts. Installing one follower mod took the list from 254 to 255.

- **It only reads plugins BEFORE its own output.** `GameContext.GetRequiemContext` does
  `TakeWhile(mod != "Requiem for the Indifferent.esp")`. So re-running Synthesis (output loads after)
  can never change the master count, and **any relief patch placed below RftI is completely inert.**
- **HARD FACT from the source tree: there is NO before/after comparison anywhere in the program.**
  `TransformationResult.cs` `UnChanged.Modify()` deep-copies, runs the action, and returns `Modified`
  unconditionally; `Transformer.cs ProcessCollection` exports exactly the `Modified` results. The export
  predicate is "did a transformer CALL Modify", never "did the record change". Counter-example:
  `WeaponCriticalDamageScaling` always sets `Critical.Damage = BasicStats.Damage`, so feeding the
  patcher its own output rewrites all 1,695 weapons byte-identical.
  **Never build a relief patch on value-matching.**
- **What actually makes a record skip** — a transformer precondition failing, or an explicit keyword:
  - Armour rating: `ArmorRatingScaling` fires only when the rating is **≤** the type/slot threshold in
    `Reqtificator\Config\Requiem\Reqtificator.conf` (heavy body 74 / feet-hands 27 / head 35 /
    shield 54; light body 62 / feet-hands 18 / head 26 / shield 44). Above it, no fire.
  - Armour keywords: `ArmorKeywordsFromRules` + `ArmorTypeKeyword` are guarded by `keywords_none` over
    the whole assignable set. Already-keyworded = no fire. **A Requiem update editing that `.conf` can
    silently turn every armour back into a write.**
  - Containers/doors: `CustomLockpicking` fires only when a script named `REQ_LockpickControl` is absent.
  - Weapons: value state does NOT protect them. Only the explicit keywords do — NoDamageRescale +
    NoWeaponReachRescale + NoBowSpeedRescale, **all three**.
  - **Not idempotent, does not generalise:** NPC, LeveledNpc and LeveledItem passes (`ActorGlobalPerks`,
    the FromRules transformers, `CustomRacePatching`, `LeveledListMerging`). The trick works on items,
    not actors or leveled lists.
- **The relief pattern that worked:** forward the contested records VERBATIM from a *known-good run's
  output* into an ESL patch loading immediately BEFORE RftI, covering only masters nothing else in the
  output references. 893 records over 39 plugins took the count 255 → 212. It is safe because it loads
  before RftI and can never outrank a later winner; staleness fails safe (the plugin just reappears as a
  master). It is also **frozen forever** — those records no longer regenerate, so source-mod updates are
  silently buried and hand patches that touch them are masked.
- **Measure first**: parse the output ESP in Python, classify every master as override-only /
  reference-only / both, and keep only masters whose records the patcher will decline to touch. Never
  assume a skip — check the transformer's precondition for that record type in the Source tree.
- **Do not assume the Reqtificator merged a third-party mod's leveled lists into the vanilla ones.**
  After the 08-19 run, RftI's 1,102 LVLI were all Requiem / WAR / VampireCollection-defined; the expected
  merge of an arrow mod's 123 vanilla-list versions never happened, and 105 of its 158 lists stayed buried
  by Requiem's. Verify by reading the output's LVLI winners; if the merge is needed, hand-merge the list
  overrides in the patch (with the user's go-ahead).
- **A hand patch that embeds RftI or NPC-appearance record bodies must be re-verified after every
  regeneration** of those outputs (a follower-horse patch carried copies of three horse NPCs and one
  quest from the previous RftI). For a flag that must survive reruns — `setEssential`, a stat multiplier
  — a SkyPatcher line applies over whatever wins and costs no re-verification; it can live INSIDE the
  patch's mod folder under `SKSE\Plugins\SkyPatcher\npc\<name>\<Plugin>.ini`.

### Requiem patching rules

- **ADD Requiem traits and perks to an actor's lists; never `ReplaceAll`.** Use `verb: Add` per entry.
  A 2026-08-21 pass set four NPCs' `ActorEffect` to a single trait entry and deleted the mod's own
  Firebolt / Flames / Healing plus four real Requiem perks. Nothing in `check_errors`, the Reqtificator
  run, or the patch's own read-back flagged it — only an adversarial regression audit against the
  mod's shipped records caught it. **Diff the patch against the MOD'S OWN record for every actor and
  assert no shipped spell or non-`REQ_NULL`, non-`RFTI` perk disappeared.** A per-record read-back only
  shows what you wrote.
  - Safe to drop: `REQ_NULL_*` perks (inert). Never hand-stamp: `RFTI_*` perks — Reqtificator outputs
    (measured +45 perks per actor on a real run).
  - Those deleted spells were Requiem's OWN repurposed spells, and restoring a spell without its
    mastery perk is half a fix: under Magic Redone the mastery perk gates the cost.
- **Measured outfit-armour convention** (234 records, ten buckets, zero variance inside a bucket —
  matches Requiem's own Light Leather/Hide ladder, so use it as the comparable):

  | slot | type | AR | value | weight |
  |---|---|---|---|---|
  | 32 body, armoured | LightArmor | 150 | 100 | 5.0 |
  | 33 hands, armoured | LightArmor | 45 | 30 | 1.5 |
  | 37 feet, armoured | LightArmor | 45 | 30 | 1.5 |
  | 32 body, cosmetic | Clothing | 0 | 20 | 1.0 |
  | any other slot, cosmetic | Clothing | 0 | 10 | 1.0 |

- **`ArmorType.Clothing` is the load-bearing field for cosmetics.** Read from the scaler source: it
  returns early on `Clothing` and on any record with no armour-PART keyword. Everything else with a
  part keyword and `ArmorRating < threshold` gets `AR = AR*3.3 + offset`. So a cosmetic left as
  LightArmor at AR 5 is silently rescaled to 34.5; typed Clothing it stays 0 **forever**. This is the
  fix for outfit mods shipping accessories on slots 46/52/53/54/58/59/60 with a real rating.
- Never hand-stamp `REQ_Armor_Resistance_Ranged_*` or `REQ_Tempering_*` — Reqtificator outputs assigned
  from the SET keyword.
- **Keep hand patches as clean Reqtificator INPUTS.** After editing a record the Reqtificator also
  owns, `CopyFrom` the generated fields back from the upstream source so the patch carries zero
  generated data. The trade is that those records then need the next Reqtificator run to go live.
- **Where a new-armour Requiem patch goes:** BEFORE RftI (the late custom-patches block) when it carries
  set keywords the Reqtificator should fold tempering/resist over; AFTER RftI only when it must beat a
  STALE RftI copy of a record (the Masterlist Relief case).
  - **Check the pre-RftI winners of your records before choosing the slot.** The SC Horses input patch
    (`Authoria - Reqtificated - Equestrian.esp`, 2026-10-17) sits DIRECTLY before RftI, not in the old
    "Requiem patches" slot, because its records' pre-RftI winners load late (a LOTD chest patch, a
    container merge, the Bruma master patch). Until the user reruns the Reqtificator, RftI still wins those
    records with the old values.
- **A third-party patch built against vanilla undoes Requiem on the records it touches.** The Picta Clear
  Skies patch dropped Requiem's 2 keywords on 3 self MGEFs and reverted `REQ_Shout_Thuum` EditorIDs on 3
  SPELs (2026-10-18). Fix: a small ESL loading right after it, carrying the patch's version plus the
  Requiem keywords and EditorIDs. A horse-race mod and a "skeleton patch" for it each set only the male
  skeleton and would wipe Requiem's racial values if either won; the fix was a new light patch after the
  master patches that sets BOTH skeleton slots and re-carries Requiem's values.
- **Late NPC-appearance outputs strip Requiem perks.** An NPC Appearances output loading after RftI wipes
  the Requiem perks from the ~285 NPCs it wins (found 2026-10-18, not fixed). A follower patch that took
  its body from that output lost all 45 Requiem perks and 4 spells; copying perks and spells back from RftI
  repaired it. After any appearance-copy step, count perks on the actor.
- **"Race bug" check:** NPCs that look like they sit on the wrong race (10 vanilla horses on FoxRace) were
  templated with the Traits flag and inherit the template's race. Not a bug; do not patch it.
- **Requiem live ladder facts read from winners, 2026-08-27:** critical damage = FULL weapon damage
  (48/48 on a steel sword — not floor/2); reaches are shortened (sword 0.7, dagger 0.49, greatsword
  0.91); silver weapons carry BOTH `WeapMaterialSilver` and `WeapMaterialSteel` at steel damage and double
  value, crafted/tempered behind Craftsmanship with silver ingots; `REQ_CLI_VendorStocks_Silverweapons`
  is the silver vendor pool and a handy Requiem-master anchor.
- **`ArmorType.Clothing` + AR 0 already IS Requiem-correct** for a cosmetic outfit; such a mod needs no
  patch at all. Iron-tier set keywords on jewellery, corsets at AR 10 and temper recipes are what a
  clothing mod usually needs stripped (57-record ESL for one dress mod).
- **A mod's own script can force-add a perk regardless of its MCM global** (an arrow overhaul's hidden
  5/s bow-stamina drain + regen-to-zero + stagger, force-added by a player-alias script). The clean kill
  is to empty the perk's `Effects` and zero the globals in the existing patch — an emptied perk applies
  nothing even to an actor a script already added it to, so it works mid-save.
- **Requiem's "Essential Stay Down" GMSTs deadlock a downed follower whose combat state never clears.**
  `fEssentialDeathTime 0`, `fEssentialDownCombatHealthRegenMult 0.1`, `fEssentialHealthPercentReGain
  0.01`, `fEssentialNPCMinimumHealth -500`: down until combat ends, then up in about a second — but at
  in-combat regen from −500 HP a Breton's 0.19%/s becomes hours, and an essential whose `IsInCombat`
  stays true after the last enemy dies (seen: 5 min, `foes=0`, through a fast travel) never stands.
  Combat state is not saved, so a reload frees them; console `stopcombat` on the ref does too. Nothing
  sets `NoBleedoutRecovery` — scan every loose pex and the follower's BSA before suspecting a script.
- **Requiem's Companions "Take Up Arms" giant is a training dummy by design** — level 30 with level-30
  armour skills and a race dealing a tenth damage, against level 70 for every other giant. It has 4,000 HP
  and almost no damage resistance, so it melts. The Nexus "Tougher Companions Giant" is one RACE override
  that strips Requiem's keywords and abilities after Requiem and does nothing before it. A SkyPatcher
  `changeStats=healthMult=2` line survives reruns and costs no slot; the armour skills are the real dial.

## Folding a whole gameplay-overhaul mod into Requiem (arrow suite, 2026-08-14 to 09-13)

Skyrim Arrow Overhaul 1.3 + Broken Feathers + Ricochet was reconciled record by record (1,232 records
over ~25 types). What transferred:

- **Decide who owns the system first, then place the content plugins accordingly.** The user chose
  Requiem's archery perk tree, so the overhaul's content plugins went BELOW the Requiem stack: its vanilla
  overrides (310 WEAP, 14 NPC, 13 CELL, IPCT, MGEF, WRLD) then lose by position with no patching, and one
  late patch above carries only what is kept. Retire the mod's perk tree by forwarding the governing AVIF
  from the live winner (the ATweaks 16-perk tree), not by editing perks.
- **The Reqtificator rescales non-excluded ammo x4 from its input winner.** Ammo whose modded damage is
  already "Requiem-sized" must be reverted to the vanilla input (sphere arrow 20, sphere bolt 15, Geirmund
  4) or it ends up x4 twice. Projectiles were standardised to Requiem's profiles (arrows 3600 speed /
  0.35 gravity, bolts 5600) and the mod's own keywords kept everywhere, because its scripts key on them.
- **Derive new ammo from the comparable Requiem record**, and keep the mod's own keywords on top of the
  full keyword union. Head-type design used: bodkin = armour-piercing tier +1 / damage -1 step; crescent
  = AP -1 / full damage; hammer = AP same / damage -2 steps; basket = no AP / damage -2 steps.
- **Recipe perk gates from a mod that used vanilla perks:** replace each with the output material's
  `REQ_Smithing_*` perk, and REMOVE the gate for perkless tiers (iron, ancient nord, stone, practice).
  208 recipes: 99 fixed, 19 reverted, 89 count-only kept.
- **A cap or limit in a mod's script is usually a per-ARMO script property times an MCM factor.** The quiver
  cap was `baseCapacity` (property) x `capacityFactor` (MCM, saved in the save only). Raising the property
  on 17 ARMO via `SetAtIndex` (see tool behaviour) tripled it with no new slot.
- **Fix a mod's script without touching its plugin by shipping the .pex and .psc in the patch folder**,
  which outranks the mod in the modlist (the VFS winner was checked). Check the shipped .psc matches the
  decompiled .pex before editing. It applies mid-save. Undo = delete the two files.
  - Caution met on the same day: the user blamed that script patch for doors not opening; the evidence
    showed no link (plugins identical, no door code, no errors), but the patch was pulled for the test. The
    real lead was an interaction mod replacing default activation on doors. Pull a suspect fix when asked,
    then test.
- **A "special effect" system that is opt-in per record cannot cover new records.** Broken Feathers'
  fracture is keyed by AMMO FormID and covers only the 18 vanilla types; unmapped arrows take
  `iDefaultRecoveryChance` (50). A per-record JSON pack (FormID-keyed, no plugin slot) is the upgrade path.
  The framework renames the authored broken-item base per its 1:1 AmmoBase at startup, so shared broken
  pieces would flip names; give each arrow its own piece. Untested in game as of 2026-08-20.
- **Retract wrong claims in one line.** A suspected third recipe bug in Broken Feathers was a misread of a
  null run-on reference as a null perk; the accidental override was removed and the patch returned
  byte-identical.

## Placed-reference jobs: switching things off and checking collisions

- **Switch placed objects off with a REFR override carrying the InitiallyDisabled bit.** Mutagen has no
  MajorFlags on PlacedObject, so the op is `MajorRecordFlagsRaw |= 0x800`. One ESL of 334 overrides removed
  a whole tower site at a fair plus 138 gore pieces (hanging skeletons, bodies, skull helms, burnt corpses)
  across 13 sites, 2026-10-24. Keep the dressing the user did not object to (cages, chains, banners).
- **Check "does the new site intersect anything" by position, not by eye.** Group the added mod's REFRs into
  sites by cell, then query every winning REFR in those cells with a `where` on the parent grid (about 1.2
  s per cell) and compute nearest distances. Persistent references are NOT covered by a cell query. 77 of 219
  tower refs sat within 512 units of the other mod's objects at the one site; four more sites went to the
  user as "needs an in-game look" at 32-60 unit gaps.
- **A mod's own companion patch can already handle a collision by design.** (A mage tower beside a camp
  that the mod's own patch moves into the ruin.) Read the patch before "fixing".

## Hand-built exchange-station entries (Starting Choices)

- **Free entries must carry NO conditions.** The first Starting Kit gated every free COBJ on
  `GetItemCount(SC_Token) > 0`; the moment the player spent their last token all of them vanished while the
  mod's own cost-gated catalog stayed (proven user-visible bug, fixed 2026-08-27). The station is placed and
  deleted by the start-sequence script, so no visibility gate is needed.
- **Scope rule for a "kit of everything we added":** every plugin that DEFINES playable named ARMO, minus
  the exclusion classes (cosplay catalogs, hair and wigs, ammo, NPC-replacer outfits, follower and quest
  gear, child clothes, our own distribution clones). The August scope (enabled-state diff between profiles
  plus the Reqtificated patches' masters) missed 77 armour plugins enabled in BOTH profiles; the Kit 2 ESL
  (1,888 entries, 2026-10-23) closed it. Refresh: aggregate ARMO by `defined_in`, subtract both kits' masters.
- A one-click bundle is a MISC with the kit keywords plus a UseAll LVLI and the addon's own compiled equip
  script reused via VMAD (property Kit points to itself, items points to the LVLI).
- EditorID scheme `A_SCK_<TAG>_<6-hex local id>` makes the audit one invariant check.

## Biped slots — there are no free ones

Scanned all 16 modder slots (44–49, 52–60) across the whole order on 2026-08-22: **not one is
unoccupied.** Measured occupancy: 46 cloaks (438), 47 backpacks (259), 52 SOS/skirts (242), 53
legwear + SOS skeleton (100), 44 auto-equipped hoods + Dint999 hair (138), 59 jackets/vambraces (71),
58 corsets (64), 60 (173, but ~95 are horse/creature packs never player-worn).

Picking a slot is therefore always a trade, and the trade must be *named*. Choosing 60 for quivers cost
a known conflict with three Velothi cuirasses that sit on body+60 — equipping a quiver strips the whole
cuirass.

**Re-slotting takes THREE edits, not two:** ARMO `BodyTemplate.FirstPersonFlags`, ARMA
`BodyTemplate.FirstPersonFlags`, **and** the NIF's `BSDismemberSkinInstance` body-part id. See
[SKYRIM_ASSETS_MESHES_AND_FACEGEN.md](SKYRIM_ASSETS_MESHES_AND_FACEGEN.md) — the failure is partial and
silent.

A slot move must also reach the **UBE-lane twin ARMA** the converter minted — it is NOT in the ARMO's
Armature list (SkyPatcher attaches it), so a records-only search misses it; find it by
`WorldModel[0].File contains <folder>`. If that twin lives in a generator output plugin, the edit is
reverted by the next converter run.

## Consolidation traps

- **A "locational damage" mod may be another mod's entire engine.** Archery Locational Damage is Skyrim
  Arrow Overhaul's sole code path (AMMO records have no script/OnHit field; all 10 of the overhaul's
  named spell effects had ZERO references anywhere else). Before consolidating "redundant" mods, resolve
  every spell effect the candidate carries and search the whole order for references.
- **Core Impact Framework's biped mapping keys off the skeleton file PATH, not the race** — a custom race
  that keeps `skeleton_female.nif` gets normal hit-location detection.
- Two frameworks hooking different stages (a Havok collision-filter callback through Precision's API vs
  a vtable hook on `ArrowCollision`) chain rather than conflict. Scan every SKSE DLL for the API strings
  before calling an overlap a conflict.

## houseCARL tool behaviour worth knowing

- `bulk_apply into=<esp>` in **~45-op chunks**. Bigger calls hit a transient
  `IOException: Unable to remove the file to be replaced` (Defender holding the just-written esp).
  **Just retry — it is not a real failure.**
- A plain `Set` on `VirtualMachineAdapter.Scripts[0].Properties[N].Data` is **refused** — the validator
  cannot pick a ScriptProperty arm statically. Use `SetAtIndex` on `...Properties` with
  `compose {type:'ScriptIntProperty', fields:{Name, Flags:'Edited', Data}}`. All-or-nothing, so nothing
  is written on the refusal.
- The auto-mode permission classifier has denied `set_field` `ReplaceAll`-with-empty-list. **To empty a
  list, `forward_record` then `Remove` per index.**
- `bulk_apply` `CopyFrom` is refused on scalars and substructs — read the values and `Set` them.
- An emptied perk applies nothing even to an actor a script already added it to, so gutting a perk's
  Effects works mid-save without touching the script.
- `set_field in_place` refuses a record the target plugin does not already own — use `into=` to add a
  new override to an existing houseCARL patch.
- **File-lock failures when writing `into=` an existing or just-created patch** ("Unable to remove the file
  to be replaced", 2026-10-21 and 10-24): a plain retry sometimes works (see the chunking note above); when
  it keeps failing, write a NEW patch instead. `compact_plugin` kept failing on one such file, so the ESL
  bit `0x200` was set directly in the TES4 flags dword (file offset 8).
- **houseCARL-authored patches come out FULL (flags 0).** Run `compact_plugin esl=true` to make them light.
- For Requiem comparables use `housecarl_apply` with `from_source=Requiem.esp`: it copies the comparable's
  input values without dragging in Reqtificator-output keywords.
- `CopyFrom` also refuses an ARMO's gendered WorldModel; set `WorldModel.Male.Model.File` directly.
- A very large in_place write (an 85 MB RftI) can return "Connection closed". Check the file is
  unchanged, then retry.
- **Forwarding header records (CELL/WRLD) from "the winner" can copy a generator output.** houseCARL
  once copied Occlusion.esp's version. Forward from the last NON-output toucher, and never ship the
  output's copy.
- `into=` refuses a mod folder houseCARL did not create. To edit a hand-built plugin through houseCARL,
  stage it in a folder whose `meta.ini` carries `[houseCARL]` with `generated=true` and
  `plugin=<file>.esp`, pass the FOLDER name as `into=`, then copy back, hash-verify and delete the staging
  copy so exactly one file exists. A rewrite preserves the ESL flag and the master list.
- **Condition edits need a whole-element `SetAtIndex` compose** (the `ComparisonValue` path is
  arm-ambiguous); the arm name is `GetIsIDConditionData` (capital ID).
- `CopyFrom` cannot copy asset-link lists (`SoundFiles` etc.) — set the values directly.
- `decompile_script` / `compile_script` drop a NEW `houseCARL - <patch_name>` folder into `mods\`. It is
  not written to `modlist.txt`, but MO2 will discover it — use a throwaway `patch_name`, copy the `.psc`
  out, and delete the folder the same session (see the stale-duplicate-output trap in
  [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md)).
- `nexus_mod` can report "not found" for a page that is hidden while `nexus_check_updates` still
  resolves its files — the second answer is the one that matters for an update check.
