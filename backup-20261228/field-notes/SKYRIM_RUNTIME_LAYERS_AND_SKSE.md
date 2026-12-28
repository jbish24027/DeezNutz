# Skyrim SE — Runtime Layers, SKSE Plugins and Papyrus

**Class:** REFERENCE field note. What a modern load order does *outside* the plugin file, and how it
lies to you when you look at records. Learned 2026-07-23 → 2026-11-07 (coverage date 2026-11-07).

**The single most transferable lesson in this file:**
**houseCARL's "winner" is RECORD truth, not RUNTIME truth.** On 2026-08-18 three consecutive rounds
edited a TREE record's wind fields through an ESP patch, and each round was reported as "confirmed
active" because houseCARL showed the patch winning. It changed nothing in game — an SKSE framework was
re-applying its own JSON values at runtime and the record field is never read. The user had to push
back three times.

**So: before touching a record, ask which runtime framework could own that symptom.** Lights, tree
sway, animation, keywords, item stats, NPC appearance, outfits, icons and UI are all owned by runtime
layers in a modern list. And **never report a fix as confirmed on file-level evidence alone** — say
plainly that it is unverified until the user tests.

## Where runtime state actually lives

Several frameworks keep their live state in the **SKSE co-save**, and the JSON on disk is only an
export. Editing that file does nothing.

- **OES NG** restores all outfit and assignment state from the co-save (`Loading savedata... /
  Succesfully loaded protobuf data for ArmorAddonOverrideService`). The DLL then overwrites the file on
  the next save. To change it from disk: edit the JSON, then load it in game via MCM → Settings →
  **"Import from JSON"**. Export first, always — **Import is a whole-document replace**, so importing a
  stale file silently untracks actors and destroys co-save-only state.
  - Write the JSON as UTF-8 **without BOM**. PowerShell `Set-Content -Encoding UTF8` adds one and
    Import then fails to parse. Genuine exports start with byte `0x7B`.
- **IED**'s live display config is likewise in the co-save; editing the profile JSON does not change a
  running save — the profile must be re-applied in the in-game IED UI.

### The co-save CAN be edited directly

OES's state sits in the co-save as **clean protobuf with no checksums**, so a surgical byte edit works
and survives load. Proven on 54 and then 61 co-saves.

- Plugin chunk signature `'tzOc'`; two subchunks: `'SOAA'` (outfits + assignments + modes) and `'SCSO'`
  (cache). The separate `'SOS '` chunk is only the loaded-mod cache — **not** the assignments.
- SOAA protobuf layout: field 1 = enabled, field 2 (repeated) = outfits, field 3 (repeated) = actor
  assignments, field 4 = playerInventoryManagementMode, field 5 = npcInventoryMode. The player is keyed
  `0x14|Skyrim.esm`.
- To delete one assignment: remove its whole field-3 record (key byte + length varint + body), then
  decrement BOTH the SOAA subchunk length and the plugin chunk length by the same amount. There is no
  global checksum.
- **ALWAYS verify by re-walking every plugin chunk to EOF** before writing. A save whose walk does not
  land exactly on EOF is corrupt. Also assert: outfit count unchanged, assignment count exactly one
  lower, modes unchanged, target key gone, size delta equals the cut.
- **Co-saves live in the MO2 PROFILE saves folder**, not Documents.
- **Dynamic Armor Variants keeps its overrides in the co-save as plain JSON** (plugin chunk `FVAA`,
  chunk `OVAA`, no checksum): `{"overrides":[{"actor":20,"variants":["HT_HiddenHelmetHairOnlyPlayer"]}]}`;
  a clean save reads `{"overrides":null}`. Fastest triage: `grep -a HT_Hidden *.skse` across the
  profile's saves. `_tools\dav-cosave\dav_cosave.py scan|clear` edits one override out with the same
  EOF-walk / length-delta / read-back assertions as the OES tool (header here is 20 bytes). A chunk it
  writes is byte-identical to DAV's own. DAV registers Save, Load AND Revert callbacks, so a pause-menu
  load is enough to drop a stuck override once cleared.
  - **The symptom:** "my wigs won't show". Helmet Toggle 2 hides headgear by applying a DAV variant
    that replaces **biped slot 31** with an invisible mesh — slot-based, so EVERY slot-31 item (wigs)
    renders as nothing while it is applied. Its `HT_IgnoreHeadgear` keyword only stops HT *managing*
    an item; it does not exempt it from an applied slot replacement.
  - **Why it sticks:** `OnObjectUnequipped` resets HT's state (`iTypeOfHelmet = -1`) for any item with
    `ClothingBody` among other keywords — **a cloak carries `ClothingBody`** — without calling
    `ResetHiddenVariant`, and the reset is keyed on the remembered armour, so the override is orphaned.
    HT never calls `ResetAllVariants` and has no MCM reset. In-game recovery: the manage-helmet hotkey
    while wearing something on slot 31 (not guaranteed). Durable guard: give the wig `HT_IgnoreHeadgear`
    via KID so HT never picks it up.
  - `DynamicArmorVariants.log`'s "Failed to parse serialized data" on every clean load is BENIGN: DAV
    writes `null` for an empty map but its deserialiser accepts only an array; `Revert()` has already
    cleared the map. Do not read it as a damaged co-save.
- **OES re-tracks the player on every new game**, and its "removing current set outfit" log line is a
  NO-OP for the player (source: with no location/world outfit, `RefreshArmorForActor` returns early on the
  player — only untracked NPCs fall back to their default outfit). The 2-second poll fires it on every
  water entry/exit, so the line is noise, not an outfit change. Untrack only if it ever matters:
  `_tools\oes-cosave\oes_cosave.py remove <saves> "0x14|Skyrim.esm" --apply`.

### Saves are evidence, not just state

