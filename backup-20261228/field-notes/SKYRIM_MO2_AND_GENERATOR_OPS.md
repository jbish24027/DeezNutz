# Skyrim SE — MO2 Profile and Generator Operations

**Class:** REFERENCE field note. Hard-won mechanics for editing an MO2 instance and living with
generated output. Everything here was verified against the live Authoria instance
(`C:\1. AUTHORIA`, portable MO2 2.5.2, ~3,900 mods, 6 profiles, later 9) between 2026-07-23 and 2026-11-07 (coverage date 2026-11-07),
but almost all of it transfers to any MO2 modlist.

Rules about *who* runs these tools: [AUTHORIA_WORKING_AGREEMENTS.md](AUTHORIA_WORKING_AGREEMENTS.md).

## Profile file semantics

- `modlist.txt` — DESCENDING priority. Line 1 = highest priority = wins file conflicts = BOTTOM of
  the MO2 left pane. A separator line comes AFTER its members in the file.
- `plugins.txt` / `loadorder.txt` — ascending. Later line = loads later = wins record conflicts.
  Both must contain each plugin exactly once, in the same relative order.
- `plugingroups.txt` — **the fourth file, and the one people forget.** ~3.8k lines of
  `PluginName.esp|Group Name`, sorted alphabetically, with the standard MO2 generated-file header.
  A plugin with no entry renders as ungrouped, which **splits the surrounding group header in two**
  in MO2's plugin pane. Inserting 96 plugins without touching it (2026-07-27) made five group headers
  each appear 2–3 times. **Inserting a plugin means editing all FOUR files.**
  - Assign the group by walking `loadorder.txt` and giving each new plugin the group of the nearest
    PRECEDING plugin that already has one — correct because each new plugin was deliberately placed
    next to a thematically matching anchor.
  - Do NOT blind-inherit: ~13 plugins shipped ungrouped from the list itself. Diff `loadorder.txt`
    against a pre-session backup to tell your inserts from ones that were always there.
  - **MO2 enforces masters-first, and that creates wedges.** A non-master plugin anchored next to a
    master (`.esm` flag) is slid down to the head of the normal block on the next launch, keeps its
    group tag, and turns into a "Master Files" wedge inside "Essential - BugFixes" — splitting both
    headers. Pick a non-master anchor for a non-master plugin, always, and never anchor on a plugin that
    is itself wedged.
  - Header-split diagnosis that replicates MO2's pane exactly: walk `loadorder.txt` (ALL plugins,
    inactive ones too), map each to `plugingroups.txt`, count runs per group; more than one run = a
    duplicated header. The file sorts LINGUISTICALLY, not ordinally (`[Ashtoreth]` sorts under A).

## Check the selected profile before ANY profile write

Read `selected_profile` in `ModOrganizer.ini` before touching a file under `profiles\`; a project's
"active profile" doc line goes stale. On 2026-10-14 a vanity-camera setting was written to the profile an
AGENTS.md named, while MO2 actually ran another, and the fix "didn't work". Every profile with
`LocalSettings=true` has its own `Skyrim.ini` / `SkyrimPrefs.ini` / `skyrimcustom.ini`, so an edit in one
does nothing in another. For a user-facing game setting, apply it to every profile in one pass so a lane
switch does not undo it. (Also: `bDisableAutoVanityMode` only affects new games; the working dial was
`fAutoVanityModeDelay=9999999`.)

## Line endings, globs, and other silent file corruption

- **Every MO2-authored text file is CRLF**: `modlist.txt`, `loadorder.txt`, `plugingroups.txt`, every
  `meta.ini`. `sed -i` strips the CR from every line, so a one-line insert shows as a 4,197-line
  rewrite. MO2 still reads it (Qt accepts both), which is exactly why it slips past — but it destroys
  the ability to diff an edit against its backup.
- **EXCEPTION: `plugins.txt` is not always MO2's.** On a profile with local settings the GAME owns it
  and rewrites it in **LF**, with the header
  `# This file is used by Skyrim to keep track of your downloaded content.` "Fixing" it to CRLF is
  reverted byte-for-byte on the next launch. Read the header line before deciding a file's format is
  wrong.
- **The split is per PROFILE and per FILE:** `plugins.txt` was LF in two profiles and CRLF in the other
  four on the same day, while modlist/loadorder/plugingroups were CRLF everywhere. Detect and preserve per
  file, never per instance.
- **Plugin files can carry stray CRs in an LF file** (2 of them, seen 2026-10-30). A profile helper's
  line reader then returns ONE giant line. Hand-edit those files LF, and never call a helper's `save()`
  on a plugins file.
- Never trust `head -c N | grep $'\r'` to detect line endings — it gave a false "LF" on a
  CRLF-throughout file. Count bytes: `d.count(b'\r')` vs `d.count(b'\n')`; equal and non-zero = CRLF.
  Cheapest confirmation of an insert: byte-size delta should be exactly `len(name) + 2`.
- Prefer a Python byte-level edit over `sed -i` on these files.
- **PowerShell globs square brackets.** `Copy-Item`, `Get-Content`, `Select-String`, `Get-Item`,
  `Test-Path` all treat `[` `]` as a wildcard character class. Half the Authoria mod folders start
  with `[NoDelete]`, so a "backup" `Copy-Item` produced a 0-byte file while still printing success.
  Use `[System.IO.File]::ReadAllBytes/WriteAllBytes/Copy`, or `-LiteralPath`, or the Bash tool. Python
  `glob` has the same bug — use `os.listdir`. **Always verify a backup's byte size against the source
  immediately after creating it.**
