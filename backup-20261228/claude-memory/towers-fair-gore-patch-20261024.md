---
name: towers-fair-gore-patch-20261024
description: "2026-10-24: Dark Watchtowers site at the Wanderer's Fair (west of Whiterun) switched off + all 138 gore pieces across its 13 sites, via ESL patch 'Authoria - Patch - Dark Watchtowers - No Gore No Fair'; 17 other tower sites checked against every placed object - 4 need an in-game look"
metadata:
  node_type: memory
  type: project
  originSessionId: 44029392-f6af-4a94-996b-9a0af325bae1
  modified: 2026-10-24T15:46:52.451Z
---

User 10-24: "dark tower blocking wanderers fair - lets check that our new towers dont intersect anything else" then "i dont like the
skeletons on the towers". Method: REFRs of DarkWatchtowersSE.esp / Mage Towers of Skyrim.esp grouped into sites by cell (13 + 6),
then every winning REFR in those cells (housecarl where `*parent.Grid.Point.X in [...]`, `*parent.*parent.EditorID = Tamriel`; ~1.2 s
each, persistent refs not covered) and nearest distances. Fair site: 77 of 219 tower refs within 512u of SkyrimFair.esp objects.
Patch = 334 PlacedObject overrides with MajorRecordFlagsRaw |= 0x800 (InitiallyDisabled; Mutagen has no MajorFlags on PlacedObject):
the whole Fair site + bases zzBleak13g-20g (BodiesPile, ButcheredPig, HangingSkeleton, SkeletonCrucified, SkullHat/Helms),
LoadscreenSkeleton, LoadScreenMetalCage, LoadScreenWar01, Bone*Skull, TreasBurntCorpse*, TreasDraugrAmbushCorpse*. Kept: cages,
chains, coffins, gravestones, banners, pikes. Dark Watchtowers has no LAND/NAVM. Mage tower by the Cause camp = by design
(its own Cause patch moves the camp into the ruin). Flagged for eyes: Rorikstead dark tower vs Northern Roads stockade (43u),
Reach-road dark tower vs Lux Via lantern (32u), Eastmarch-road tower vs Lux Via lanterns (60u), far-west mage tower vs
Unmarked Locations camp (49u). Scratch data: scratchpad dark_refr/mage_refr/fair_refr/site_*.jsonl (this session).
Placement: late Authoria patch block after Authoria - Starting Kit 2.esp, PICTA + HPH. Related: [[batch-install-20261023-tomato-wct-skytimber-towers]]