- SE saves are LZ4-block compressed. A ~40-line C# LZ4 block decoder via `Add-Type` decompresses a
  29 MB body in ~40 ms, after which searching for a runtime FormID proves what the save actually holds
  (regular = `modIndex<<24|localID`; ESL = `0xFE000000 | slot<<12 | localID&0xFFF`, slot read from
  `skse64.log`'s remap table). That turned a "the head part isn't saving" theory into a fact in one
  pass — it *was* saving.
- **The save's own `plugins` + `light` arrays are the runtime order the session used** — the ground
  truth for any index-model question.
- The player's race is in the `.ess` header: magic `TESV_SAVEGAME`, then hdrSize/version/saveNumber,
  then wstrings name → level → location → date → **raceEditorId**.
- **For "something looks wrong at location X", the save pins the camera.** Player position is global
  data type **1**, not type 3; the file-location table's offsets are absolute into the UNCOMPRESSED
  layout, so subtract header + thumbnail bytes or every table lands in garbage.
  - **HARD TRAP: the save's `rotZ` is the CHARACTER's heading, not the camera's.** True Directional
    Movement decouples them and SmoothCam offsets further. A slope test built on rotZ produced a
    confident, wrong answer. Instead, **project the candidate cell boundaries onto the screenshot and
    see which one lands on the edge** — that needs no precise heading and is checkable by eye.
  - **Objects placed at a known height are free survey markers.** Water lilies sit exactly at the water
    surface; lilies on dry ground with stems exposed prove the surface is not drawn and measure how
    deep it should have been.
- **The engine's true plugin order comes from a save, never from `plugins.txt`.** MO2's line position is
  not the engine index — masters are hoisted, Creation Club files sit in front — and a hand-counted
  model was off by 18. `_tools\save-forensics\save_plugins.py <save.ess>` prints the full-plugin and
  light-plugin arrays in engine order (needs `lz4`). Use it for any Wheeler rawID, grass-cache ID or
  log-FormID question.
- **MCM settings are per save.** `_tools\save-forensics\save_globals.py <save.ess> "<Plugin.esp>" 0x853`
  reads GlobalVariable values (globalData type 3) — it proved a "new" undress behaviour had been on in the
  previous character's saves too. Trap fixed on the way: file-location-table offsets count from a
  virtual uncompressed file; subtract header + screenshot (the script probes base / base+8 / 0 and keeps
  the one whose formID-array count is sane).
- **The player's inventory, worn and favourited, is readable from the `.ess`**
  (`_tools\save-forensics\save_inventory.py <save.ess> <out.json>`). Layout from Resaver's
  `ChangeFormACHR`: INITIAL (27 bytes for MOVE) | [havok] | int32 + 4 | [form flags] | [base] | [scale] |
  actor extra-data list | INVENTORY (vsval count; item = refID + int32 count + vsval nLists + per list
  vsval nEntries + entries) | ANIMATIONS | unparsed tail. Extra entries: 22 Worn, 23 WornLeft, 36 Count,
  37 Health, 40 Charge, **73 HotKey — favourited = value −1** (0..7 = hotkeyed), 153 TextDisplayData,
  155 Enchantment, 156 Soul, 159 UniqueId, 160 Flags.
  - **TRAP: RefID type 0 is an index into the formID array MINUS ONE** (0 = null). An older
    `changeforms.py` indexed without the −1 and misnamed every item. Do not reuse its `resolve()`.
  - **Negative-count entries are the removed starting-kit deltas** relative to the base record (iron
    sword, torches, lockpicks…) — present in every save and benign, not corruption.
  - NPC ACHR inventories have no fixed prologue: brute-force the inventory-block offset by scanning
    every offset for a well-formed list. A negative count there = removed relative to the base record
    (a follower's signature weapon at −1 proved it had been taken).

## Runtime-index fragility: rawIDs

**Outfit Wheeler stores each outfit piece as a `rawID` — a RUNTIME FormID with the load-order index
baked in.** Disabling ONE ESL-flagged plugin drops every later light index by one and invalidates every
stored rawID at once. Full-plugin entries are untouched, which is the tell: after a break the only
surviving pieces come from non-light plugins.

**The corruption is self-healing in the worst way.** On load the DLL re-resolves each stale rawID
against the NEW order, finds whatever mod now occupies that index, **rewrites the entry's `plugin` name
to match**, and saves the file back. After one launch, entries that landed on nothing are dropped and
entries that landed on something now name a completely different mod's item — and a consistency check
reports them as perfectly consistent, because the file is now self-consistent garbage.

Real damage: 77 items across 11 outfits became 24; two outfits emptied to zero; surviving entries
pointed at unrelated mods. Symptom the user saw was "it wasn't even switching outfits" — the wheel was
equipping items she does not own.

- **A uniform index delta across unrelated mods means a load-order mismatch, never per-item
  corruption.** That rename pattern is the diagnostic.
- **The JSON lives in `overwrite/`, which is SHARED by all profiles, but a rawID is only valid for ONE
  profile's load order.** Switching profiles invalidates the whole file exactly like adding a plugin
  does. A helper script must derive the profile from `selected_profile` in `ModOrganizer.ini` — a
  hard-coded profile path silently computed every rawID against a load order the game never used.
- Keep a **snapshot in plugin + localID form** (no rawIDs) — it is the only load-order-independent
  record and the only thing that survives a break. Re-run it after every deliberate outfit change.
- **A consistency check is CIRCULAR right after a reindex** (both sides use the same function). To
  actually verify the index model, read the plugin lists out of the `.ess`.
- If a break is already saved, do NOT repair the live file — restore from the snapshot or a dated backup.

### The rest of Outfit Wheeler's mechanics, from disassembly (2.x — see the 3.0 section for what changed)

- **Unlike OES NG, its JSON IS disk-authoritative.** The DLL logs `Successfully loaded data from
  disk: …PrismaOutfitWheel.json` at kDataLoaded and again post-load-game, so hand-editing the file
  WORKS. Write UTF-8, no BOM. The same instinct on OES is a silent no-op — check per mod.
- **`rawID` is the ONLY item field that works; the plugin+localID path is DEAD CODE.** The
  deserialiser calls `TESDataHandler::LookupForm(localID, plugin)` and keeps the result only if
  `formType == 0` — the classic `LookupForm<TESForm>` footgun, since `TESForm::FORMTYPE` is
  `FormType::None`. Armor is formType `0x1A`, so that test ALWAYS fails and every item falls through
  to `rawID`. **An entry written with `rawID: 0` is silently dropped at load** — it never reaches the
  wheel, the log still says "Synced N wheel outfits", and nothing changes in game.
- **Index counting gotcha for computing a rawID:** `plugins.txt` omits the ~60 implicit masters and CC
  plugins entirely (they still load and still consume indices), while a bare asterisk-less line in it
  IS an inactive plugin to skip. **Walk `loadorder.txt` and treat "absent from plugins.txt" as
  active.** Getting this wrong shifted every index by 12 full / 48 light.
- **There is no "keep these items on" feature** — not in the wheel UI, not in the INI, not anywhere in
  the binary. What a swap does: resolve the target outfit's FormIDs; collect every worn item filtered
  to ARMO, not NonPlayable, `GetPlayable()` true, and **`HasPartOf(0x200)` false — anything on slot 39
  (shield) is skipped**, the ONLY exemption; unequip each worn item whose FormID is NOT in the target
  list; and with `bAutoStashInactive=1` `RemoveItem` each stripped piece into the wardrobe chest,
  i.e. **out of the inventory entirely.**
- **So the fix for "keep my backpack and jewellery on" is to put those items into EVERY saved
  outfit** — the strip loop skips them, and auto-stash also skips anything in the active outfit's list.
- **The wardrobe chest is unreachable out of the box in every version.** The DLL resolves it by EditorID
  (REFR EditorIDs are not in the runtime map) and then hard-coded `LookupForm(0x800)` / `(0x801)` — but
  the shipped ESP places it at local `0x5901` (2.7), `0x000002` (2.8, 3.0). With a dead chest the swap's
  RETRIEVE phase is skipped and the EQUIP phase finds nothing on the player: **"outfits save fine but
  equipping does nothing"** is this bug. Fix: renumber the chest REFR to `0x000800` (4 bytes; file offset
  `0x20F` in 2.7/2.8, `0x156` in 3.0) — re-apply on every update, and check the DLL's expected ID
  (`mov edx,0x800` near the resolver). The 2.8+ swap guards `RemoveItem` on a null chest, so a dead chest
  is inert, not destructive; the 08-23 "auto-stash destroys items" reading was disproven for 2.8.
- **`wardrobeContainerFormID: 0` in the JSON proves nothing** — the 3.0 writer hard-codes 0 and never
  reads it back. Proof of a live wardrobe is a save change form for the chest with
  `CHANGE_REFR_INVENTORY`, the CLOUD inventory tab showing items, or a "Transferred from Wardrobe Chest"
  notification.

### Outfit Wheeler 3.0 (2026-09-03) — what an unlogged update changed

The author still publishes no changelog; everything below is from the DLL, the JS and the game.

- **The settings INI moved** to `Data\SKSE\Plugins\OutfitWheeler.ini` (sections `[Hotkeys]`,
  `[Gamepad]`, `[AutoSystem]`, `[Appearance]`); the old `MCM\Settings\` path is gone from the binary, so
  custom binds silently revert to defaults unless the file is moved. Bools are `1/0`.
- **The item loader now resolves plugin + localID FIRST** (`LookupLoadedModByName` → compile index →
  `(idx<<24)|localID`, light `0xFE000000|(idx<<12)|(localID&0xFFF)`) and falls back to `rawID` only if
  both fail. The 2.x "rawID is the only field that works" rule is obsolete from 3.0; a light-index shift
  no longer scrambles outfits by itself (proven 09-04: an ESL insert moved zero items). Keep the
  snapshot habit anyway. The game rewrites the JSON into a per-actor shape
  (`actors → "0x00000007" → profile → wheels`) on first save — a helper must read both shapes.
- **Regression: every piece the wheel equips is force-equipped** (`ActorEquipManager::EquipObject` with
  the `forceEquip` stack byte = 1 at all six call sites = Papyrus `abPreventRemoval`), so nothing it puts
  on can be unequipped in the vanilla inventory or in the wheel; its own `UnequipObject` calls pass 0, so
  it cannot undo its lock either. 2.8 passed 0 everywhere. Patched (`patch_forceequip.py`: six sites →
  0, the manual item-toggle's unequip → 1 so already-locked pieces can be freed by clicking them). The
  fingerprint is the x64 stack-argument byte before the call; nothing in the UI, log or settings hints.
- **"Re-select to unequip" was a 2.x feature 3.0 dropped** (the gamepad hint went from "A: Equip /
  Unequip" to "A: Equip Outfit"; a worn full outfit is simply re-equipped). Restored UI-side in `app.js`
  (`patch_reselect_unequip.py`): re-selecting the worn outfit calls the DLL's stash-slot task (auto-stash
  on) or per-piece toggles. **Trap:** the DLL's stash/retrieve/toggle TASKS rebuild the wheel with edit
  mode HARD-CODED on (`mov dl,1`), dropping Play Mode into the 3D studio — the script forces the rebuild
  back to Play Mode by a rebuild COUNTER, not a clock, so a real edit-hotkey open is never suppressed.
- **The auto system never equips anything.** The swap has ONE caller, a lambda built only in the
  EquipSlot JS listener. The evaluator fired by cell/location/combat/menu events only tracks context,
  marks the worn slot (exact worn-set match — never true with a quiver or jewellery on) and runs
  auto-stash. `bAutoCity/Home/Swim` are never read; the master flag has no INI key or checkbox and
  defaults ON. Patched OFF (`patch_autosystem.py`, one byte + the modal default) as the test of the
  user's water-outfit diagnosis.
- The version resource is finally truthful (3.0.0; 2.8 said 2.7.0). Check on every update: the `.ini`
  path strings in the DLL, `mov edx,0x800`, the ESP's REFR FormID, the INI key set, and every `--check`.

## OES: Automatic mode physically removes items

Symptom: a worn item silently LEAVES the player's inventory (not unequipped, not a display issue) on an
outfit change.

OES NG has a **Player Inventory Mode** and a separate **NPC Inventory Mode**. "Automatic" means the
system ADDS/REMOVES outfits to the character's inventory, backed by an `ActorVirtualInventoryStash` and
an `ArmorConflictsWithOutfit` check — so armour that conflicts with the applied outfit is pulled out of
inventory into a hidden stash.

- **The conflict test is slot-based**, so changing an item's biped slot changes what OES eats.
- Player and NPC modes are independent.
- "Immersive" mode means the actor must already HAVE the piece to wear it — the cost is that a piece
  the player is not carrying stops rendering.
- OES assignments key on the **PlacedNpc reference, not the NPC base**. Writing the base FormID silently
  no-ops.

**Diagnostic route that worked, in order and all cheap:** DLL string dump for inventory verbs → the
mod's UTF-16 translation file (the authoritative description of each mode) → the exported settings JSON
(which mode is actually set) → the SKSE log (which actor, how often).

**TRAP hit on the way:** a backpack's slot was read from the plugin that DEFINES it and a wrong root
cause was announced. **Always read the load-order WINNER (`winner_fields=true`) before naming a cause.**

**A follower rendering naked in ONE slot** (body off, everything else fine) under OES: `showinventory`
showed the body present with no `- Worn` tag, and a console `equipitem` also failed — which clears OES as
the cause. The AI re-asserts OUTFIT items and reverts non-outfit gear, and with
`AllowExternalEquipment = false` OES blocks the AI's equip while the AI's unequip still lands, so a slot
deadlocks empty. Fix by overriding the NPC's Outfit record to hold the wanted pieces (and omit anything
that contests a slot another framework grafts onto body armour).

## Dirt and Blood: the bath strips every worn slot, and only a key starts it

With "Unequip Clothes When Bathing" ON, `PlayBatheAnimation` unequips weapons, torch, shield and every
armour in slots 30–62 (except the ignore list — wigs) into `Clothing[]`, plays the wash, then equips them
back. A bath starts ONLY from the wash hotkey, the wash-followers key, or soap; "Water Required For
Bathing" makes it happen IN water, which is why it looks water-triggered. `Dirty_Swimming` only removes
dirt spells. The settings JSON (`SKSE\Plugins\DirtAndBlood\UserSettings.json`) is read at `OnConfigInit`
(new game) or MCM Maintenance → "Load user settings" only — `OnGameReload` does not re-read it — and two
copies can exist in different mods with different hotkeys; the winner decides. For any "clothes come off
in water" report, ask whether a wash key or soap was used first.

- **Do not present this bath as the cause of a symptom the user says is new.** On 2026-09-05 it was
  offered for "outfits change in water"; `save_globals.py` showed the toggle global (`Dirty_WashingAutomaticClothes`,
  0x853 in the ESL-flagged D&B esp) was already 1 in the previous character's saves, the user rejected
  it, and the setting was restored. Read the save's globals before blaming a toggle.
- **"Can't bathe here" (Kaidan's tent barrel) is D&B's water gate, not a missing feature.** The wash
  checks combat, weapon drawn, soap (global 0x82D), then water (global 0x86A: Wade in Water spells OR a
  nearby object in the four waterfall formlists). A placed barrel is in none, so the message is "Stand in
  shallow water first." The route that would work without a plugin is a FormListManipulator ini adding
  the barrel to `Dirty_ListofWaterfalls256` (offered, not applied as of 2026-09-13).
- **An animated undress can be added in the tweak script** (2026-10-24): `PlayBatheAnimation` plays IEA's
  `unequipcuirass` then `unequipboots` before the strip and stores both in `Clothing[]` for re-equip
  (untested in game as of 2026-10-24).
- **Eating Animations and Sounds' "DAR installation may have failed" popup is not a broken DAR/OAR.** The
  placeholder clip carries an event that casts a debug spell with that text, and it plays only when OAR did
  NOT swap in a real clip. Each EAS folder has one condition (an active effect with keyword `aa_EAAS`), so
  the warning means the food's eating effect was not on the player when the clip started. Ask which food
  and which pose first.

## MFO (marth Follower Overhaul): the gambit board and its one oversight

- **Per-NPC exclusion outside the in-game board does not exist in 1.0.x** (84 ini keys, none an actor
  list; no Papyrus API; board state only in the co-save; every tracked follower auto-seeded a default kit
  with "Always → LootEquipment"; an EMPTY board is re-seeded on load). Since 1.1.3 the board's Followers
  tab has a per-follower checkbox that makes MFO leave that follower alone — still per save.
- **The conservative posture** (both ini layers — `MCM\Settings\MFO.ini` WINS over
  `SKSE\Plugins\MFO.ini`, edit both): `bLogistics=0 bEconomy=0 bAutoRetreat=0 bMagicLoadout=0
  bDollsMode=1 bCommandTarget=0 iCastControl=0 bHmsRedistribute=0`. With those it cannot touch gear,
  inventory, outfit, appearance, targeting or casting.
- **Except one path above every gate:** `HealExcludedWeapon()` runs every 5 s per follower out of combat,
  no ini switch, and fires on `Catalog::IsExcluded(id)` — the Synthesis catalogue's exclusion list, which
  holds every quest/unique weapon, i.e. every custom follower's signature weapon. It strips the weapon
  and hands it to the PLAYER (`[heal] … excluded '<weapon>' → returned-to-player`). Written for invisible
  CREATURE weapons; the IsExcluded half is the oversight (everywhere else that predicate means KEEP).
  Unchanged through v2.0.1. Patched (`_tools\mfo-heal-patch\patch_heal.py`, 2 bytes `75 18` → `90 90`,
  pinned to the 1.1.4 CI artifact hash; `--check` after every update).
- `bLogistics` stays 0 for a second reason: the default loot gambit scores held gear while SKIPPING
  excluded weapons, so a signature-blade wielder reads as unarmed and equips corpse junk.
- **`MFO.log` is a free per-follower combat-state and health probe:** `[sense]` lines are emitted only
  while `IsInCombat()` is true; `foes=` counts live targets of the follower's combat group;
  `confidence = 0.6·hp + 0.2·st + 0.2·mg` (×0.9 − 0.135·foes in combat, floor 0.15). A follower logging
  `foes=0` at confidence 0.2 for five minutes is down and stuck in combat state.
- Hotkeys: the focus-fire key defaulted to DIK 43, colliding with Campfire's build key — MFO does not
  swallow keypresses, so both fire. Rebound; a global key census across every readable config is the
  method.
- Synthesis: the git patcher `MFO.Synthesis` needs Mutagen/Synthesis version type **Match** (its listed
  versions are newer than the profile's manual pins) and writes only `SKSE\Plugins\MFO\mfo_items.json`.
  A Synthesis group NAMED "MFO" would output `MFO.esp` and shadow the real plugin (author-documented).

## Follower and quest alias fixes: the general mechanisms

Four separate follower bugs in 2026-10 reduced to these mechanisms. Check them in order before blaming a
follower framework.

1. **An alias that auto-fills at game start makes the engine count the NPC as a follower.** If a
   Start-Game-Enabled quest alias carries `CurrentFollowerFaction` and has a Unique Actor / Forced Ref fill,
   the NPC is at faction rank 0 from the first frame. The engine treats rank >= 0 as "active follower" and
   moves them on fast travel, teammate flag or not. Vanilla's DialogueFollower alias has NO fill and is only
   filled by `ForceRefTo` in SetFollower; mod copies that add a fill break that. Side effects: the
   wait/trade/dismiss menu shows before recruitment, and sandbox packages gated on faction rank never run.
   - Tell: Walk With Me's diag line `teammates=0 in CurrentFollowerFaction=4` (rank holders, no teammates).
   - Example: Flint the Minotaur 2.5.0 (`EGG1FlintFollower`) and Gore's `HD1GoreVigilant` aliases
     GoreCH1/2/3 on 2026-10-17.
   - Fix: null the alias fill (ALUA) so it stays empty until SetFollower. Check first that nothing
     conditions on `GetIsAliasRef` and that the quest scripts do not read the alias. Where the chapter
     logic NEEDS the fill (Gore), drop the factions instead. An existing save already has the alias filled
     and saved, so the in-game dismiss line must be used once (it clears alias and factions).
2. **Aliases filled only on load never fill in a new game.** Gore 1.8.25 `ForceRefTo`s Remiel into the
   `HD1GoreMeet` / `HD1GoreFollowerScenes` aliases only in `OnPlayerLoadGame`, and `ForceRefTo` is a no-op
   on a stopped quest. Symptom: the companion's scene line never plays (Gore used his solo lines).
   Workaround: save and reload while they stand there.
   - **Failed fixes, one line each, do not repeat:** (v1) alias Unique Actor = Remiel failed (she has two
     refs, the real one and a marker-room copy); (v2) alias Forced Reference = the real ref failed in a new
     game; (v3) a quest script doing `OnInit` -> 0.25 s timer -> `ForceRefTo` failed because RunOnce quests
     are not reset on start, so `OnInit` fires only at game start while the quest is stopped and the script
     returns; the log had zero lines from it.
   - **What worked (v4, confirmed in game 2026-11-03):** the script `OnInit` traces "waiting for quest
     start", polls every 1 s until `IsRunning`, then `ForceRefTo` + trace and stops (also stops on
     `IsCompleted`). Poll until the quest runs; never act once at OnInit.
   - A `Debug.Trace` at start and at fill is what proved v3 never ran. Grep the Papyrus log for the script
     name before declaring a quest script live.
3. **A quest override can carry an older VMAD/alias layout.** `Gore - Vigilant.esp` (inside the Gore mod
   folder) overrode `HD1GoreFollows` with NextAliasID 20 (base 21), 16 script properties (base 18) and 42
   dialogue conditions (base 25). Fix = forward the base plugin's `VirtualMachineAdapter`, `Aliases` and
   `NextAliasID`. **But the Papyrus errors that pointed there ("Unable to bind script ... to alias",
   "Property ... is not the right type") were upstream and persisted with the patch**: shipped
   `HD1GoreFiller.pex` declares ReferenceAlias where the esp fills placed refs. Do not expect a bind error
   to disappear when you fix a layout; test the BEHAVIOUR. Gore-follows-after-fast-travel is still
   untested; next suspects are the follow package, the `HD1NoTeleport` global, and Requiem's follower
   bridge "storage exceeded".
4. **Condition-only timing gates.** Lucien's Helgen/dragon comments were gated on `MQ102` stages only, so
   under Alternate Perspective they fired before Helgen burned. Adding `GetStageDone(MQ101 03372B:Skyrim.esm,
   1000) == 1` (AND) to four INFOs (00FB48, 00AA3D, 00FB46, 00FB4C) was written with `housecarl_apply into=`
   the follower's existing patch plugin, avoiding a new plugin slot (2026-10-25, in-game confirm owed). Why
   MQ101 1000: every Alternate Perspective path that destroys Helgen ends there. Same fix applies to any
   follower with Helgen lines gated only on MQ102.

Related: a follower's own idle bugs. **Stuck arms-out pose on followers (2026-10-25)** came from the one
generic standing-pose replacer that fit all three: NPC Situational Reactions AE's posture add-on (swaps
`mt_idle` and walk while `NSR_PostureFaction` rank is 1-8 / 11-18). Disabled by writing a `user.json` (copy
of `config.json` with `"disabled": true`) into all 16 posture folders; undo = delete them. Found by
scanning all 3,140 OAR/DAR submods for generic held-pose replacers. Which mood triggered it was never
proven (untested in game as of 2026-10-25).

## MCM: the 128-slot ceiling and the BUSY race

SkyUI's `SKI_ConfigManager` refuses registration past **128 menus** and returns −1 silently — the menu
simply never appears. This list measured **128/128** on 2026-08-28 from a live Papyrus log, with **134
distinct menus** logging a successful registration across one session, i.e. six locked out at any
moment. Array bounds in the log confirm the size: `Array index -1 is out of range (0-127)`.

- MCM Recorder looks a menu up **by display name in that same registered list**, so a menu past the cap
  can never be played back — playback stalls on "Waiting for X MCM to load".
- The obvious fix, *MCM Limit Upgraded*, is listed by MCM Recorder's own author as incompatible with it.
  The only lever is removing menus.
- Count MCM Helper menus from the real `MCMHelper.log`, not from disk.
- **To kill a menu without touching the mod:** override its quest and clear Start Game Enabled, in a
  plugin enabled only in the target profile. **New game only.**
- **Before cutting any menu, check three things or it will break the mod:** (1) does the menu script do
  work in `OnGameReload`/`LoadSettings` — "settings loader" mods put the entire settings engine inside
  the MCM script; (2) does any other script name it — sweep loose scripts *and* every BSA; (3) is its
  quest menu-only, or does it also carry aliases/objectives. Of 16 candidates only 6 survived.
- **Never cut a menu an MCM recording drives** — re-derive that protected set from the recording step
  files every time.

### A single missing MCM is usually NOT the cap

`SKI_ConfigManager.RegisterMod` does `GotoState("BUSY")` while it works, and the BUSY state overrides
`RegisterMod` to `return -2` — so every menu answering the same `SKICP_configManagerReady` broadcast
during that window is silently dropped. Dropped menus retry on later broadcasts (every 5 s ×6, then
every 30 s, forever) **but only until one succeeds**: `SKI_ConfigBase.OnConfigManagerReady` returns
early once `_configManager` is set, and `CleanUp()` then blanks any slot whose menu reads
`GetFormID() == 0`. A menu that registers and is later blanked is gone for the session and never
retries. With ~125 menus it is a lottery with a stable loser.

**Fix that works and was confirmed in game:** before MCM Recorder playback, fetch
`SKI_ConfigManagerInstance` and call `ForceReset()` (it sends `SKICP_configManagerReset`, clearing the
per-menu latch, wipes all 128 slots, and re-broadcasts), then wait for the registered count to hold
steady for several polls.

At the actual cap this is a different failure: `RegisterMod` returns −1 on the first line, before BUSY
matters, and `ForceReset()` can only reshuffle who holds the 128.

**Symptom to recognise at the cap: menus swap identity across a reset**, and some come back as raw
translation tokens (`$REQ_modname`) because the translation is not loaded at re-registration. Harmless
for manual use — the Flash layer translates at render — but MCM Recorder is Papyrus and sees the raw
token.

### Authoring MCM Recorder steps

- **HARD RULE: `page`, `option` and `choose` must be the RAW string the mod passes to `AddXOption()` /
  `Pages[]`.** If the mod uses SkyUI translation keys, use `$THE_KEY`, not the English text you see in
  game. SkyUI translates in Flash at render time; Papyrus never sees the translated string.
- The page lookup fails first: `RefreshMcmPage` calls `mcm.SetPage(pageName, mcm.Pages.Find(pageName))`,
  so a wrong page name returns −1, `OnPageReset` matches no branch, and ZERO options are added.
- **Failure is not silent-but-harmless**: each bad step spins a 30-second `FindOption` timeout and then
  throws a blocking "Could not find MCM option" message box. Five bad steps = ~2.5 minutes of stall and
  five modal prompts. A single bad name produced 682 dumped stacks.
- Tells for which form a mod uses — check its own `.psc`/`.pex`, don't guess. A string scan of the
  shipped `.pex` settles it: if the `$KEY` is in the string table and the English is not, use the key.
- **Get the menu name from the LOG, never from the plugin.** A script can assign over the VMAD
  `ModName` property in `OnConfigInit`. The `Registered X at MCM` trace is the only authority.
- Toggles are **absolute and idempotent**, not flips — the player reads the current value and only
  clicks when it differs. `Array.Find` on strings is case-insensitive.
- `OPTION_FLAG_DISABLED` does not block playback (the player calls the handlers directly), but still
  order dependent steps correctly.
- **Put a new step LAST in a recording**, so a failure cannot block anything before it.

## Config-file loaders glob EVERYTHING

SkyPatcher, Dynamic Wind, and friends scan their whole folder tree and read **every filename, including
`.bak` and `.txt`**. A stale `*.ini.bak-...` left beside a live config double-applied its values for
days. **Move backups OUT of the mod tree**, never rename them in place.

Related ordering rules:

- **Inventory Injector (I4) resolves by FILENAME alphabetical order, not MO2 priority.** A mod's icons
  appearing in SkyUI menus is always an I4 json in `SKSE\Plugins\InventoryInjector\`. Hiding one with
  MO2's `.mohidden` idiom is the cleanest fix — no mod folder, no modlist edit, undo by right-click.
- **Spell Hotbar loads every `*.csv` in its images folder via `directory_iterator` (so, alphabetical)
  and each `add_default_icon` REPLACES the key.** Two reskins redefining the same two keys means the
  alphabetically later one wins, silently.
- **Dynamic Wind Push:** the handler scans the whole `Push\` folder, so overriding an upstream entry
  requires reusing its EXACT filename (upstream names them `{FormID:08X}.json`) — a differently-named
  second file for the same FormID means two configs load and the winner is undefined.
- **Base Object Swapper precedence, proven from source (`Manager.cpp`):** reference swaps → location-
  filtered `[Forms|…]` swaps → plain `[Forms]` swaps, first hit wins; within one container the
  last-loaded definition wins unless the line is randomised. So a hold-filtered ini beats a global ini
  for the same base object, and two mods' inis coexist by design.
- **Crafting Pulls From Containers:** the ini is parsed once at SKSE `kDataLoaded` and it registers no
  serialisation — ini changes are save-safe. **Its parser deletes every space and tab BEFORE splitting
  key/value**, so a permalink to `0x…~Kaidan - Immersive Features.esp` becomes
  `Kaidan-ImmersiveFeatures.esp` and never resolves: plugins with spaces in their name can NEVER be
  permalinked, and the in-game AddLink of such a chest silently never worked. A permalink to a
  TEMPORARY reference is silently skipped when its cell is unloaded (`LookupByID` null) — home chests
  need a persistence override (REFR override, flag `0x400`) to work away from home. The shipped LotD ini
  changes `Range` and `IgnoreOwnership` too; merge, never install it verbatim.
- **Actor Value Generator aliases are scoped per source plugin.** Two AVG tomls aliasing the same
  `Variable01/02` (TK Dodge RE Addon, Everdamned) do NOT collide: `ActorValueGenerator.log` (in
  `Documents\My Games\Skyrim Special Edition\SKSE\`, AVG 2.2.9.4) shows "Actor Value kVariable01 has been
  converted into Extra Value <Name> for <FormID>" per side. AVG keys on the FormID's DEFINING plugin, not
  the winner, so records an override patch carries still convert. Grep those lines before calling an alias
  overlap a conflict.
- **A runtime exclusion by mod beats editing the distributing mod's records.** A mod that hands every NPC
  or every `JobMerchantFaction` merchant something (SPID line with no filter but ActorTypeNPC) hits crowd
  mods. Add the crowd mod's plugin as a `-Plugin.esp` exclusion in the Form filter: 14 lines in 13 files got
  `-SkyrimFairNPC` for The Wanderer's Fair (~120 NPCs x a scripted ability froze Papyrus a minute after
  arrival; found by scanning every `*_DISTR.ini`), and a copy of `BeeingFemaleSE-Opt-SPID_DISTR.ini` with
  `,-SkyrimFair.esp` on all 12 lines stopped 59 fair merchants selling fertility potions (a barter shows the
  merchant's own inventory). Ship the edited copy as a mod above the original, and re-check after updates.
- **Use a mod's own exclusion keyword when it ships one.** Followers Ride Horses 1.1.2 must never touch
  followers that bring their own horse (user rule, 2026-10-14). FRH reads `FRH_FollowerExclude`, so an
  Authoria SPID file hands that keyword to Lucien, Kaidan, Gore (and its camp and Vigilant copies), Val
  Serano, Serana (and her Multiform NG copies), Remiel and Auri. Find who owns a horse by scanning NPC_
  records of `HorseRace` per defining plugin; Inigo has no horse record (his is script-spawned) and Auri
  rides a deer, so the scan alone misses both. Do not use FRH's optional Named Horses SkyPatcher file: it
  renames the vanilla horses over Equestrian's names.
- **MCM Helper `.ini` bools are `1/0`.** A shipped file using `true/false` reads false per MCM Helper's
  own README.

## Dynamic Wind specifics

- **Tree sway is driven by per-tree JSONs in `SKSE\Plugins\DynamicWind\Trees\`, not by TREE record
  CNAM.** Keyed `<8-hex>.json` for vanilla-defined records and `<Prefix>_<6-hex>.json` for mod-defined
  ones. Editing the record does nothing.
- **Hanging signs are vanilla Havok pendulums** (bhkRigidBody chain + `bhkLimitedHingeConstraint`,
  nodes Ring01→Ring02→Ring03→Sign) that the **Push** module shoves. FSMP's own wind block is irrelevant
  — it only drives SMP-skinned meshes.
- **HARD CHECK before adding a Push entry: the winning mesh must contain a
  `bhkLimitedHingeConstraint`.** Pushing a rigid or hinge-less mesh is a silent no-op.
- Push config format: `{"FormID": "0x0EA621~Skyrim.esm", "windSensitivity": 1.0}`. Filename arbitrary.
  The token is the SPID-style **plugin-local** id — exactly what houseCARL prints as
  `XXXXXX:Plugin.esp`, so its output pastes straight in. **Push keys on the base FormID, never the
  load-order winner**, so a generator overriding the record does not break it.
- `windSensitivity` is the ONLY per-object strength knob. The global `fMinWindStrength` /
  `fMaxWindStrength` remap moves everything — trees, ivy, banners — so it is never the lever for one
  object.

## Race allow-lists

**IED presets carry a base filter (`bflt.r`) with an `allow` list of only the ~25 vanilla playable /
vampire races.** On a custom-race player every display carrying that filter is discarded before it ever
spawns — no error, no log line. The symptom looks like a missing mesh or a wrong trigger item, so the
instinct is to check model and item FormIDs, which resolve fine. **The perfect tell: displays WITHOUT
`bflt` work and displays WITH it don't.**

**Race-detection tables miss custom races too.** Devotion detects race by vanilla RACE, then
`PDV_RaceMap.json`, then RaceCompatibility ActorProxy keywords. UBE races (UBE_AllRace.esp) have none of
these, so a UBE character falls back to Imperial permanently (verified 2026-10-30). Fix: ship a replacement
`PDV_RaceMap.json` listing the UBE races in a mod above Devotion; needs a new character; merge new entries
after a Devotion update (in-game check owed).

IED encodes FormIDs as `{"id": <lower-24-bit local id, decimal>, "plugin": "<file>"}`, and the profile
has separate `f` and `m` copies of each entry — one entry is two edits.

The same class bites elsewhere: **custom races have `ArmorRace = null`, so only ARMAs explicitly
listing the race render on them, and there is no fallback.** An outfit with no matching ARMA renders
*nothing*, not a default body.

## Keyword frameworks: ORF, KID and OAR

- **Outfit Recognition Framework decides lines with `WornHasKeyword`** (2,374 of its 2,416 checks). That
  pools EVERY equipped piece, so there is no slot concept: colour and character keywords go on slot-32
  outer garments ONLY (a black boot + red dress reads as both), shape and coverage keywords go on
  whichever piece IS that thing, any slot. The published packs break the first rule on 23% of their
  colour lines.
- **Colour cannot be computed from a texture.** Whole-atlas averaging was wrong three times in four on
  dark robes; saturation-weighting let gold trim outvote a navy dress. Only black/white/grey automate
  safely; the rest was assigned by eye from contact sheets built from the WINNING texture (retextures
  change the answer) with per-item colourways read from TXST swaps (MO2S), not the mesh.
- **FormID-addressed KID lines survive the Reqtificator's EditorID renames** (zero-padded, confirmed in
  the live KID log). A review sheet built from a SORTED flattened list must be indexed through the same
  sorted map — indexing the unsorted source attaches every answer to the wrong texture.
- **OAR 3.2.0 fixed KID-created keywords not being seen at game load**, which is what makes keyword-gated
  submods (high-heel variants) fire at all; it also added the Random condition with replacer-mod scope
  that some newer animation packs need — a version bump is not cosmetic.
- **A feature quest may not be start-game-enabled.** A facial-expression mod's NPC quest (flags `0x1000`,
  Start Game Enabled clear) only ever starts from its MCM toggle; nothing runs until someone flips it.
  Read the QUST flags before assuming a feature is live. The same quest's "follower" aliases fill on the
  closest 16 `ActorTypeNPC` refs within 2,000 units — townsfolk, not followers.

## Animation: stances, movesets and what shadows what

- **Stances NG's animal names invert the intuitive order: Bear = HIGH (slow, heavy), Wolf = MID, Hawk =
  LOW (fast).** The MGEF EditorIDs (`APO_HighStanceEffect` = "Aspect of the Bear") settle it, and the
  OAR submod folders key off those effects. Pairing "low/mid/high" with "bear/wolf/hawk" in written
  order puts fast movesets on the slow stance.
- **A `BFCO_`-named animation file SHADOWS the `MCO_` one in the same folder.** Dropping an MCO moveset
  into a folder that still carries BFCO files does nothing until they are removed. Most folders are
  MCO-only — that is the proof MCO naming is live.
- **A stance only gets a posture of its own if its attack folder carries an idle.** Frameworks that
  change posture per stance ship hundreds of idle/movement submods; when swapping a moveset in, carry the
  pack's idle across too or the stance swings differently but stands identically.
- **Animation length is readable without tools:** hkanno `.txt` sidecars carry `# duration:`; without a
  sidecar, scan the `.hkx` for `int32 type (0–5), float32 duration, int32 transformTracks, int32
  floatTracks` and take the first plausible hit (validated exactly against sidecars). Place movesets by
  measured pace, not reputation.
- **A follower reading as the wrong gender in idles is often No Opposite Gender Animations NG.** Vanilla
  flags Lydia "opposite gender anims"; NOGA NG (DLL, no config, no exclusions) strips the flag from
  everyone, so she reads `animations\female\` and every IsFemale OAR mod hits her. Fix (2026-10-12): OAR
  submods gated `IsActorBase Skyrim.esm A2C8E` that put the male files on her female path, plus copies of
  the male-only submods (Male Furniture Animation Pack chairs/throne) with the "not female" gate removed,
  including MFAP's OR group. Swap the actor base for Mjoll/Uthgerd/female orcs. Not covered: walk/run, talk
  gestures, table leaning, hand warming. Re-scan OAR before rebuilding: twin priorities depend on the
  current feminine mods (untested in game as of 2026-10-12).
- Pandora cache mods ("<mod> - Pandora Cache") are flat `animationsetdatasinglefile` txts; an archive
  whose author "forgot to upload the animation caches" is dormant until the cache is added AND Pandora
  is re-run with the patch ticked.

## Papyrus

- **When the SkyUI SDK sources are absent, byte-patch the `.pex`.** A float default living in a
  `load_defaults()` assignment is one big-endian float in the ASSIGN temp feeding the PROPSET. Verify by
  decompiling. Re-run the patch after any mod update. (The MCM slider's "default" button still shows
  the old number — cosmetic.)
- **A compile setup that works when the usual source tree is gone:** compiler, full vanilla source and
  `TESV_Papyrus_Flags.flg` all live in the Steam CK install. Import order matters —
  **SKSE64 Scripts\Source must precede vanilla or every SKSE member fails.** SkyUI ships no sources, so
  `SKI_QuestBase.psc` needs a compile-time stub.
- **`GetEquippedArmorInSlot` takes the RAW biped slot number 30–61, not a 0–31 index.** A guard reading
  "slot 31" is reading Hair.
- **SkyPatcher's biped-slot numbering is INDEX-based (`index = slot − 30`)** — so
  `bipedSlotsToRemove=1,11,13` removes slots 31/41/43. Two different conventions in the same debugging
  session is exactly how a hood loop stays unexplained for months.
- **Two mods shipping the same `Scripts\X.pex` name: the loose-file winner silently breaks the loser.**
  Walk With Me 0.2.5 ships `Wayfarer.pex` (native-only, bound by `Wayfarer.dll` by class name) and
  Additional Traits for Biggie Traits ships its own `Wayfarer.pex` (`extends activemagiceffect`); the
  higher mod won and the trait would have loaded the wrong class with only Papyrus log noise (2026-09-30).
  Scan every new mod's `Scripts\*.pex` names against all enabled mods on EVERY install (213 paths vs 4,032
  mods takes seconds). Fix: rename the plain Papyrus script, never the DLL-bound one, to an
  equal-length name (`WayfarBT`): byte-patch the VMAD wstring (`\x08\x00Wayfarer`, same length so no record
  size edits) and replace both `Wayfarer` strings in the pex (class + source name), then verify by
  re-parsing the pex string table (big-endian u16 lengths, magic FA57C0DE). Ship it as an override mod
  directly above the loser; check no other plugin has the trait esp as a master.
- **A mod that changes game state (the date) without telling its consumer.** Select Your Season sets
  GameMonth/GameDay on MCM close and never calls Holidays; Holidays runs `CheckDate()` at game start, on
  its daily `RegisterForSingleUpdateGameTime(25 - hour)` and on its own MCM close, so a new game showed no
  decorations (2026-10-13). In-game: open and close the Holidays MCM. Permanent fix: a rebuilt
  `selectyourseasonskyuiconfig.pex` whose ApplySettings ends with
  `GetFormFromFile(0xF059, "Holidays.esp") as _HolidayQuestScript` -> `CheckDate()`. SkyUI ships no .psc, so
  compile against stand-in `SKI_QuestBase.psc` + `SKI_ConfigBase.psc` (SDK 5.x signatures); rebuilding the
  untouched source first matched the shipped pex (122 strings, same code size). The other "no decorations"
  trap: Holidays disables ALL of them while CWObj stage 1 is done and 255 is not (a Civil War side joined).
  Not yet seen in game.
- **To neutralise a runtime script without touching the plugin, ship a no-op `.pex` override.** The SAO
  quiver-capacity limit and its 1000-arrow drop flood were removed by overriding `SAO_QuiverManager.pex`
  with every function empty and no `OnItemAdded/Removed` (2026-10-24, source in the mod's `Source\Scripts`).
- **A playable-keyword item gets stripped by someone else's script.** Horse Whistle Key makes the 3 vanilla
  saddles PLAYABLE; its `CheckSaddle()` (outfit not naked AND exactly one part AND part has
  `ArmorHorseSaddle`) then swaps the outfit to naked and re-adds the saddle, so horses with equipped
  saddle outfits went bare. NonPlayable keyword-less clones in the outfit fail the keyword test and are
  left alone; the durable fix was a gate on the mod's `Saddles` toggle.
- **Engine-condition gating is not race gating.** Horses Are Your Friends gates on
  `GetPlayersLastRiddenHorse` / `IsPlayersLastRiddenMount` + `PlayerHorseFaction`, and a script adds that
  faction on cell-attach, so Witcher horses (all vanilla HorseRace) needed no eligibility patch. Read the
  condition functions before building a compatibility patch.
- A script property that a record's VMAD does NOT declare keeps the `.pex` default, and nothing in a
  plugin can turn it off. Adding the missing property to the VMAD is the clean kill-switch.
- A framework script that re-arms itself on a timer (`OnUpdate` → work → re-arm) makes two unrelated
  symptoms one bug. Disabling the earlier branch in the same function kills both.
- **Decompiles lose parameter defaults.** A `.pex` carries none; a function declared
  `actor TenderActor = None` decompiles without the default and a caller in the same script then fails to
  recompile with "argument X is not specified and has no default value". Restore the default ON THE
  DECLARATION (the compiler bakes it at every call site, so the bytecode is identical); never pad the
  callers. Compile import order: the patch's own `Source\Scripts` first, then the decompiled folder, then
  SKSE `Scripts\Source`, then PapyrusExtender sources — so the patched copy wins over its untouched
  decompile. A round-trip decompile then differs only in declaration order, comments and the baked
  default.
- **Generate edited sources with a Python script (string replacements with count asserts on the
  decompile)** — a Bash heredoc of Papyrus text failed on quoting, and heredocs corrupt backslashes.
- A `Debug.Trace` at the top of every decision is what settled three rounds of "it's unchanged" on an
  overlay script; a driver quest with a 6-second alias poll beat a magic-effect script whose event never
  fired.

## SKSE plugins: reading and rebuilding

- **Static analysis recovers behaviour without source.** Address-Library ID immediates identify the
  hooked functions; spdlog level arguments (`mov r8d, 2`) tell you what a missing log line proves; a
  shipped PDB makes the whole thing tractable. **Ship a PDB with anything you build** — it is the only
  reason one lost-source DLL was diagnosable at all.
- **A missing log line is evidence.** If a tail log line is compiled at the same level as lines that
  DID print, its absence is hard proof the function never reached its tail.
- **Do not trust a DLL's own ini comments.** One documented `logLevel` as `0=critical … 5=trace` while
  the DLL embedded spdlog's real table (`trace, debug, info, warning, error, critical`). Inverted.
- **A mod page's "requires framework vN+" is testable offline.** Parse the framework DLL's PE export
  directory and scan the consumer DLL for those names. Animated Bound Weapons 1.3.1 (192288) says SKSE Menu
  Framework 3.17+; it references 32 exports (`AddSectionItem` + 31 `ig*` ImGui functions) and all exist in
  the installed 3.8 (2026-09-24). A version gate is often the author's build environment, and 19 plugins
  hang off that framework (3.15+ pulls a new ImGui Icons dependency). Update only if a name is genuinely
  missing; the check proves loadability, not behaviour (untested at launch as of 2026-09-24).
- **Do not trust a version resource.** One mod's DLL reports FileVersion 2.0.0 in every release, so a
  successful update reads as "it didn't apply". Verify by hashing installed files against the archive;
  keep `meta.ini` as the version record. Smooth Terrain's DLL says 0.1.0 at 0.6.0 and DynamicSnow's lies
  the same way; Outfit Wheeler's became truthful only at 3.0.
- **Check the shipped archive before declaring a DLL's source lost.** Padborn's `Source\` folder ships
  inside its own zip (the FOMOD just does not install it) — recovered 2026-09-08 after the code drive had
  been wiped a second time. Zip entry names using backslashes are missed by `unzip` patterns; use Python
  `zipfile` and normalise `\` to `/`.
- **A DLL can own the swapchain Present hook and be closed source** (DynamicShader "Core", repo 404).
  Next to a frame-generation proxy that is unauditable — see the DynamicSnow entry in
  [SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md).
- **Binary-patching a third-party DLL is a legitimate fix when the author's bug has no switch**, provided
  the patch script pins the original hash, refuses anything else, and offers `--check` / `--revert`. Five
  live examples (Outfit Wheeler ×3, MFO, AltTabFix, DynamicSnow) — every one silently reverts on update.
- **Build recipe that works here** (CommonLibVR branch `ng`, vcpkg side by side):
  `-DVCPKG_TARGET_TRIPLET=x64-windows-static-md` and **`-DCOMMONLIB_ENABLE_IPO=OFF` is mandatory** — it
  defaults ON, which turns on MSVC LTCG (`/GL`), and `cl.exe` then CRASHES during "Generating Code"
  (three times, two different exception codes, serially as well as in parallel). With IPO off the build
  completes clean.
- **Padborn.dll rebuild facts (2026-09-08 to 2026-09-13).** Source is at `_tools\padborn\Source` (recovered
  from the shipped zip, see above). Toolchain lives in `D:\Mods\Code`, which has been WIPED three times
  (third: 2026-09-13, `padborn-build`, CommonLibVR and vcpkg all gone, the `extern\CommonLibSSE-NG`
  junction dangling); git, CMake, VS 2022 BuildTools and the vcpkg binary cache survive. Re-clone
  CommonLibVR branch `ng` (HEAD was 8.0.0; 7.4.0 before; Padborn built against 8.0.0 with no source
  changes) and vcpkg (baseline `ee12231b…`); **run `bootstrap-vcpkg.bat` from PowerShell** (`cmd //c` from
  Bash fails). Write long patch scripts with the Write tool, not a heredoc with apostrophes.
  - Design reason for the first-person block: 81 loose `.pex` call `Game.ForceFirstPerson()` (Immersive
    Interactions, EAS, Campfire, OStim, Alternate Perspective, FPI...), so per-script patching is hopeless.
    The block is engine-level in four layers: Detours no-op on `PlayerCamera::ForceFirstPerson`, a
    `TESCamera::SetState` redirect, a swallow of `TogglePOVHandler::ProcessButton` (VTABLE idx 4), and a
    per-frame watchdog in `PlayerCamera::Update` (idx 2). `allowManualToggle` only covers the Toggle POV
    handler.
  - Side effect found 2026-09-13: layer 1 also caught scroll-wheel zoom-in (`Padborn.log` showed 20
    "ForceFirstPerson blocked"). Fix (Padborn.dll 2.2.0 / package 3.2.0): a `BSTEventSink<InputEvent*>`
    at `kInputLoaded` stamps wheel-up (idCode 8) or the Zoom In event, layers 1-2 let first person
    through within 750 ms, and a flag keeps the watchdog off until the camera leaves first person
    (`camera.allowZoomIn`, default true). In-game log markers to read: "zoom-in watcher registered" and
    "zoom-in to first person allowed" (test pending as of 2026-09-13).
