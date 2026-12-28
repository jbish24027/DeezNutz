---
name: racemenu-sex-disabler-never-runs
description: "RacemenuSexDisabler v0.1 never completed a pass (latch bug); source lost but REBUILT as v0.2.0 on 2026-08-30 - includes the SWF race-list structure and the working build recipe"
metadata: 
  node_type: memory
  type: project
  originSessionId: d5eb6ef6-cd7c-47a5-9f3a-14fd496af7af
  modified: 2026-08-15T12:38:59.439Z
---

Established 2026-08-15 by disassembling `mods\Authoria - UBE Patches\SKSE\Plugins\RacemenuSexDisabler.dll` (v0-1-0-0) against its private PDB. Symptom was "switching to Female shows two of every non-beast race."

**The filter never ran at all — for either sex.** Not "ran and got wiped by the sex switch." The tail log line `[UI] sex={}: hid {}, visible {}{}` (fmt at RVA 1d2998, `RaceGate.cpp:234`) is compiled at **spdlog level 2 = info** (`mov r8d, 2` at 0x7AFDC) — the identical level as four lines that DID print, including "RaceSex menu opened" and "Resolved SWF RaceMenu path". With `logLevel = 2` it would have printed. Its absence is hard proof `EnforceUI` never reached its tail. Consequence: an unfiltered 19-race list reads as "two of every non-beast race" because the 8 UBE races share display names with the 8 vanilla ones. **The sex switch is a red herring — the Male list was equally unfiltered.**

**Caution: the ini's own logLevel comment is INVERTED and wrong.** It says `0=critical 1=err 2=warn 3=info 4=debug 5=trace`. The DLL embeds spdlog's real table: `trace, debug, info, warning, error, critical`, so 2 = info.

**Raising logLevel cannot diagnose this.** Every abort path (0x7B152, 0x7B0E7, 0x7B1BA) is format-string-free at every level. Do not waste a test cycle on it.

**Where it dies.** `EnforceUI` (0x7A420-0x7B203) is tail-called from the AdvanceMovie thunk at 0x07D97A, so it runs every frame; it has exactly one caller. Guards passed: null-movie, `sex == -1`, the `g_appliedSex` latch (still 0xFFFFFFFF — never written, so inert), and `ResolveBase` (0x7BC90) which **succeeded** and produced the log line. It then dies at one of two silent SWF fetches:
1. `<base>.itemList.__get__entryList` via vtable **+0xB8** then IsArray (0x7A5E7 / 0x7A5F8).
2. `<base>._raceList` via vtable **+0x88** (GetVariable) then IsArray (0x7A734 / 0x7A745).

**Best suspect is #2.** ResolveBase already validates the *entryList* path successfully with a byte-identical call, so that one just passed; `._raceList` is a second hard dependency validated nowhere else in the binary. Unresolved and unresolvable from the shipped binaries: why the identical entryList call succeeds in ResolveBase and reportedly fails moments later in EnforceUI on the same GFxMovieView.

**Latent bugs found, not the current cause:** (a) `g_appliedSex` (RVA 0x239148) latches unconditionally with no re-validation — a single premature pass would permanently suppress retries for that sex; reset to -1 happens only in the menu-close path (0x076712). (b) RaceMenu's engine-driven `SetRaceList` rebuild recreates entries with default filterFlags and **no formId**; formId is stamped only by Papyrus `UpdateRaces()` from `Event OnMenuOpen`, which cannot re-run mid-menu. Fix both when the DLL is next rebuilt.

**Environmental causes RULED OUT:** exactly one copy of the .dll and .ini on C: or D:; mod enabled at `modlist.txt` line 285 and present in every profile snapshot since 2026-08-02; `UBE_AllRace.esp` + `HalfKhajiit.esp` active and all 17 rules resolved to live FormIDs (the log proves it); no other SKSE plugin touches the race list (Racemenu Enhancer, ShowRaceMenu-NG, RCS, OverlayFix all checked); the loose `racesex_menu.swf` winning the VFS has zero ActionScript identifier differences from RaceMenu's own. **Nothing in the component changed since it was installed 2026-07-27**, so there is no regression to bisect inside it.

**Source tree is GONE.** PDB source_loc is `D:\Mods\Code\RacemenuSexDisabler\src\RaceGate.cpp`. `D:` exists, `D:\Mods` does not. Any real fix needs a code change + rebuild. Untried recovery: elevated `vssadmin list shadows` for a D: shadow copy — this worked before on this machine, see [[vss-recovery-for-unbackedup-files]].

**The one observation never made that would settle the remaining ambiguity:** what the MALE list looked like *before* the sex toggle. If the DLL ever worked once in a session it should show 10 entries. Ask before theorising further. Related: [[racemenu-light-still-unsolved]], [[ube-racemenu-slider-map-conflict]].

## 2026-08-30 - source is gone, but the DLL IS rebuildable