- **The Bash tool on this machine collapses `\\` → `\` before the shell sees it, even inside a quoted
  heredoc.** A Python literal `"1\\fileid"` arrives as a form feed; `"\\0\\b"` becomes NUL+backspace.
  A hand-written `meta.ini` was silently corrupted this way (2026-08-21); the only visible symptom was
  a Python `SyntaxWarning: invalid escape sequence` — treat that warning as a corruption alarm.
  It also corrupts **C++ source**: `"Data\\SKSE\\Plugins\\X.ini"` compiled as `"DataSKSEPluginsX.ini"`
  (MSVC does not error on `\S`/`\P`), so the plugin found no ini, parsed 0 rules, installed no hook,
  and did nothing in game with no error anywhere — one whole build/install/play cycle lost.
  - Fix: forward slashes in generated source (every Win32 API and `std::ifstream` accept them), or
    write the file with the Write/Edit tool. Then re-read and assert no bytes < 32 other than
    tab/CR/LF, and grep the compiled binary for the expected literal before shipping. Also make the
    plugin log loudly when its config fails to open; a silent early return is what hid this.
  - **Same trap, more places:** a Python `b"\\2026"` literal reached Python as an octal escape (a
    `.replace()` meant to repair it was a silent no-op); write a literal backslash as `\x5c` or
    `chr(92)`, and shell `printf` collapses it too. Two MO2 executables written into
    `ModOrganizer.ini` `[customExecutables]` with `workingDirectory=C:\1. AUTHORIA\...` came out
    single-backslashed, Qt read them as escapes and MO2 dropped both entries on its next save
    (2026-10-24). **Write MO2 ini paths with FORWARD slashes**, as MO2 itself writes them.
  - Other Bash-tool breakages: `(tasklist | grep -qi modorganizer && exit 1); python ...` does NOT abort
    (`exit` in a subshell only ends the subshell, and the write still ran with MO2 open). Guard writes with
    `if tasklist | grep -qi 'modorganizer\|skyrimse'; then echo RUNNING; else <write>; fi` or check inside
    the writing script. A python heredoc containing triple SINGLE quotes dies with "unexpected EOF"; write
    long scripts with the Write tool and run the file.
- **`7z a -r <archive> <dir>` is a trap.** `-r` makes the last path component a recursive NAME PATTERN, so
  7-Zip scans the whole parent tree (it hit a dead junction and exited 1, stopping an `&&` chain on
  2026-10-15). A bare directory argument is already added recursively: `cd` to the parent, run
  `7z a -tzip -mx=3 <zip> <folder>` with no `-r`, check `exit=$?` on its own line, then `7z t`.
- **Never quote a plugin slot count taken while MO2 is open.** A census resolving winners from
  `modlist.txt` reflects whatever MO2 last flushed. On 2026-08-18 "253/254 full slots, Ninirim will
  eat your last one" framed a real install decision; the settled figure was 237/254. Prefer an
  apples-to-apples **diff** (census the `.bak-*` copies and current, report the delta and which
  plugins changed classification) over two absolute totals.
- **The `[NoDelete]` twins exist in only 3 of the 6 profiles.** 29 `[NoDelete] *` mods sit near the top of
  three modlists (winning by priority) and are absent from the other three, so a mod whose `[NoDelete]`
  copy is newer runs at an OLDER version elsewhere (Bobbing Framework 2.0 vs 1.2). Never read a version
  from `mods\<name>\meta.ini` alone — grep the target profile's modlist for a `[NoDelete]` twin first.
  Content that needs the newer twin goes in DISABLED in the profiles without it.

## Backups and recovery

- **`backups\<label>-<date>\` is mostly pure duplication.** Measured across 21 folders / 31.0 GB:
  only **41 files (8.5 MB)** existed nowhere in the live `mods\` tree. A backup identical to live has
  zero rollback value; it only looks like safety. Index `mods\` by `filename|size` and compare before
  keeping or deleting, and report the unique-byte count, not the folder size.
  - You need **both** comparisons: same-relative-path-within-the-same-mod catches superseded versions;
    name+size-anywhere catches truly orphaned files (and can produce a false "not unique" when the
    match is in a different mod).
- **`overwrite\` is the real blind spot** — presets and generated output created between backup
  bundles. **C: keeps Volume Shadow Copies** (~6 shadows over ~3 days). An overwritten RaceMenu preset
  was recovered from them on 2026-07-30, hash-verified. Enumerating shadows needs elevation: pattern
  is `Get-CimInstance Win32_ShadowCopy`, `mklink /d` to each `DeviceObject`, copy the target out, log
  to a file the non-elevated session can read. **Shadows rotate out within days — act immediately.**
  Never declare a clobbered file lost before checking VSS.
- **Scan `C:\Users\User\Downloads` before claiming an archive is missing.** The user's archives are
  browser downloads, not MO2's downloads folder. Scan with no name filter.
- **An archive in Downloads whose name matches one of your own generated patches is a pre-edit copy,
  not an upstream release.** `Kaidan Wig Slot 44 Patch.7z` was byte-identical to the pre-ESL-flag
  backup; installing it would silently revert the flag and burn a full plugin slot. Diff first.
- **Scratch MO2 trees built by tooling can JUNCTION into the live `mods\` folder.** A
  `Remove-Item -Recurse` on one would have deleted the whole build, and size scans double-count through
  it (626 GB read, 1 GB real). Before deleting any temp MO2 tree: scan for reparse points, remove each
  junction with a plain `cmd /c rmdir` (link only), verify the target's entry count, then delete.
- **A bugcheck zero-fills open files** (sizes kept, all bytes `0x00`) — see
  [SKYRIM_CRASHES_INPUT_AND_UPSCALING.md](SKYRIM_CRASHES_INPUT_AND_UPSCALING.md). Dated `_backups\`
  copies before every write are the recovery path; check `count(b'\x00') == len` before calling a file
  "malformed".
- The user's archives moved off `Downloads` on 2026-09-03 into a categorised tree on D:
  (`D:\1. MOD STUFF\1. SKYRIM FILES\<category>`; search by category); a restore that expects them in
  `Downloads` now finds it nearly empty. Fresh browser downloads still land in `Downloads` first.
  - **That tree is NOT a backup of MO2's `downloads\` folder.** The 2026-09-12 dedupe pass (user-approved,
    Recycle Bin, 111 files / 5.86 GB) removed the byte-identical twins, so some LIVE archives (Bobbing 2.0,
    Animated Ships 1.0.0, FollowerParkour 2.2, two Smooth Terrain versions) exist only in
    `C:\1. AUTHORIA\downloads`. Dedupe by md5 only; an older version can be the live one in another profile.
  - Folders prefixed `- ` there are the user's hands-off sets; never move, rename or dedupe inside them.
- **Aesthetic overrides for different subjects go in separate mod folders.** Retiring a retint hub for
  one reason silently reverted an unrelated tree colour it also carried.

## FOMOD installs

After installing from a multi-option FOMOD, **diff the archive's asset list against what landed on
disk.** Picking option folders by hand reliably drops **shared** assets that sit outside any single
option but are referenced by the option you took. It bit three times in one session (2026-07-27/28):
`subs` mode stripping the `textures` folder level, `wrap` mode burying a plugin under an extra nesting
level, and a children FOMOD dropping 8 eye textures the chosen patch meshes reference.

- List with `7z l -slt` (switches BEFORE `--`; `-i!` patterns need `-r`), normalise away the FOMOD
  wrapper prefix, keep only real files (read the `Attributes` line — DAR/OAR/facegen use `<plugin>.esp`
  as a *folder* name), then set-difference against every mod folder the archive fed.
- Cross-check survivors by reading texture paths straight out of the facegen NIFs and running
  `housecarl_asset_status` on them. ABSENT is the proof.
- **Restore a missing mod whole; do not reconstruct it from its assets.** Blackface was chased twice
  with facegen files alone and failed both times — the NPC RECORD carries `TintLayers` (the layer
  INDEX matters, not just the colour) and `TextureLighting`, and no facegen can override that.

### Reconstructing FOMOD choices, and updating by rebuild

MO2 stores no record of FOMOD choices. `_tools\mod-install-helpers\fomod_tool.py providers <extracted
archive> "<mods\folder>"` names which option each installed file came from; `simulate <archive>
<choices.txt> --inst <folder>` must print **EXACT MATCH** before the choice set is trusted; then
`--out <staging>` and `robocopy /MIR /XF meta.ini` into the live folder. Used for a 30-group UI FOMOD
(proven byte-for-byte on three folders whose names are SWAPPED relative to their archives — do not "fix"
that) and for a religion mod whose 63/80 options follow one rule: select every option whose source esp is
active. Keep the old archive; a hotfix that touches only the required core can then be applied without
re-deciding anything. When a FOMOD update REMOVES an option you still need (a DBVO-patched menu file for
an older DBVO), carry the old option forward as its own small mod above the main one and re-check its
base file's hash on every update. Old FOMOD choices can also be recovered by hash-matching every archive
option folder against the installed files (watch option folders that contain their own `meshes\` segment).

## Hidden Nexus mods are still reachable

Proven 2026-08-20 recovering Immersive World Encounters (mod 18330, file 249072). A hidden mod blocks
the page, the REST API, and `housecarl_nexus_mod` ("Mod not found"). Three back doors stay open:

1. **File list, keyless:** `housecarl_nexus_graphql` →
   `query{ modFiles(modId:"X", gameId:"1704"){ fileId name version sizeInBytes uri } }` returns every
   file including the exact fileId and canonical filename.
2. **Download:** the `nexusmods` MCP with a logged-in session. Nexus's GenerateDownloadUrl endpoint
   does not check hidden status and mints a valid tokenized CDN URL.
3. **Authenticity:** `fileHashes(md5s:["<md5>"])` maps the hash back to modFileId/modId/version, which
   proves a copy is bit-genuine. Compare `sizeInBytes` exactly too.

Write the `.meta` sibling by hand afterwards — MO2's Query Info fails against hidden mods. Dead ends
already checked: Wayback has no nexus-cdn captures, archive.org has no mirror, the translated pages are
esp-only.

## Reading a public Wabbajack list's real state

The shared list is not necessarily the user's instance (this instance is a fork of a 2.5.1 base; the public
list was at 2.9.9 on 2026-09-14). To read the public state exactly: the repo's `modlists.json` gives the
current version and `links.download` (an authored-files CDN URL); `<url>/definition.json.gz` lists the
parts and `<url>/parts/<n>` serves 2 MB each (a plain GET returns HTML; 8 parallel fetches pulled 3.06 GB
in under a minute; downloading needs the user's OK). The `.wabbajack` is a zip whose `modlist` entry is JSON:
`Directives` with `To` paths, and `InlineFile` entries carrying bytes by `SourceDataID` (profile files,
`ModOrganizer.ini`, Synthesis settings, the list author's hand-made plugins). Mods hosted on Nexus are
`FromArchive` only, so their plugins cannot be read from it. A directive's size lets a local file stand in.
Any "share with the list's players" job must target the public version, never the instance.

## Updates go in as NEW folders in the target profile

When the user is testing in a new profile, installs and updates go ONLY there: an update is a NEW mod
folder with the version in its name, enabled in that profile; the old folder is disabled there and left
untouched in the other profiles (2026-10-30 batch). Keep a ledger in the new folder. A bad update is then
a one-line rollback: Bottled 1.0.22 hard-blocked a deformable-terrain DLL ("Incompatible DLL", all hooks
disabled), so the profile went back to 1.0.11 by flipping the two folders. Check a framework update's DLL
blocklist against the plugins already installed.

## Update sweeps

MO2's own update cache is noise for a Wabbajack list (list-managed mods update via hotfixes, never
piecemeal) — 902 rows of it. The real set is **mod folders created after the last hotfix rebuild**:
harvest `modid`/`fileid` from each `meta.ini`, then one `housecarl_nexus_check_updates` batch. Of ~80
mods swept on 2026-08-27, only 4 were true deltas. File-level checks (`id#fileid`) beat version
compares on multi-main-file pages.