- The compiler exists on this machine even when it looks like it doesn't — see
  [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md) and the `cpp-toolchain` memory:
  MSVC Build Tools 2022 lives under **`Program Files (x86)`**, and vcpkg's binary cache survives at
  `%LOCALAPPDATA%\vcpkg` even when the vcpkg root is gone.

## Reading a Flash UI (AS2) when the DLL fights it

Decompiling `racesex_menu.swf` settled a bug that binary analysis could not. The race list is **two
arrays, and mixing them up is a silent no-op**:

- `<panel>._raceList` is the **DATA** array: `_raceList[raceID] = { editorId, formId, ... }`.
- `<panel>.itemList.entryList` is the **DISPLAY** array: each entry `= { raceID, filterFlag, ... }`.

Visibility is decided by `filterFlag` on the **display entry**. RaceMenu's own filter is
`entry != null && (entry.filterFlag == null || (entry.filterFlag & this._itemFilter) != 0) && …`.
So **`filterFlag = 0` hides an entry, and an entry with NO filterFlag is always visible.** `_itemFilter`
is a bitmask, so un-hiding must restore the entry's ORIGINAL flag — writing a hardcoded 1 is wrong.
`itemList` is SHARED across categories, so a pass must skip entries with no `raceID` or it will maul the
slider lists.