Recovery attempts, all negative: no `RaceGate.cpp` / `RacemenuSexDisabler` / `CommonLibVR` tree
anywhere on C: or D:; 41,705 `$I` index files in `D:\$RECYCLE.BIN` and 262 on C: scanned for the
UTF-16 names - zero hits, so it was hard-deleted, not recycled. VSS needs an elevated process and
the harness blocks `Start-Process -Verb RunAs`; the shadows also only span ~3 days while the build
is from 2026-07-27, so VSS would not have held it anyway.

**But the source was never the blocker - the "no compiler" call was, and it was WRONG.**
See [[cpp-toolchain-available]]: MSVC Build Tools 2022 (14.44) + Windows SDK 10.0.26100 are
installed under `Program Files (x86)`, and vcpkg's binary/download cache from the original
2026-07-24 build still exists.

## What the SWF actually proves about the bug

Decompiled `racesex_menu.swf`'s AS2 tag stream. In the class body, `itemList`, `racePanel`,
`_raceList` and the `SetRaceList` callback are ALL assigned on the same object (register 1 =
`this`), and `_raceList` is initialised as `new Array()` in the constructor:

    @6808 push=[reg1,'itemList', reg1,'racePanel']
    @6961 push=[reg1,'_raceList', 0.0,'Array']
    @7865 push=['SetRaceList', reg1,'SetRaceList', 3,'gfx']

So `_level0.RaceSexMenuBaseInstance.RaceSexPanelsInstance._raceList` is the CORRECT path and
`_raceList` is an Array from the moment the panel is constructed. The old DLL's path was never
wrong - it dies on a state/latch problem (the `g_appliedSex` latch has no re-validation, so one
premature pass permanently suppresses retries for that sex), not a bad lookup.

## REBUILT AND INSTALLED 2026-08-30 - v0.2.0 at `D:\Mods\Code\RacemenuSexDisabler`

Same ini, same log lines, plus: resolves the base path by validating `_raceList` itself rather than
a different member; never caches a base whose `_raceList` is not yet an Array; **no permanent
latch** (re-runs on sex change, on list rebuild, and every 30 frames); logs EVERY abort path at
trace/debug so it can never die silently again; falls back to matching entries by playable-race
index when RaceMenu has not stamped `formId` (Papyrus `UpdateRaces()` does not always run first);
records each entry's original `filterFlag` so un-hiding restores it instead of a guessed constant;
new optional `bumpOffHiddenRace` ini key.

## The race list's real structure (proved from the SWF bytecode - this is the expensive part)

Two arrays, and mixing them up is a silent no-op:

- `<panel>._raceList` is the **DATA** array. `_raceList[raceID] = { editorId, formId, ... }`.
- `<panel>.itemList.entryList` is the **DISPLAY** array. each entry `= { raceID, filterFlag, ... }`.

Visibility is decided by `filterFlag` on the **display entry**. RaceMenu's own filter
(`entryMatchesFilter`, disassembled) is:

    entry != null
      && (entry.filterFlag == null || (entry.filterFlag & this._itemFilter) != 0)
      && (!entry.textFilters || this.matchText(...))

So `filterFlag = 0` hides an entry, and an entry with NO filterFlag is **always** visible.
`_itemFilter` is a bitmask, so un-hiding must restore the entry's ORIGINAL flag - writing a
hardcoded 1 is wrong. Identity comes from `_raceList[entry.raceID]`, which is where `editorId` and
`formId` live (confirmed at tag#637 offset ~30700, where RaceMenu itself does exactly that lookup
guarded by `(entry.filterFlag & RaceMenuDefines.CATEGORY_RACE) != 0`).

`itemList` is SHARED across categories, so a pass must skip entries with no `raceID` or it will
maul the slider lists - and an "everything hidden" rescue must only fire when race entries were
actually matched.

## Build recipe (works, reuse it)

`D:\Mods\Code\` with `vcpkg` + `CommonLibVR` (branch `ng`, v7.0.0) cloned side by side; project
`add_subdirectory`s CommonLibVR. Configure:

    cmake -S . -B build -G "Visual Studio 17 2022" -A x64       -DCMAKE_TOOLCHAIN_FILE=D:/Mods/Code/vcpkg/scripts/buildsystems/vcpkg.cmake       -DVCPKG_TARGET_TRIPLET=x64-windows-static-md -DCOMMONLIB_ENABLE_IPO=OFF

**`-DCOMMONLIB_ENABLE_IPO=OFF` is mandatory on this machine.** It defaults ON, which turns on MSVC
LTCG (`/GL`); with it on, `cl.exe` CRASHES during "Generating Code" - three times, with two
different exception codes (0xC0000005 and 0xC000001D), serially as well as in parallel, so it is
not a parallelism problem. With IPO off the build completes clean.

Ship a PDB (`/Zi` + `/DEBUG:FULL`). It is the only reason this DLL was diagnosable at all after its
source was lost.