- **An author who publishes no changelog forces you to derive updates by diffing** — files against the
  backup, DLL strings, and the ESP record list. Two of those diffs found a full plugin appearing (a slot
  eaten silently) and an INI path moving (custom binds silently reverting).
- **A hidden Nexus page can make `housecarl_nexus_mod` say "not found" while `nexus_check_updates` still
  resolves the file ids** — the file check is the answer that matters.
- **Version-identical updates happen:** a 3.2.7 Embers install was byte-identical to the installed 3.2.6
  under the same FOMOD choices (fingerprint: option-root-aware tail matching), so the update was a
  `meta.ini` stamp only. Prove it before touching 52 dependent patches.

## Generated output: the traps

- **A raw tool-output folder dropped into `mods/` is auto-discovered, auto-enabled, and its plugins
  auto-activated** — at a priority that can sit above the curated copy of the same output. A stray
  `my UBE output` folder at priority 106 silently stole 21 files from the BodySlide output (reverting
  built meshes to unbuilt reference-body ones — a reference body under a preset-built head IS a "neck
  gap"), 7 from a fix mod, and 4,527 from the curated converter output, plus activated two duplicate
  plugins. Nothing errored, because the curated output and the raw run share ~99% of their paths.
  - **Fast diagnosis:** build a relative-path `HashSet` per mod folder and intersect the suspect
    against every mod BELOW it. Overlap count plus priority order names the victim in one query.
  - **After ANY visual regression that follows "I moved something", diff `modlist.txt` against the
    newest `.bak-*` FIRST.** A line that appears with no matching removal is a newly discovered
    folder, not a reorder.
- **Never base a hand-authored patch on a generator's records or asset paths.** The user re-runs
  these tools; a frozen copy goes stale or breaks. (This is what the bundled `tool-output-awareness`
  skill is for.)

### Run order: patchers and Reqtificator BEFORE DynDOLOD

**Rule (2026-09-26): every plugin generator runs before DynDOLOD, and DynDOLOD runs last.** The order for a
Requiem list: Synthesis / Reqtificator / other patchers, then TexGen, then DynDOLOD.

- DynDOLOD refuses to start when ANY plugin in the data folder masters `DynDOLOD.esm`/`.esp`:
  "Found Requiem for the Indifferent.esp. It contains DynDOLOD.esm as a master". It checks plugin FILES, so
  an unticked plugin still trips it (disable the mod or `.mohidden` the file). Cause here: the Reqtificator
  ran after the last DynDOLOD run and its CustomLockpicking transformer patched 12 records DynDOLOD.esm
  defines (4 CONT + 8 DOOR copies named `*_DynDOLOD_BASERECORD`), putting DynDOLOD.esm at master index 47.
- Before any DynDOLOD run, TES4-MAST-scan every enabled plugin file (about 10 s) for masters
  `DynDOLOD.esm`, `DynDOLOD.esp`, `Occlusion.esp` and clear each hit. In that scan only the Reqtificator
  output and a hand patch re-applying PG texture sets to DynDOLOD copies depended on it; Synthesis output
  was clean on 09-03 and 09-26. Verify output masters after every run anyway.
- With `DynDOLOD.esm` absent from the order, the Reqtificator (it reads only plugins BEFORE its own
  output) cannot take that master, and DynDOLOD then copies the Requiem-patched containers and doors
  itself, because its copies are made from the winning record.
- **If the Reqtificator is rerun after a DynDOLOD run** (it happened on 2026-09-26 10:22, giving master 47
  of 228 again), the next DynDOLOD run needs the RftI output regenerated first with the DynDOLOD output mod
  UNTICKED, then Synthesis, then DynDOLOD. Plan that before any LOD regeneration. The master budget for a
  rerun (225 - 1 + up to 10 new) must stay under the 254 hard cap.
- DynDOLOD can crash in the test build at random (an EInvalidPointer gathering Solstheim CELL/LAND on
  2026-09-26; not data, not memory); a second run with identical settings completed. Keep the crash logs.
- Sequence after a big input change (2026-10-17): Pandora, then the Reqtificator, THEN Synthesis, because
  Synthesis outputs load after RftI and read it.

### ParallaxGen / PGPatcher

- **The output-path field in the dialog is DESTRUCTIVE.** It retains the previous run's path and
  **empties that folder at the start of a new run** — 18 minutes before the new output finishes.
  Retargeting to a new folder for a new profile destroyed the old profile's 6 GB output with no
  backup and no VSS shadow.
- **`DynDOLOD.esm` and `DynDOLOD.esp` both master `PGPatcher.esp`** (verified by TES4-header scan
  across 4,271 plugins — the only two dependents, but active in every profile). So an emptied PG
  output leaves DynDOLOD with a missing master: the profile is broken, not merely un-parallaxed.
  **PGPatcher first, DynDOLOD second, always.**
- **DynDOLOD bakes PG's output into its own records two ways**, so a PG re-run silently breaks LOD
  even when no file is missing: (1) its STAT/MSTT/ACTI records carry alternate-texture entries
  pointing at `PGPatcher.esp` TXST FormIDs, and PG numbers those in *discovery order*, so any re-run
  renumbers them — snowdrifts drew cabbage soup, an inn drew a coin; (2) its `Model.File` can point
  into PG's per-variant mesh copies under the dups folder.
- **Repairing that without a re-run:** read the mesh the record points at, take the named shape's
  diffuse, and find the PG TXST whose first texture slot is that path. Entries whose texture has no
  patched set get REMOVED so the mesh's own already-patched textures apply. Do NOT blanket-delete —
  11 of 58 pointed at sets carrying complex-material slots the mesh lacked. **Read the WINNER, not the
  file, and match by shape Name, never by entry index** (indices differ between versions).
- **`meshes/_pgpatcher_dups/N/...` must be REPLACED, never deleted** — PGPatcher.esp points references
  at those paths, so removing them yields missing-mesh markers.
- **To undo a generated-output override, restore the pre-generator WINNER** (walk modlist priority
  skipping the output), never the mod you assume authored it. Undoing a PBR ember override by copying
  from Embers XD would have silently deleted the 26 of 109 paths where the pre-PG winner was a
  different mod (FYX campfire edition, MIC anvil patch, Lux, an oil-lamp mod…).
- **Set Mods dialog:** the checkbox marks "this mod has parallax/CM textures", not priority — every
  unchecked row had an empty Shader column. The list sorts **checked-first, then unchecked**, each
  group in exact MO2 priority, and the two groups interleave in MO2 (measured spans #88..#4011 vs
  #24..#224). So the unchecked block under the red "Losing Mods on Bottom" banner does NOT mean those
  mods lose. Never read conflict standing off a row's position. Keep "Lock to MO2 Loose File Order"
  ticked. Purple rows are mods PG has not seen before.
- **A mesh replacer for a mesh ParallaxGen has processed is invisible until the PG copies go.** The
  parallax output (and any PBR revert layer built on it) carries a copy of the original mesh at a higher
  priority than any hand-placed replacer; 643 of 721 animated-tree meshes and a hearth replacer were
  buried this way. Never raise the replacer above the outputs block (PG reads the VFS winner and would
  just oscillate); delete those specific copies from the output (backed up) — or wait for the user's
  next PG run.
- A CNAM-only tree-sway retune plugin that overrides hundreds of TREE records WHOLE decides, by its load
  position, whether earlier mesh repoints and Synthesis-added scripts on those trees survive. Load it
  directly after its base mod, early.

- **DynDOLOD built against a NON-PBR PGPatcher.esp is wrong in a PBR lane.** In the PBR profile 38 of 40
  of DynDOLOD's TXST links landed on the wrong texture (found 2026-10-18); the fix is a DynDOLOD rerun after
  the PBR PG pass, not a patch.
- **A PG pass re-textures meshes you did not want PBR'd** (the two unlit fire meshes of a dungeon-fire mod,
  the same effect that made lit embers render white). Fix: a revert mod holding the original meshes
  (byte-identical), placed above the PG output.
- **Switching output mods off for a PG run drops their plugins.** With PG Output - PBR, DynDOLOD, TexGen
  and xLODGen outputs unticked for a run, six output plugins were removed from the profile; the profile will
  not launch until restored. Restored at their exact old slots and groups from `.bak-pre-output-restore-*`
  copies. See the MO2 prune trap below.

### MO2 prunes the plugins of an unticked mod (and reshuffles around them)

Disabling a mod whose plugin is in the lists, then opening MO2, DROPS that plugin from `plugins.txt`,
`loadorder.txt` and `plugingroups.txt` (Picta's Nordic patch, 2026-10-12; PGPatcher.esp and PG_1.esp when
`PG Output - PBR` was found unticked, 2026-10-25). MO2 also reshuffled 10 master-block plugins next to the
one it pruned. For A/B tests keep the mod ENABLED and only un-star the plugin. To restore: record the exact
neighbours first (the slots are in the investigation notes), put the mod back with MO2 and the game closed,
restore the plugin lines and group, and confirm 0 missing masters. If you find an output mod unticked,
ask who did it before re-ticking; it may have been deliberate.

### Synthesis

- Authoria's Synthesis is 0.36.6 (from 0.35.5, 2026-08-27). **0.36.x retargets patcher projects to
  net10.0, so the .NET 10 SDK is mandatory** — without it every git patcher dies with `NETSDK1045`.
  SDK 10.0.400 installed side-by-side with 6/8/9.
- Upgrade = copy the release zip's entries over the top and leave the user state alone:
  `PipelineSettings.json`, `GuiSettings.json`, `Data\`, `.git\`, `logs\`. 0.36.6 drops
  `BuildHost-netcore\...BuildHost.dll.config`; delete it as a stale leftover.
- **Pin semantics** (cost a wrong conclusion once): `Match` = use the versions **the patcher project
  itself lists**, NOT "match the installed Synthesis". `Manual` (the profile-level pin) overrides each
  patcher's listed versions. Read `ListedVersions` vs `TargetVersions` in the log to see which won.
- The settings folder is a git repo — `git log -p PipelineSettings.json` reconstructs the full patcher
  history (used once to prove a "missing" patcher was never there).
- **The Worldspace group's output overrides EVERY LAND record** (the RemoveLandscapeVertexColor
  patcher copies the winner at run time) and many exterior CELLs, and it sits in the outputs block. So
  installing a terrain-sculpting mod or authoring a LAND patch has NO visible effect — "house buried
  under terrain / floating road" — until Synthesis is re-run. Say so; never "fix" it by editing the
  output. The same holds for a grass mod that paints new land textures (dormant until the re-run, then a
  cache bake).
- **Git patchers with version pins newer than the profile's manual pins need version type `Match`** on
  that patcher (it then uses the versions its project lists). A Synthesis group named after a mod's plugin
  outputs `<name>.esp` and shadows the real plugin.
- **The same output also overrides every map marker REFR that starts Visible** (139 records from 22
  plugins, the NoStartingMapMarkers patcher copies the winner and strips the flag; 2026-10-15). An icon,
  name or flag edit on a map marker in a hand patch is out-loaded until the Worldspace group is re-run.
  Write the edit, say the rerun is owed, never edit the output. A land patch authored 2026-09-03 was buried
  for 23 days until the 09-26 rerun picked it up.
- **Synthesis 0.36.6 cannot BUILD patchers inside MO2** (`Mo2BuildBlockedException`: the VFS is
  incompatible with .NET SDK builds). Run `Synthesis.exe` directly from its folder once to build, never Run
  there, then run from MO2.
- **"runtimepack ... createdump.exe was not found"** (Requiem-Experience patcher, 2026-10-21): Synthesis
  reuses a cached self-contained build under `%TEMP%\Synthesis\<id>\Git\<id>\Runner\<patcher>\bin\Release\
  <tfm>\win-x64`, and something removed `.exe` files from Temp (not Defender; its history was clean).
  Fix: copy `createdump.exe` back from
  `%USERPROFILE%\.nuget\packages\microsoft.netcore.app.runtime.win-x64\<version>\runtimes\win-x64\native\`,
  or delete that bin/obj so Synthesis rebuilds. If it recurs, repeat the copy.

### NGIO grass cache — partial regeneration

Proven method (2026-08-19 → 08-21, ~105 cells across two jobs). NGIO-NG 1.6.8 + Grass Cache Helper NG:

- It walks EVERY cell (grid −64..64) of each worldspace in `Only-pregenerate-world-spaces`. **File
  presence never gates generation** — which is why "delete to force regen" tests look invariant.
- The only gate is `Stock Game\PrecacheGrass.txt`: one CRLF line per done cell,
  `cell_<WorldspaceEditorID>_<x>_<y>`. Pre-fill it with every cell EXCEPT the targets and a Tamriel
  pass takes ~20 s. NGIO deletes the file on success — that is the pass-succeeded signal, along with
  `Grass generation finished successfully!` in its log and non-zero files in `overwrite\Grass`.
- Output is always BASE-named `<ws>x####y####.cgid`. The season suffix is added only on READ, so
  rename outputs yourself per pass.
- **Writing a cell whose base file exists APPENDS a second document to it and corrupts it.** Move the
  Default base files of the whole processed area (targets + 2–3 cell margin) out before a pass and
  restore afterwards. This applies from the SECOND pass onward even on a brand-new worldspace.
- **The 2026-08-19 run that was reported "all verified" left 98 corrupt files.** A full parse of every
  cache file dated on/after 2026-08-01 found 88 holding 2 concatenated documents and 10 holding 3. Of
  those, 32 were the same bake twice and 66 were two *different* bakes concatenated (the wanted content
  is the SECOND document). A 3,000-file sample of the whole cache is **4.30% malformed**, so ~4,000
  files from the original bake carry the same doubling and the build has been running on them.
  Repairable offline by truncating/extracting — no game launch needed.
- **cgid format** (derived and cross-checked): u32 nTypes; per type — u32 pathLen (incl NUL), path
  bytes, f32, u32 GRAS FormID, 3 flag bytes, u32 nBlocks; per block — 28 bytes (7 floats), u32
  nInstances, u32 stride (always 16), nInstances × 32 bytes. Not 4-byte aligned. **Corruption
  signature: the parse ends before EOF and a second valid header sits at that offset.**
- Content follows the pinned `Season Type` in `po3_SeasonsOfSkyrim.ini` (1 win, 2 spr, 3 sum, 4 aut).
  A cell with no grass in a season produces no file. **Authoria's "Default" cache was baked in SUMMER
  state (3), not seasons-off (0)** — with 0, snowy cells produce no file at all.
- `Updating-Cache = true` only prevents the start-of-run wipe of `Data\Grass` through the VFS.
- **ORDER RULE:** bake grass only AFTER the terrain is final (Synthesis Worldspace re-run, landscape
  patches enabled). The 08-19 manor bake ran before Synthesis and every tuft floated.
- **Check the Seasons whitelist first.** `po3_SeasonsOfSkyrim.ini` has a `Worldspaces` whitelist per
  season. A worldspace absent from all of them gets zero swaps, so the grass is identical in every
  season by design — bake once and COPY to `.WIN/.SPR/.SUM/.AUT`. Not checking cost five game launches
  where one would have done.
- If the list sets `Only-load-from-cache = true`, a worldspace with no cache has **no grass at all**.
- A newly baked worldspace is not in the permanent `Only-pregenerate-world-spaces` list, so a future
  full regeneration skips it.
- **Existing-worldspace single-pass variant (Blackreach, 2026-09-03):** park ALL old cache files of the
  worldspace from all five season mods before the pass (the append guard), bake once, and because the
  worldspace is in no Seasons whitelist one pass feeds all five mods (base file in Default, suffixed
  copies elsewhere). ~10 s. One cell came out as TWO documents from the SAME run (the log prints only
  periodic progress lines, so a doubly-generated cell is invisible there) — **always run the structural
  parse on the outputs** and keep the second document. The seasons ini that wins is the one in
  `overwrite\SKSE\Plugins`, not the mod copy. Grass-only regen needs no other generator.
- **The `.cgid` FormIDs are runtime IDs at bake time, and stale ones still render** — an ESL insert does
  not invalidate a cache (details in the grass section of
  [SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md)).
- **A grass-bake launch can rebuild the CRDW cache while the old cache files are parked** and the new
  ones do not exist yet — NGIO then finds no cache on the next play launch (see CRDW below).

### FasterNGIO — offline grass cache (supersedes the in-game passes above)

FasterNGIO 1.4 (Nexus 194151, installed 2026-10-15 as an MO2 executable; later 1.6) bakes the whole NGIO
cache offline in under a minute, Default plus all four Seasons-of-Skyrim season files in one run, so it
replaces the five in-game passes and their staging rules. It re-implements the engine's grass placement,
rejects blades inside objects by GPU ray tracing (D3D12/DXR, CPU BVH fallback), reads `GrassControl.ini`
and the game INIs' `[Grass]` keys, and writes `.WIN/.SPR/.SUM/.AUT` from Seasons' own swaps. Placement:
vanilla (engine grids, blocky edges) or smooth (default; blends across cell edges).

- Tune GRAS densities first (the cache stores placed blades), then bake, look, adjust, rebake.
- **VFS trap (2026-10-24):** with "Rebuild cache files that already exist" ticked (REQUIRED after terrain
  changes, else existing cells are skipped), a run through MO2 rewrote the 88,214 existing cells IN PLACE
  inside the enabled cache mod (MO2 redirects writes to existing files into their owning mod) and put only
  new cells in Overwrite; the Output box was ignored. So the old mod is NOT a fallback after a rebuild.
  **Procedure:** with MO2 closed UNTICK the live cache mod before every bake so all files are new and land in
  Overwrite, then merge into a dated mod. Keep all season files in ONE cache mod.
- Bake after terrain is final (Synthesis Worldspace). Untick cities: the 10-15 bake put city grass on the
  under-ground layer ("floating"; Whiterun parked 2026-10-18).
- An orange log line `Ray-cast-texture-forms: expected formid:Plugin.esp, not '904'` means one malformed
  ignore entry in `GrassControl.ini`.
- The user runs it (tool rule); the agent files the outputs afterwards with MO2 closed.

### DynDOLOD "Create assets for CS Optimized Grass" ruins grass (2026-10-15)

After any DynDOLOD rerun, check `meshes\landscape\grass` in its output. If it exists the option was on:
145 NIFs rewrote 142 full grass meshes to point at a 4096 atlas tile instead of their own complex-grass
texture (quarter-res, flat-shaded, "sideways" grass), plus Mesh LOD `_lod1` stand-in planes. They outrank
the grass-mod meshes. Park both folders (`meshes\landscape\grass`, `meshes\LOD\Grass`), turn the CS Grass
Optimizations Mesh/Mid/Far LOD off, rebuild the CRDW cache; the clean fix is a DynDOLOD rerun WITHOUT that
option. Ruled out first, with numbers: the NGIO cache, Seasons swaps, CS Grass Lighting. Rendering side:
[SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md).

### UBE converter (`Authoria-DaysTool.exe`)

1. **A killed run poisons every later run.** Incremental reuse checks only that an output *exists*,
   never that it is valid. 53 of 1,066 meshes were zero-filled and every later run reported them as
   `reused_incremental` with `blocked: 0`. Detect with a header check over the whole output — a real
   mesh starts with ASCII `Gamebryo`. `nif_inspect` is the other tell ("NiflySharp could not parse
   this mesh"). Delete the bad ones and re-run with `--reconvert`. **Run this check after every
   conversion, not just after a crash.**
2. **`blocked ... winning female mesh not found as a loose file` is usually a redundant `Meshes\`
   prefix.** Model paths are relative to `Data\Meshes\`, so `Meshes\...` resolves to `Meshes\Meshes\...`.
   Skyrim tolerates it; the converter does not. Exactly 18 of Ninirim's 1,877 ARMA paths carried it and
   were exactly the 18 blocked units. BSA-only meshes are a genuine different cause of the same message.
3. **A re-run no-ops once the previous output is enabled** — it skips any ARMA already covered by an
   active SkyPatcher INI. Disabling the mod is not enough; physically move the INI out of the output
   folder.
4. **It registers its own output mod at the TOP of `modlist.txt`, DISABLED** — above the FWMF/LOD
   blocks. Delete that line and re-insert it enabled in the right place. It also prunes modlist entries
   whose folder no longer exists, so diff before assuming damage.
5. **It is blind to its own output mods, so a re-run DOUBLE-ADDS.** It never sees the 4,000+ existing
   `armorAddonsToAdd` lines, so trap 3's skip cannot fire for anything the curated output covers —
   re-running a source plugin mints a SECOND UBE ARMA for every piece and SkyPatcher adds both, giving
   double geometry. Fix: let it own the whole lane — run scoped `--mod X --out <new folder>`, then
   strip that source's lines from the old INIs (filter on the `SourcePlugin.esp|` prefix in
   `filterByArmors=`; rewrite, don't delete, lines that MIX sources). Keep the old output enabled
   (already-converted meshes come back as `cache_hits` and are not re-emitted) and put the new one
   ABOVE it. Verify the new INI is a strict superset.
- Always scope with `--mod "<plugin>.esp" --out "<new folder>"`. Launch with `nohup ... &` — a plain
  background Bash call dies with the session, which is what caused trap 1.
- Order: BodySlide build first, converter second (it reads the load-order-winning loose mesh).
6. **It mangles the UTF-8 BOM of every SMP xml it copies** — a BOM-bearing source comes out starting
   with the bytes for `ï»¿` before `<?xml` (C3 AF C2 BB C2 BF → should be EF BB BF). Byte-replace after
   every run; older output copies still carry it.
7. **It DEADLOCKS if nothing drains its stdout.** Run through a pipe whose reader stops consuming (a
   foreground PowerShell piped to `Select-Object` that times out into the background), the 12 workers
   fill the pipe buffer and block: every process alive, memory resident, **zero CPU accumulated across
   all of them over 20 seconds**, no plugin written. Not slow — stopped (the same run took 26.5 s once
   relaunched). Diagnose with two `(Get-Process Authoria-DaysTool | Measure-Object CPU -Sum).Sum` samples
   20 s apart. Launch with `Start-Process -RedirectStandardOutput <file> -RedirectStandardError <file>`
   and tail the tool's own log in `tools\CBBE to UBE\logs\`. After killing a stalled run delete the WHOLE
   output folder (trap 1). `Start-Process -ArgumentList` given an ARRAY does not quote arguments with
   spaces — join a double-quoted string.
8. **Two authoring gaps that regress on every run** (it regenerates ESPs and xmls wholesale): minted ARMAs
   inherit the RAW first-person model path (MOD5), so body-included sources show the vanilla-race skin in
   first person; and AlternateTextures indices are authored against the tool's OWN mesh, so a
   hand-remade winning mesh with a different shape order silently re-targets the swap onto the body.
   Plus the placeholder shader on collision proxies — see
   [SKYRIM_ASSETS_MESHES_AND_FACEGEN.md](SKYRIM_ASSETS_MESHES_AND_FACEGEN.md).
- The 09-03 runs did NOT register their output in `modlist.txt` or prune anything (traps 3/4 did not
  fire) — diff the profile files rather than assume either way. Fresh conversions are logged as
  `incremental … reused` (accounting quirk; the worker lines above the log header are the real
  conversions).
- **houseCARL in-place compaction and mod-folder creation can also leave stray DISABLED lines at the TOP
  of a modlist** (above the Testing separator). Look for and remove them before placing.

### Cached Recursive Directory Walk

CRDW caches the startup walk of `Data\Textures`, `Meshes`, `Interface`, `Music`, `Sound`, `Scripts`,
`Strings`, `Grass`, and the cache is only valid for the loose-file set that existed when it was built —
so every generator run invalidates it. The **"Automatic CRDW" MO2 plug-in** (`plugins\crdw_auto_mode\`,
Nexus 189151) now decides the mode itself: it watches mod install/enable/priority changes AND marks the
profile dirty whenever MO2 launches any executable that is not Skyrim or SKSE, writes its own
`CRDW.ini` with `ShowPopUp=false`, and keeps caches per profile. **So "answer Yes to the popup" is a
retired action item** — there is no popup, and the first launch of each profile self-rebuilds.

**But the plug-in is blind to file changes made OUTSIDE MO2.** It rebuilds only on MO2 events (mod
install/enable/priority/plugin moves, non-Skyrim executable launches, missing cache files). Scripts that
write loose files directly — cache collects, mesh deletions, mod folders created before MO2 opens — leave
the cache stale: a grass-bake launch rebuilt the walk while the Blackreach cgid files were PARKED, the
collect put 37 files back, and the next play launch logged "cache is current; LOAD selected" with no
Blackreach grass. Verify by byte-searching the profile cache
(`profiles\<p>\CRDW Automatic Mode\cache\data_grass_.cache`; the copies in `overwrite\SKSE\Plugins` are
the OLD location, ignore them). **Rule: after any scripted loose-file change under Textures, Meshes,
Interface, Music, Sound, Scripts, Strings or Grass, delete `data_textures_.cache` from the active
profile's CRDW cache dir** — a missing REQUIRED cache marks the profile dirty and the next launch
rebuilds all eight (grass, music and strings are OPTIONAL; their absence changes nothing).

## Stale MCP server entries

A user-scope MCP entry with nothing listening (`mo2` at `http://127.0.0.1:27015/mcp`, ECONNREFUSED every
session) costs a warning each start. It was removed 2026-10-15 with `claude mcp remove mo2 -s user` (config
backed up) at the user's request. houseCARL is the MO2 bridge. A session that still shows it started before
the removal. Do not re-add it; ask what server was meant to listen there.

## Driving desktop GUI tools

The dedicated computer tools are browser-pane-scoped, but general code execution closes the gap:
`user32` SendInput / `mouse_event` / `SetCursorPos` for hands, `Graphics.CopyFromScreen` → PNG → the
Read tool for eyes, `WScript.Shell SendKeys` for keyboard, `GetForegroundWindow` title polling for
state guards. `SetProcessDPIAware` so screenshot pixels equal cursor coords. A full Outfit Studio SMP
rigging job was completed this way end to end.

**Before saying a desktop task needs the user's hands, check the scriptable path:** real CLI/API →
library (verify the pip package actually exists; `pynifly` does not) → scripted GUI with screenshot
verification at each step. Hard rules for GUI driving: menu open → click in ONE invocation; modal
dialogs persist across invocations; title-guard before typing into any dialog; prefer keyboard
accelerators and clipboard paste over typed text; never blind-Enter through a warning dialog.

This capability does **not** extend to launching MO2 or the game.

Two shell traps met on the way: `dumpbin /DISASM` from Git Bash needs `MSYS_NO_PATHCONV=1` or the switch
is rewritten into a path; `unzip` patterns miss zip entries whose names use backslashes — use Python
`zipfile` and normalise. And a Python `b"\2026"`-style literal sent through the Bash tool reaches Python
as an octal escape — write a literal backslash as `\x5c` or `chr(92)`, then byte-scan the written file.