Design lessons carried into the rebuild: **never latch permanently without re-validation** (one
premature pass permanently suppressed retries), and **log every abort path at trace/debug** so it can
never die silently again.

**SkyUI widget facts (from an Everdamned blood-bar hunt):** a mod's "own" meter can be SkyUI's stock 2013
`meter.swf` byte for byte — any SkyUI-meter reskin from any mod drops in over it (a Frostfall chargemeter
did). Widget coordinates are a virtual **1280×720** canvas anchored bottom-left (a clean 1:3 map at 4K);
a widget's dominant colour may be hardcoded in Papyrus (`SetColors(11141120, …)`) while the "colour"
globals only tint a gradient stop; aspect ratio can be locked by a script deriving both dimensions from
one Scale global on every load; SkyUI caps at **128 widgets** (separate from the MCM cap); a TrueHUD
special-bar reroute needs a DLL to claim it, and a mod without the string cannot be rerouted.

### Other UI-layer rules

- **Meridian-hosted UI pages (Lifecast, Tailor, Romantasy, Horde...) must be edited inside the OWNING mod's
  folder.** A patched `racesex.js` shipped as a separate higher-priority mod made the whole panel lose its
  Race list AND Sex buttons (2026-10-18): `MeridianUI.log` `ModSchemeHandler: 404 for "mod://lifecast/racesex.js"`.
  Meridian canonicalises the mod root and refuses any file outside it, and under MO2/usvfs a file from
  another mod folder resolves outside. Back up the original, edit in place, and grep `MeridianUI.log` for
  404 before telling the user it works.
