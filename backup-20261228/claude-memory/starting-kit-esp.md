---
name: starting-kit-esp
description: "Authoria - Starting Kit.esp (ESL, 2026-08-27) + Starting Kit 2.esp (ESL, 2026-10-23, +1888 entries from 77 armour plugins the Aug scope missed): 1434 free Starting Choices entries (NO conditions - the GetItemCount>0 gate made everything vanish at 0 tokens, PROVEN user-visible bug, fixed) + 'Closet Kit' one-click bundle of the 42 outfit pieces (Sparkle-kit pattern); ledger in the mod folder"
metadata: 
  node_type: memory
  type: project
  originSessionId: edbe783d-8cbd-4186-bb54-93606de65333
  modified: 2026-08-27T15:10:19.991Z
---

`Authoria - Starting Kit.esp` (mod folder `houseCARL - Authoria - Starting Kit`, full roster + fix
history in its KIT-LEDGER.md) — ESL, 1434 COBJ + 1 LVLI + 1 MISC, 47 masters, enabled in DEEZ CS
NUTZ only, directly above RFTI, group "Authoria - Late Custom Patches". Every entry = 0-token,
0-condition exchange-station offer. The 6 free weapon entries stay in
`Authoria - Patch - New Weapons - Requiem.esp` (also condition-stripped) — never duplicate them.

- **HARD-WON: free Starting Choices entries must have NO conditions.** The original
  `GetItemCount(SC_Token) > 0` gate (recorded in [[weapons-batch-20260827]], now corrected) hides
  every free entry the moment the player spends their last token — the user bought something, tokens
  hit 0, and ALL our entries vanished while the mod's own cost-gated catalog stayed ("i didn't see
  the kit of my outfits... or the witcher swords"). The station only exists during the start
  sequence (SC_MainSCRIPT places and deletes it), so no visibility gate is needed at all.
- **"Closet Kit"** = one STARTER KITS-tab entry that grants all 42 previous-Wheeler outfit pieces in
  one craft: MISC "Closet Kit" (StarterKitKeyword + StarterKitPhysical, sack model) + UseAll LVLI +
  the Starter Kits addon's own compiled StarterKitEquipScript reused via VMAD (Kit→self,
  StarterKitItems→LVLI). Pattern cloned from the user's Sparkle kits in
  `Authoria - Initialization - Starting Choices Tweaks.esp`. Description via
  Description Framework `_DESC.ini` in the mod folder.
- The user's start is CUSTOMIZED: Authoria Initialization Sequence overrides SC_MainSCRIPT —
  it strips all inventory (with a FormList exclusion list), grants SC_TokenAmount tokens, and
  deletes leftover tokens at the end. Station menu sections come from CraftingCategories configs
  (Authoria + Starter Kits jsons); kit items need StarterKitKeyword to land in the kits tab.
- Scope lesson (earlier correction): "custom armors we added" = EVERY wave ever added — find via
  enabled-state modlist diff vs Main Profile PLUS masters of the `Authoria - Reqtificated - *`
  patches (early waves are enabled in BOTH profiles and invisible to the diff alone).
- Excluded by user rule: Ninirim/NINI/Cute Adventurer/Caenarvon Cosplay/Sonders-cosplay CATALOGS
  (outfit-config pieces still in). Flagged judgment calls: wig packs, Skyrim Arrow Overhaul ammo,
  NPC-replacer outfits, Lucien clones = out.
- EditorID scheme: `A_SCK_<TAG>_<6-hex localID>` — suffix equals the item's local FormID (audit =
  one scripted invariant check, came back CLEAN).
- COBJ-only + kit trio: no Reqtificator rerun needed; it IS an ESL — toggling shifts light indexes
  -> [[wheeler-rawids-die-on-esl-change]]; disabling any source mod = missing master.

**Why:** fresh starts re-acquire the whole personal wardrobe + weapons at the station; the wheel
outfits rebuild from the Closet Kit contents.
**How to apply:** to extend, bulk_create into="Authoria - Starting Kit.esp" cloning record 000800's
shape (NO conditions). Related: [[update-sweep-20260827]], [[authoria-hotfix-delta-backup]],
[[helper-scripts-are-mine-to-run]].

**2026-10-23 - KIT 2.** User: "any armors that are not in my starter kit need to be added". The Aug scope (profile diff +
Reqtificated masters) had missed 77 armour plugins enabled in BOTH profiles (Velothi, Twilight Princess, Magecore, Moon Monk,
Obi's, Pelt Cloaks, Sons of Skyrim, Northern Folk...). `Authoria - Starting Kit 2.esp` (ESL, mod `houseCARL - Authoria -
Starting Kit 2`, 1888 COBJ, EditorID `A_SCK2_<TAG>_<hex>`) sits right after Kit 1 in PICTA + HPH. Ledger section in Kit 1's
KIT-LEDGER.md. **Scope rule now: the kit = every plugin in the load order that DEFINES playable named ARMO, minus the
exclusion classes (cosplay catalogs, hair/wigs, ammo, NPC-replacer outfits, follower/quest gear, child clothes, my own
distribution clones).** To refresh: housecarl ARMO aggregate by defined_in, subtract both kits' masters, build COBJ JSON,
housecarl_create into="Authoria - Starting Kit 2.esp" (~160 slots left there; a Kit 3 is fine, ~100 light slots free).