- **Lineage of a reskinned Flash menu: decode the swf's `getVersion()` and diff the shipped psc against the
  upstream tags.** QuickLoot Redesigned (192433) is a QuickLoot IE 4.x reskin (swf menu version 6, MCM
  script 1896/2042 lines identical to the 4.1.3 tag); the controller profiles run the 3.4.1 "Downgrade
  (For Controller)" build (swf version 4). Mixed, it would leave 15 dead MCM rows, store modifier keys as
  scancodes where 3.4.1 expects an enum, and the 3.4.1 sanity check only warns for OLDER swfs, so nothing
  would say so. Enable it only in profiles on the 4.x DLL. Method: decompress the CWS swf, read the AS2
  constant, confirm the pex calls only natives both DLLs register.
- **A restyled ring/meter swf must keep shape ids.** Wheel of Stamina's `StaminaRing.swf` is 12 sprites (3
  rings x bk/gr/or/r layers) of 100 pre-drawn arc shapes each; the DLL does `gotoAndStop` on layers and
  `Color.setRGB` on `gr` from `RingColor` / `ExhaustedColor`, so anything inside `gr` is tinted too. The
  override mod redraws all 1,200 shapes with the same ids and radii (12-30, 32.5-38, 40.5-46 px) and must
  be re-run if the author updates the swf (2026-10-18, in-game look unchecked).
- **Blur with no menu contents can be the graphics layer, not the menu.** A barter menu showed only
  background blur (stall counters; ordinary inventory blank in the same session). Dialogue-first and a
  rename of the vendor ('&' theory) were both DISPROVEN in game. A Papyrus probe logging the Flash state
  (ConfigManager `_loadPhase`, `Menu_mc` visible/alpha/`bFadedIn`, `inventoryLists` state/frame,
  category/item counts) at 0.5/2/5/10 s after `ShowBarterMenu` showed the menu fully built and shown inside
  Flash, so the fault was drawing to screen. Cause: PureDark upscaler "HUD Fix" method 0
  (`mEnableHUDFix=true`, UI to a separate texture) not drawing item menus; `mEnableHUDFix=false` fixed it
  (2026-10-29, user confirmed). SkyUI shows the item panel only after `onConfigLoad` (ConfigManager loads
  `skyui/config.txt`, 3 s timeout, `showPanel`), which is the gate to suspect for blur-with-data.
  See [SKYRIM_CRASHES_INPUT_AND_UPSCALING.md](SKYRIM_CRASHES_INPUT_AND_UPSCALING.md).

## Engine ini levers that behave unexpectedly

- **`bDisableAutoVanityMode=1` works only on a NEW game; `fAutoVanityModeDelay` is read live.** The AFK
  camera orbit is the engine's auto-vanity camera. `PlayerCamera` carries a runtime `allowAutoVanityMode`
  flag that the ini only seeds on a new game (the flag did nothing on the existing save on 2026-10-14).
  Under `[Camera]` set `fAutoVanityModeDelay=9999999` (the "Disable Auto Vanity Mode" mod, 61539, ships
  3600 for this reason). Do NOT install No Idle Vanity Camera SKSE (166614) or set the disable flag on a
  list with Show Player In Inventory (178689) or Character Menu SE (173074): they drive the engine's own
  auto-vanity state and would be blanked (the SKSE plugin refuses every `kAutoVanity` `SetState`).
- Profile `Skyrim.ini` is CRLF; `cat -A` in this Git Bash does not show `^M`, so count CRs with
  `tr -cd '\r' | wc -c` before and after a write.
- Windows-side spin: check `ScreenSaveActive` and the power plan's display-off timers before blaming the
  game (PC-wide change).

## Frostfall keywords and warmth gear

(Carried from the earlier Skyrim playthrough instance, May-June 2026; the keyword IDs are Update.esm forms.)

- **Frostfall, not CC Survival Mode, is the warmth authority when Frostfall is on the list.** Its keywords
  are in `Update.esm` (the AE-integrated CC Survival keyword block that Frostfall.esp uses). Using plain
  `0C27BD:Skyrim.esm` (Survival_ArmorWarm) was wrong and the user corrected it.
- Map (`CCxxxx:Update.esm`): warmth tiers on body armour `CC0E0F` Poor, `CC0E11` Fair, `CC0E12` Good,
  `CC0E13` Excellent, `CC0E14` Max; coverage tiers `CC0E15` Poor, `CC0E17` Fair, `CC0E18` Good, `CC0E19`
  Excellent, `CC0E1A` Max; **scarves/mufflers/neck accessories over armour = `CC0E20` FrostfallIsWarmAccessory
  + `CC0E28` FrostfallEnableKeywordProtection, with NO tier** (FurSet's Muffler records use exactly that
  pair); cloaks `CC0E1B` cloth, `CC0E1D` leather, `CC0E1E` fur (+ `CC0E25/26/27` Extra cloak cloth/leather/
  fur); head extras `CC0E21` cloth, `CC0E23` weatherproof, `CC0E24` warm; `CC0E1F` IsWeatherproofAccessory,
  `CC0E0E` FrostfallIgnore, `CC0E08` WarmFoodDrinkKeyword.
- Rule: chest armour = Warmth + Coverage tier pair; scarf/neck accessory = the accessory pair; cloak =
  IsCloakX. A patch needs only `Update.esm` as master; Frostfall.esp must be active to read them. Verify
  against an already-Frostfall-aware mod's records.
- **"Wet and Cold - Gear" (Nexus 54876) is STANDALONE** and does not need isoku's base Wet and Cold
  (27563), despite shipping `WetandCold.esp` and `_wet*` script names. It is an SPID-driven NPC gear
  distribution (`WetAndCold_Gear_DISTR.ini`); its Season Patch (112651) and "More Gear" FLM addon (175528)
  extend the Gear mod. Its real dependencies are SPID and FLM. Shared plugin names are not a dependency.

## Two audio facts worth not re-deriving

- **The main menu song is an exe-hardcoded path**: `\Data\Music\Special\MUS_MainTheme.xwm`, `.xwm`
  only. No MUSC/MUST record is involved, so nothing can re-route it, and **a `.wav` at that path is
  completely inert**. Grep the exe for the string rather than trusting mod-page folklore.
- **Main Menu Video (po3) suppresses the menu music whenever the video has an audio track**
  (`if (Manager::GetSingleton()->IsPlayingVideoAudio()) return true;`). `bPlayAudio = false` is NOT a
  dependable off switch — the fix is a video with **no audio stream at all** (`ffmpeg -an -c:v copy`),
  same filename at higher priority.
- A BSA can hold the file you are hunting and lose only because BSAs lose to loose files. Parsing the
  name tables of every BSA surfaces what a plain file search never touches.
- **Confirm the actual track before installing a music swap** — decode the archive's audio and have the
  user listen. Trusting a mod title cost three test cycles on the wrong song.
- **"Windy banner noise" is ONE looping sound descriptor** (`AMBBannerRockCairnLP`) on 50 banner MSTTs,
  played from a sound overhaul's loose `amb_bannerrockcairn_lp.wav` pair, made loud by an animation mod's
  stray descriptor override (vanilla attenuation, bogus AlternateSoundFor link). SkyPatcher has no MSTT
  or SNDR support and the LOD output wins most of the MSTTs, so the plugin-free fix is a mod with two
  SILENT wavs at those paths placed one modlist line above the sound overhaul.
