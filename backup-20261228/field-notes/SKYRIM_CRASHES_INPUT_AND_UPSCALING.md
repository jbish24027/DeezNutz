# Skyrim SE — Crashes, Input Latency and the Upscaler Stack

**Class:** REFERENCE field note. Coverage to 2026-11-07. What was learned from 2026-08-29 on chasing
crashes, freezes, input lag, Papyrus floods and the upscaler / frame-generation stack. Several entries are
records of being wrong, kept so the wrong turn is not repeated. Companion to
[SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md) (the renderer) and
[SKYRIM_RUNTIME_LAYERS_AND_SKSE.md](SKYRIM_RUNTIME_LAYERS_AND_SKSE.md) (co-saves, DLL analysis, the MCM
128-slot cap and BUSY race).

**Which renderer a lesson belongs to.** Until 2026-09-24 the renderer was the Community Shaders AIO ("CS
era": CS 1.8, PureDark Skyrim Upscaler AIO Build 13/14 beside it). Since 2026-09-24 the live renderer is
**Bottled Shaders** (a CS-derived build with its own Upscaling feature: Streamline DLSS + FidelityFX FSR3
frame generation, 1.0.4 to 1.0.11). Every upscaler / frame-gen entry below says which one it was measured
on. Do not carry a "works" or "broken" verdict across the line without a test.

## Meta-lessons

- **SKSE plugin logs are overwritten at every launch.** Only Papyrus logs rotate. For any transient
  in-game glitch, read `Documents\My Games\Skyrim Special Edition\SKSE\*.log` BEFORE the user relaunches,
  or the trigger is gone. A blank inventory list on 2026-09-08 stayed unexplained for exactly this reason
  — save forensics proved the data intact (identical item list before and after the reload), so it was a
  display-side transient, but nothing remained to say why.
- **Every performance number measured on this machine is suspect until the hardware is proven stable**
  (next section). Do not tune shaders against a framerate that may be a degrading CPU.
- **A mechanism read from code is a hypothesis until a result the user can see confirms it.** The
  Alt+Tab-guard freeze story below is one launch, one hang, and a user who says they never alt-tabbed.
  It is written as facts only, and must stay that way.
- **When a symptom has several owners, find out which lane before answering.** "Button-to-animation
  lag" had four owners sorted by button; the first session answered for the one lane it had measured.
- **Read a mod's own log before the cause theory.** Magelight, the upscaler and Papyrus logs each
  named the trigger time or the producer; the theories that skipped them (the 10-08 LOD-shadow story
  below) died on the next crash.
- **Check the hardware verdict against the exception record, not the module name.** A write fault on a
  register-only instruction or a RIP inside an instruction is not software (next section).
- **How much to spend on GPU-driver crash hunting: little.** After three nvgpucomp64 crashes two
  multi-agent workflows plus hand analysis cost more than the user would pay (2026-10-12: "too many tokens
  on this gpu crash thing"). On the next crash write two lines (module, time, what preceded it), offer
  the cheap steps once (driver update, the software A/B, the hardware note) and go back to the job. The
  standing rule is in [AUTHORIA_WORKING_AGREEMENTS.md](AUTHORIA_WORKING_AGREEMENTS.md).

## The machine: an unstable i9-14900K zero-fills files

Six hard crashes between 2026-08-12 and 08-31. Five minidumps, every one in the file I/O stack
(`WdFilter.sys`, `FLTMGR.SYS` twice, `bfs.sys`, `Ntfs.sys`), plus one Kernel-Power 41 with no dump.
**The decisive detail: two FLTMGR crashes with exception `C000001D` (STATUS_ILLEGAL_INSTRUCTION) inside
Microsoft-signed kernel code.** Signed drivers do not contain illegal instructions; the CPU executed bytes
that were not valid code. That is a CPU/memory integrity fault, not a driver bug. Hardware: i9-14900K
(the Raptor Lake degradation family) on a 9-month-old BIOS, 4 × DDR5-6400 (past the IMC rating with four
DIMMs). Both SSDs healthy; GPU clean (no PCIe replays, no throttle reasons — its x8 Gen5 link is M.2 lane
sharing, not a fault). Recommended and NOT yet done as of 09-10: XMP off / JEDEC 4800 as the cheap
decisive test, BIOS + Intel Default Settings, MemTest86, `chkdsk /scan`.

- **A bugcheck zero-fills files that were open.** 2026-08-31: 28 files in the MO2 instance kept their
  sizes but read back as all `0x00` — Root Builder's `BuildData.json` (315 KB of NUL → `JSONDecodeError`),
  the profile's `plugingroups.txt` (MO2 then rewrote it as a bare header), the upscaler ini, ~20 mod
  config inis. **A "corrupt JSON/ini" may be all-NUL, not malformed**: check
  `open(p,'rb').read().count(b'\x00') == len(d)` before blaming an edit. A size-0 filter misses these.
- **Back up before every write.** The dated `_backups\` copies were the only reason the upscaler ini was
  recoverable.
- MO2 rewrites `modlist.txt`, `loadorder.txt`, `archives.txt`, `lockedorder.txt`, `initweaks.ini` and
  `plugingroups.txt` together in the same second. Matching mtimes across them means MO2 wrote them.
- **Still true on 2026-10-25, user position unchanged.** The user declined the BIOS / XMP steps on
  2026-10-12 ("not confident in my ability to do that") and asked for what can be done from the software
  side. Offer the hardware order once (XMP off to JEDEC 4800, BIOS 2001+ with Intel Default Settings,
  MemTest86, `chkdsk C: /scan`), then drop it. Offered and not done: power plan max processor state 99
  (no turbo, reversible) as a no-BIOS diagnostic. Two more bugchecks on 2026-10-25 (04:39 `0x3b`, 05:28
  `0x1e`, both `c0000005`) came ~2 min after a heavy GPU job finished. All 88 files written that day were
  checked, none zero-filled. Rule: heavy GPU/CPU jobs run in small batches at low priority with fsynced
  outputs, and only after the user agrees. Minidumps need admin (cdb is denied without it).

### The October crashes inside `nvgpucomp64.dll` (NVIDIA's shader compiler)

Four SkyrimSE crashes on the driver's own idle-priority compile thread, each during an all-core compile
burst: 2026-10-08 (Ivarstead exterior, 15.9 s Lighting compile just before), 10-11 (Sev Cut cell load,
frame gen already off), 10-12 06:07 (fail-fast stack cookie, Bottled 1.0.11, 2 s after a cell change),
10-13 17:31 (`0xC0000409`, a different offset again, on confirming a new character in RaceMenu).

- **Two of the exception records are impossible for correct hardware.** 10-08: a WRITE access violation
  on `test al, al` (register-only, cannot write memory). 10-11: RIP two bytes INSIDE a real instruction
  (the return address of the preceding `call r8`) with an operand / fault-address mismatch. On-disk driver
  bytes confirmed both. Same fingerprint as the August FLTMGR `C000001D` crashes.
- **Everything software-side was cleared by test.** All 3112 DXBC blobs hash-valid and WARP-valid; the 25
  suspect blobs create cleanly on the RTX 5090; all 3112 mutated to defeat the driver cache and
  cold-compiled and drawn on the real GPU in one process with zero failures (161 s); 247 Lighting mutants
  cycled for 60 s and the 18 largest drawn for 30 s each (~27 M draws) without a fault. The NVIDIA DXCache
  file is preallocated, not corrupt.
- **The software theory that died: Bottled 1.0.7's terrain-shadow "LOD shadow capture".** The first two
  crashes both came 1-3 s after a capture (`EnableLODShadow = true` by default in 1.0.7, the author's
  1.0.8 note: "kind of buggy"), and that crash type never existed before 1.0.7. The user's call was
  "almost certainly something we did". The 1.0.11 DLL has none of the 32 LOD-shadow strings, and crash 3
  still happened on 1.0.11, so the theory is disproven. Next software candidate recorded (untested):
  Landscape Seams, which adds Lighting permutations. Propose it as an A/B, do not just switch it.
- **Lowering Bottled's compiler threads does not cap the burst.** Bottled compiles HLSL to DXBC on its own
  threads (`Compiler Threads` 30 to 16, `Background Compiler Threads` 8 to 4 were set), but the NVIDIA
  driver compiles each created shader lazily at first use on its OWN idle-priority (-15) pool sized to the
  machine. With 16 Bottled threads all 32 logical cores stayed above 90% for 3.5 min at startup, and 11 were
  above 90% in the 10 s before crash 3 while no new blobs were written (cell change, then first-use driver
  compiles).
- **Rule for the next one:** any crash inside a shader-compile burst is hardware-first. Check the exception
  record against on-disk bytes before hunting a shader. Keep the fps logger running (it dies on reboot and
  a Windows-Update reboot left the 10-08 launch with no capture; check it is alive before giving launch
  steps).

## Decrypting the exe before reading a crash address

`Stock Game\SkyrimSE.exe` (1.6.1170 Steam) is SteamStub v3.1 wrapped: `.text` reads as AES ciphertext
(Shannon entropy ~8.0) and the entrypoint sits in `.bind`. Feeding a `SkyrimSE.exe+OFFSET` crash address
to capstone gives nonsense — which is why one attempt was wrongly declared impossible. **It decrypts
offline in about ten minutes** (`pycryptodome` + `capstone`):

1. The SteamStub header is the `0xF0` bytes before the entry file-offset. XOR-decrypt it in place:
   `key = u32[0]`; for each following u32, `plain = enc ^ key; key = enc`. Signature at +4 is
   `0xC0DEC0DE` (accept the off-by-one `0xC0DEC0DF`; other header sizes give junk signatures).
2. From the header (`<IIQQIIQIIIIIIIIQQ` at 0): AES key = `[0x58:0x78]`, encrypted IV = `[0x78:0x88]`,
   stolen bytes = `[0x88:0x98]`, plus codeVA (0x1000) and appid (489830).
3. `iv = AES-ECB(key).decrypt(aes_iv)`; `plain = AES-CBC(key, iv).decrypt(stolen + raw .text)`. The IV
   barely matters — CBC only uses it for the first 16 bytes, and those are the stolen bytes. Write
   `plain` over `.text` at its raw offset; `decrypted[i]` is the original byte at RVA `0x1000 + i`.
   Entropy drops to ~6 and function prologues appear.
4. **Verify with a free oracle:** CrashLoggerSSE prints the faulting instruction; its bytes must appear at
   that RVA (`movzx r8d, byte ptr [r14+rbp]` = `45 0F B6 04 2E`). One byte-compare confirms key, IV and
   the RVA mapping at once.
5. Map RVAs through the Address Library `versionlib-1-6-1170-0.bin` and attach names from meh321's
   `AddressLibraryDatabase/skyrimae.rename`; RIP-relative operands then resolve to vtable RTTI names and
   string literals. **Confirm an Address Library ID by instruction shape**, not by a quick parser — one
   home-made versionlib reader was off by one; CrashLogger's own ID labels were right.

## Two crash mechanisms, both proven from the decrypted exe

### `BSWin32KeyboardDevice::Process` indexing with a bogus scancode

`SkyrimSE.exe+0CDE0A2` (AddrLib 68782 + 0xF2). Layout: device+0x70 = the `IDirectInputDevice8*`;
+0x78 = ten buffered `DIDEVICEOBJECTDATA` (24 bytes each; `dwOfs` = scancode); +0x168 `prevState[256]`;
+0x268 `curState[256]`. `Process` sets the count to 10, calls the GetDeviceData wrapper (Acquire → Poll →
GetDeviceData, **return value ignored**), then loops `curState[dwOfs]` with **no bounds check** — any
`dwOfs` outside 0–255 is an instant access violation. The live count is the dword at `[RSP+0x80]` in the
crash log (one instance: count 1, `dwOfs = 0xFFFFFFFF`). Vanilla polls input on a BSJobs worker thread,
which owns the device and its one buffer.

**Alt-Tab Stuck Key Fix (`AltTabFix.dll`)** is the only thing in the order touching it from elsewhere:
on WM_ENABLE / WM_SHOWWINDOW / WM_ACTIVATEAPP its WndProc hook runs `ResetInput()` → keyboard `Reset()`
(zeroes 512 bytes of state) then `Process(0.0f)` **on the message thread**. That call sequence is in the
08-26 crash stack. Its `[FocusTheft]` detours were off; only this off-thread path was live, and there is
no ini switch for it (`bEnable` is all-or-nothing).

- **Fix in place (09-08): NOP the 3-byte `call [rax+0x10]` (`Device->Poll(0)`) at DLL RVA `0x240F7`**
  (`_tools\alttabfix-poll-patch\patch_poll.py`; `--check` after any update; the script refuses on a
  context mismatch). Everything else in the mod stays.
- **Do NOT fix it by disabling the mod.** Tried 09-08: the game froze as a save finished loading. The
  mod also NOPs a `js` at `Main::Update+0x61` — vanilla's `if (KeyState(VK_TAB)<0 && KeyState(VK_MENU)<0)
  return;`, which skips the whole frame while Alt+Tab reads as held. Whether that guard caused the freeze
  is NOT established (the user states they did not alt-tab; no bugcheck, no dump, plugin set identical to
  the working session). One occurrence, cause unknown — facts only.
- Better AltTab is unrelated (cursor / XAudio only).

### Unpaused sleep/wait menu + a wheel that re-lays-out text every frame

Three CTDs at a bed, 2–19 s after the sleep/wait wheel opened: `EXCEPTION_ACCESS_VIOLATION` on the
render thread inside `GFxEditTextCharacter::Display` (AddrLib 85611) → the text-layout cluster,
reading a 16-bit format-flags word off a NULL pointer (the recurring `and 0x8080 / cmp 0x8080` test). A
null text-run format during HTML edit-text re-layout of the wheel's own time/date fields.

**Mechanism:** the winning `SkyrimSoulsRE.ini` had `bSleepWaitMenu = true`, so the menu was UNPAUSED
and game time kept advancing. Modern Wait Menu's DLL redraws on every `kUpdate`; while paused
`UpdateMenuTime` early-returns (hour/minute unchanged), while unpaused the minute ticks in real time and
AS2 `setTimeAndDate` fires repeatedly → `SetText` + `drawMask` re-layout on a live full-framerate menu →
the renderer reads a run format `SetText` just freed. High fps (frame generation) widens the interleave.
This is why the author says "Skyrim Souls compatible: yes" and cannot reproduce the "crash when I change
the wait time" reports.

- **NOT the skin** (the stock SWF still crashed) and **NOT the font** (the font library exports resolve).
- **Fix: `bSleepWaitMenu = false`** — the menu pauses like vanilla, the per-frame redraw early-returns,
  the wheel is kept. One ini line, CRLF + BOM preserved.
- A harmless missing-script error at the same bed (`BedrollForNPCsDBR`) is an unrelated marker.

### Capturing a hang instead of inferring one

`_tools\hang-dump\dump_hung.py` writes a few-MB minidump of a hung `SkyrimSE.exe` (self-tested 09-08);
`read_dump.py` prints every thread's RIP and stack as module+offset, readable against the decrypted exe.
Run it BEFORE killing the process. CrashLogger's Ctrl+Shift+F12 thread dump is the in-game alternative.

### A crash CrashLoggerSSE did not log, and freezes with no crash at all

- **Fail-fast exceptions (`0xC0000409`, `int 29h`, e.g. stack-cookie subcode 2) leave no `crash-*.log`.**
  Windows still records them: Application log Id 1000 (faulting module + offset) and 1001 (WER bucket
  BEX64), read with `Get-WinEvent -FilterHashtable @{LogName='Application'; StartTime=...}`. The dump is
  `%LOCALAPPDATA%\CrashDumps\SkyrimSE.exe.<pid>.dmp` (239 MB); WER also keeps `ReportArchive\AppCrash_*`.
- **cdb.exe is installed** (`C:\Program Files (x86)\Windows Kits\10\Debuggers\x64\cdb.exe`). Non-interactive:
  `cdb -z <dump> -c ".exr -1; .ecxr; k 60; dps @ssp L80; !analyze -v; q"` (1-2 min to load). The CPU
  supports hardware stack protection, so `dps @ssp` prints the CET shadow stack, the true return addresses
  even when the normal stack is smashed. `nvgpucomp64` has no symbols (shows as `nvGetCompilerInterface+offset`),
  report RVAs.
- **Freezes** (2026-11-06, Whiterun exit, no frame for 36 s, no crash log): `Magelight.log` has a stall
  watchdog (1500 ms) that dumps the MAIN-thread stack, search `Magelight stall`. `SkyrimUpscaler.log` writes
  `[LOADHANG ...]` GPU fence-wait lines. `Papyrus.0.log` "player changed cells" gives the trigger time. In
  that freeze the stack ran NMN_DeformableTerrain, hdtsmp64, OverlayFix, then a wait at `SkyrimSE.exe+0xFA405A`.
  Those three DLLs are pass-through hooks on the same game function, so the stack does NOT single out one mod.
- **"BlueScreen" Application events at boot are re-uploads of old `C:\Windows\Minidump` files** (and
  LiveKernelEvent floods the same way after a driver reset). Check dump mtimes before calling it a new BSOD.
  A GPU TDR shows as nvlddmkm 153 "Resetting TDR" and `HRESULT 0x88760870` = `D3DERR_DEVICEREMOVED`; every
  plugin that touches the device afterwards fails, so the crash log's "face" (a null-deref in an unrelated
  plugin) is not the cause.

## Papyrus queue backlog — the script-driven half of "input lag"

The stack dumps show 500–600 stacks with `Frame count: 0` and "Waiting on other stack for call": events
the engine dispatched that never began executing. The queue sits at steady state, fed as fast as the
default 1.2 ms/frame budget drains it; measured script latency 112–230 ms. **The Stack Dump Summary
block in `Papyrus.0.log` is the measurement — its top Frequency line names the producer.** Producers
measured, one per session: six `OnCrosshairRefChange` handlers (every ref the crosshair crosses spawns
six stacks); a player-alias `OnMagicEffectApply` (Rite of Arcana — declaring the event makes the engine
dispatch a stack for EVERY effect applied to the player; empty state-scoped declarations swallow it
cheaply but do not stop the dispatch); Sekiro Combat S `_SKII_BlockHitScript.OnHit` (598 stacks, heavy
body). **Each "Suspended stack count over threshold" dump FREEZES the VM and writes ~6,000 lines** —
Papyrus logging on the play profile is the instrument and the cost at once. Lever pulled (untested):
`fUpdateBudgetMS` / `fExtraTaskletBudgetMS` 1.2 → 2.4 on the active profile's `Skyrim.ini` (set 2026-09-09,
still untested).

- **Papyrus gets a fixed time slice PER FRAME, so low real fps starves it.** On a new game with native 4K
  DLAA + two NR passes + frame generation, real fps fell 25 to 16 and Papyrus throughput fell ~4x. The
  init sequence's MCM Recorder then hit "Suspended stack count over warning threshold" with
  `OnCrosshairRefChange` backlogs climbing 27 to 84 per script (2026-10-14). Workaround: NR off (F8)
  during the init sequence.
- **A new-game stall with no final "proceed" popup was the 3BA MCM step (2026-10-24).** Stuck at the init
  master sequence's MCM Recorder playback on step `0016_$MODNAME` (CBBE 3BA, keys set to Scroll Lock).
  3BA's menu DID register (137 menus, so the cap was not the cause once MCM Unlocked was in) and the
  recorder found the option, then froze at `McmRecorder_Player` `mcm.GetState()`, a call into the 3BA
  script object that had **573 queued `OnCrosshairRefChange`** events (handler is one line,
  `CrossHairRef = ref as Actor`). Five other crosshair scripts had ~550 each (KInteract, DAK steal label,
  SimplyKnock, DAK addons, SOS player alias). The same step stalled 10-14 (low fps), 10-17 (cap) and
  10-23 (cap). **Read the step name in the first stack dump of the log before guessing the cause.** Fix
  chosen by the user: remove the 3BA step from all three recordings (Base 0016, Easy 0016, Hard 0017) and
  set the two keys by hand. Never re-add it. Confirmed on a new game 2026-10-24. Vanity camera was ruled
  out (`fAutoVanityModeDelay = 9999999`).
- **A container that holds a huge ammo stack is a script flood waiting for a pickup.** Kaidan's prison
  chest (`kaiprisonchest`, 11DB1F:Kaidan.esp) held **1000x KaiArrow**. Taking it pushed the player past the
  Skyrim Arrow Overhaul quiver cap, `sao_quivermanager.DropSurplusAmmo` dropped 1000, and each drop sent one
  `OnItemRemoved` to ~15 inventory listeners (REQ_AmmoWeight adds / removes `REQ_Dummy_ArrowWeight_Medium`
  every time, NSR, PDV, FB, BF) - VM frozen, inventory menu broken (2026-10-24). Fix proposed, not applied:
  lower the chest count. **The user then said the inventory was already broken BEFORE the drop**, so this
  flood was a real second problem and not the cause. Check the log timestamps of the menu opens against the
  flood before pinning a symptom on it.
- **Mass-arrival floods come from per-actor abilities, not the scene.** Arriving at the Wanderers Fair
  (211 actors in high process) gave 5-7 fps for ~70 s and 565 stack dumps in one minute, because three
  per-actor scripts all fired in the same second: Requiem's `RFTI_NPC_PersistentSpellRescaling` (213
  instances, `OnEffectStart Frequency: 213`, removes and re-adds every persistent spell with 1 ms waits),
  OBody (156) and SOS (53). The crowd-cull script (a 0.5 s Papyrus poll) sat behind the flood and fired 70 s
  late. Facegen, lights and missing LOD cost nothing measurable.
  - The Reqtificator stamps the rescaling ability on every NPC as a fixed `npcExclusive` entry in
    `Reqtificator\Data\ActorAssignmentRules_Requiem.esp.conf`, with no condition and no keyword opt-out. It
    re-adds the 7 spells in `REQ_List_PersistentSpellsToReapply`; no fair NPC has any, so stripping it from
    those NPCs is pure script-cost removal. A SkyPatcher `spellsToRemove` on the winning NPC_ survives
    Reqtificator reruns.
  - OBody NG's plugin blacklist (`blacklistedNpcsPlugin*`) is an exact match on the ACTOR's first source
    file, so the Reqtificator overriding the NPC_ does not matter; it is checked AFTER the npc-formID / npc
    preset lookup. SOS NG 3.0.5 has no exclusion config; its per-NPC cloak effect (0012DD) is won by
    `Authoria - SOS Custom Races.esp` with 52 OR-flagged race conditions, so a new AND condition must go at
    **index 0**, not appended (an appended one is swallowed by the OR chain).
  - Installed 2026-10-15 (user's OK): INI + JSON via `_tools\fair-script-flood\install.py` and an in-place
    houseCARL op on the SOS custom-races ESL. The after-measurement was still owed (untested in game as of
    2026-11-07). A **hard hang at the load into the fair** followed on 10-15 04:57 (last frame 04:57:09, no
    crash log, no WER event, no dump, no driver reset), after three fair script fixes and a rebuilt
    Synthesis Worldspace output landed together. Not isolated; the next step was one retry, then split by
    disabling the fixes.
  - Rule after any fair update: rebuild the fair patch from the NEW quest record. A 2.0.1.2-era copy of
    quest 0014BD over 2.0.1.3 empties `Actors2` (cull off, no dancers, passport broken), and the
    Reqtificator must be rerun because RFTI holds every fair NPC_.

## Input-to-animation lag has four owners, sorted by button

1. **Every button — the frame pipeline.** Native 4K DLAA + NR at ~20–32 real fps, GPU-bound, with frame
   generation holding a frame back. `SSEDisplayTweaks MaxFrameLatency = 0` (driver default, up to 3
   queued frames); swapchain flags `0x802` = no latency-waitable object. PureDark exposes no Reflex key
   but ships `sl.reflex.dll` + `sl.pcl.dll`, so the NVIDIA overlay's PC-latency stat WORKS — that is the
   measurement. F3 toggles FG live for an A/B. Levers (ask first): NVCP Low Latency Ultra,
   `MaxFrameLatency = 1`, more base fps.
2. **Dodge — fires on RELEASE by design.** TK Dodge RE `bEnableSprintDodge = 1`, `iDodgeKey = -1`,
   `SprintingPressDuration = 0.25`: the plugin cannot tell tap from hold until the button comes up. Only
   a dedicated dodge button (`iDodgeKey` accepts pad codes 266–281) removes it.
3. **Script-driven actions** (bath key, Gather, anything Papyrus before `SendAnimationEvent`) — the
   queue above.
4. **Attacks — no input-side delay.** attackStart fires on button DOWN; MCO does not hook input. What is
   felt is the moveset's own anticipation (Nolvus packs 1.4–3.8 s mean attack) times a stance's speed
   malus.

Not the cause: a stale Pandora output, Animation Queue Fix, OAR parse times (30–70 ms per project),
BDI's "Fail to Inject PIE" warnings (load-time sub-graph noise).

Details that settle the lanes: Padborn's own hold-wait router (holdSeconds 0.6) is gated on
`OStimBridge::SceneActive()`, so it adds nothing outside OStim scenes; Padborn's sprint rescue is off by
config. Simple Power Attack is MCO-mode on mouse 5 (the pad uses vanilla hold, `fInitialPowerAttackDelay`
untouched at 0.3). The Bear stance's -20% attack speed multiplies the moveset's own anticipation.

## Dead door activation in interiors (2026-09-13 and 09-16)

"Selecting the door does nothing, I can talk to followers" happened twice (Jorrvaskr Living Quarters,
then the Temple of Kynareth, the second time through a reload). Both: entered with followers, spoke to
one, then the exit door was dead though doors had worked minutes earlier. Never resolved; the notes are
what was ruled out and how activation runs on this list.

- **Ruled out from files:** the SAO no-quiver patch (pulled for the test, recurred); saved globals for
  Interactive Interactions (AR_doors, AR_SkyrimSouls, AR_ThirdPerson), First Person Interactions
  (FP_AnimTrigger, FP_FollowerDoingFavor), DAK (DynamicActivationKey, DAKLock) and SimplyKnock, identical in
  working and stuck saves; the Everdamned "Devour" perk (its missing `PRKF__061557DF` fragment is a real but
  unrelated defect); door ref state (an empty game-only extra list is what dozens of used refs carry);
  Papyrus (no stack dumps, no II / FPI errors, dialogue opened and closed); the Padborn camera block (zero
  events). "Actor is chewing" is NPC_ChewScript on an NPC, not the player.
- **How a door activation runs:** II's `AR_AnimPerk` entry 0 is ReplaceDefault + RunImmediately on any target
  outside `AR_Interact_MissiveBoard` while the DAK global is 0, into `AnimimationsReborn_Fragments`
  Fragment_0. The winner of that script is **First Person Interactions'** copy. In FIRST person with an
  unlocked door and `FP_EnableOpenDoors=1` it returns without activating and relies on FPI's own perk, whose
  `OpenDoors()` silently returns if a MessageBoxMenu is open (Skyrim Souls keeps that menu unpaused) or a
  first-person door animation is already flagged. In THIRD person `AR_QuestScript.fOpen` (the Integration
  Patch's copy) ends every branch in `Activate()` except a locked Simply-Knock door. Followers stay talkable
  regardless: the final Else branch of ffriend always activates the NPC.
- **Leads, all untested:** the engine refuses load doors while the player is in a sit / furniture state
  (invisible, SAVED with the game, NPC talk still works); Dynamic Activation Key (keys LB 274 and RB 275,
  RB also Simple Power Attack and Wheeler next-wheel) leaves its global at 1 if a release is swallowed by a
  wheel or menu, and while it is 1 `DAK_KnockPerk` ReplaceDefaults EVERY non-actor activation (but would
  not explain talkable followers); BTPS ActivateHook. The user reported the II reach animation did NOT
  play on the dead door, so II's door branch never ran.

## Controlmaps: the binary file beats the text file

**The engine loads `Interface\controls\pc\controlmap.txt` and THEN applies `Data\ControlMap_Custom.txt`**
— the binary in-game remap file, shipped by Complete Controller Setup and by Padborn's layout options.
Every row it covers beats the text file, so a text-only edit is inert for any bound row (a 09-08 fix that
only edited the text file changed nothing). **Check the binary FIRST on any gamepad binding question.**
The in-game Controls menu rewrites this file in place.

- Format (decoded by diffing two layouts): three sections keyboard / mouse / gamepad, each
  `02 00 <len>` then 5-byte records `<u8 gameplay-event index> <u16 BE modifier> <u16 BE key>`, sorted
  by key. Event index = row within the Gameplay context (Forward = 0, Toggle POV = 0x0b). Unbound =
  `0x00ff`. Gamepad section starts at 0x10a; Toggle POV at 0x130 (`0b 00 00 00 80` = R3).
- **True Directional Movement's POV-button lock is a threshold trap:** with `bTargetLockUsePOVSwitchGamepad`
  a hold past `fTargetLockPOVHoldDuration` resets the hold timer and hands the event to vanilla as a FRESH
  press, so release toggles POV. Raising the slider only moves the trap. Fix: `= 0` and a dedicated
  `uTargetLockKey` (273 = right-thumb click; TDM pad index = 266 + button). An MCM reset restores both.
- Both fixes regress on reinstall from an archive that still carries the old controlmaps — repack it.
- An engine-level block (Padborn.dll 2.1.0: Detours on `PlayerCamera::ForceFirstPerson` and
  `TESCamera::SetState`, vfunc swallow of Toggle POV, per-frame watchdog) is what finally covers the 81
  loose scripts on this list that call `Game.ForceFirstPerson()` (First Person Interactions calls it at
  the end of every lever pull). Per-script patching is hopeless at that count.

## Hotkey conflicts: census method and resolved clashes (2026-10-23 and 10-29)

- **Census method:** walk the enabled mods' (and `overwrite`) winning `SKSE/Plugins`, `MCM/Settings` and
  `Interface` files for lines matching `*key*` / `*hotkey*`. Key homes: MCM Helper user settings
  (`MCM\Settings\*.ini`), SKSE inis and `StancesNG.toml`, OAR, SkyrimUpscaler, dMenu, DirtAndBlood
  `UserSettings.json`, and Spell Hotbar NG's `overwrite/SKSE/Plugins/SpellHotbarNG/Hotkeys.ini` (mod-maintained,
  edit with the game closed). A mod listed but disabled (Player Equipment Manager) is not a clash. The in-game
  Hotkey Reminder overlay (F11, `iActivateKey` 87) reads `Interface\hotkeysreminder_data.json`
  (`{"keys": {<name>: {label, color}}}`) and is where the list gets refreshed.
- **Community Shaders' `SettingsUser.json` stores WINDOWS VK codes, not DIK scancodes** (menu Shift+Enter,
  editor Shift+End, overlay F10, effects Num*, Effects11 Shift+Num*, shader-block PgUp/PgDn). A DIK number
  copied across lands on a different key: the WWM toggle on F10 was really a clash with the CS overlay and had
  to move to DIK 9. Check which code space a file uses before comparing numbers.
- **Clashes found 2026-10-23 (both mods fire) and resolved:** K Bestiary / Ride Along / Auto Combat; G Wheeler /
  WWM companion; U char sheet / Auto Combat detach; B horse whistle / Back Pocket; `;` water / MFO probe; `'` bathe
  followers / MFO harness; Y helmet / Outfit Wheeler edit; Z shout / Outfit Wheeler play; Shift+X bear stance /
  OAR UI; F3 SKSE menu / Upscaler framegen; Insert dMenu / DisplayTweaks (Shift+Insert, `ComboKey=1`, was never a
  plain-Insert clash). Then 10-29: SmoothCam shoulder swap Insert to RShift (dMenu owns Insert).
- **Hard rule 2026-10-29: the NUMPAD stays free for Spell Hotbar NG** (its slots moved from the number row to
  Num1-9, Num0). Everything that had taken numpad keys moved off: WWM companion End, command Delete; Outfit
  Wheeler edit / play Shift+9 / Shift+Delete; Auto Combat detach period; MFO probe / harness 0. Fixed slot 10
  versus the health potion on 0 is noted. In-game confirmation of the Spell Hotbar keys was owed.
- **A shared key is fine when the contexts differ:** B for Back Pocket and Horse Whistle on purpose, because the
  whistle script skips keys while any menu is open (`Utility.IsInMenuMode`) and Back Pocket acts in item menus.
  Left as-is for the same reason: SoS bend PgUp/PgDn vs MFEE scroll; OStim scene keys vs VBoS speed; Campfire Num. +
  Scroll Lock. Fight With Me defaults clash with Num8 / Num4 / Num2 and were planned to move.

## PureDark's upscaler (Skyrim Upscaler AIO) on the CS AIO renderer (CS era, 2026-08-29 to 2026-09-24)

Applies to the CS AIO renderer. For PureDark beside Bottled see "PureDark Build 19/20 on Bottled" below.
Live then: **Build 13 Hotfix1**, DLL renamed `SkyrimUpscalerNew.dll` (CS 1.8 `LoadLibrary`-probes eleven
literal paths including `Data/SKSE/Plugins/SkyrimUpscaler.dll` and disables ALL of CS on a hit; the ini
name stays `SkyrimUpscaler.ini`, hardcoded). Menu F6, FG toggle F3, NR toggle F8 (the default Numpad-minus
collides with Spell Hotbar and OStim). The ini is written in place inside the mod folder, never overwrite.

- **Never clean-reinstall this mod.** `nvngx_dlssnr.dll` (165 MB) and `sl.dlss_nr.dll` come from
  PureDark's SEPARATE patched-NR post and are in no hotfix zip. Update by swapping only the differing file
  (Hotfix2 was a one-file delta: `PDPerfPlugin.dll`).
- **Every build with the "NR without FG" / companion-device NR path POSTERIZES here** (cyan/magenta/yellow
  main menu): B13 Hotfix2 (08-31) and B14 Hotfix2 (09-02), both rolled back within the hour. The log says
  "success" (`NR will run on companion/FG GPU`, feature created) and the frame is garbage anyway. Not the
  dll pairing, not HDR. B13H1 (NR on the FG DX12 device) works. Untested idea for a future attempt:
  `mDLSSNRAdapterName` forcing NR onto its own device.
- **`mQualityLevel` must stay 5 (DLAA) on the CS profiles.** Any upscaling level renders at DLSS's
  internal resolution and presents it un-upscaled in the top-left corner. Not FG, not the proxy swapchain
  (the log's "created proxy SwapChain 2560×1440" prints render-size fields, not the desc), not init order
  (forcing `bEnableAutoDynamicResolution=1` early was tested and disproven). Most likely: CS's deferred
  pipeline composites at 1.0 over a 0.667 render because its own Upscaling feature was removed to hand
  the job to PureDark (`dynRes ratio 1.000`). **Consequence: these profiles run native 4K; framerate must
  be bought elsewhere.** The alternative (restore CS's own upscaler, drop PureDark) was rejected on
  2026-09-01 because CS ships no DLSS Neural Reconstruction (only NRD / REBLUR, a denoiser) and PureDark
  cannot be loaded NR-only: "Enable Upscaling" is a runtime UI toggle with no ini key, and the plugin
  installs `D3D11CreateDeviceAndSwapChain_Hook` unconditionally, a second owner of swapchain creation
  beside CS's own hook.
  - **It recurs whenever the ini is wrong at launch, on Bottled too.** 2026-10-15, PureDark Build 20
    (1.20.15) on the Picta (Bottled) profile: an F6 overlay change left `mQualityLevel = 1`; it did not
    apply live but the next launch read it (`quality=1 render=2227x1252 display=3840x2160`, main menu in
    the top-left 58% of the window, black below) with `mMipLodBias` drifted to -0.785875 (= log2 of
    2227/3840). After ANY overlay fiddling read the two keys before the next launch: an overlay change lands
    in the ini at once and bites one launch later.
  - 2026-10-29, top-left QUARTER (render 1920x1080): a script edit that set `mEnableDynamicMFG` false
    dropped the BOM-prefixed `[Settings]` header on line 1, so B20 found no settings and APPENDED a default
    block (quality 0 = Performance, mip -1.0). **Any script edit of `SkyrimUpscaler.ini` must keep line 1 =
    BOM + `[Settings]`; afterwards verify exactly one `[Settings]` and `mQualityLevel = 5`.**
- **A Quality-mode run leaves `mMipLodBias = -0.58` in the ini** and it stays after reverting to DLAA —
  textures over-sharpen and shimmer. Reset it to 0 whenever `mQualityLevel` goes back to 5.
- **Frame generation IS the "echo / warped halo / floating subtitles"** (proven 09-02 by FG off → gone).
  The user's preference is FG on + Dynamic MFG on (target 60) because MFG *reduces* the trail; the
  remaining trail is interpolation across the base-frame gap, and only base fps shrinks it. The
  Racemenu-Enhancer correlation from the timeline was never A/B-tested with FG on — unproven, and the
  Enhancer must stay enabled by the user's rule.
- **HUD fix vs the ReShade overlay, reverse-engineered:** with stock ReShade, PureDark registers as an
  add-on and renders ReShade's EFFECTS himself; ReShade's OVERLAY is drawn by `runtime::on_present` onto
  the swapchain back buffer AFTER PureDark captured the hudless colour and UI texture, so generated frames
  never contain it and `mEnableHUDFix = true` hides the ReShade menu. No ini key composites it. Method 1
  (hudless detection) flickers on camera motion because NR/ReShade change the final colour. ImGui /
  Present-hook overlays (Floating Subtitles, Detection Meter, SkyPrompt, Spell Hotbar, the wheel) draw
  after method 0's capture and trail under FG regardless — per-mod, not the upscaler. The user chose the
  ReShade menu over the HUD fix (`mEnableHUDFix = false`, F7 = ReShade; "Enable HUD Fix" is a live F6
  checkbox). Keep `mRenderReShadeBeforeUpscaling = true` so effects land in the hudless texture FG
  interpolates from.
- **Pacing:** PureDark's rule is VSync at the driver, off in SSE Display Tweaks (`EnableVSync=false`,
  `EnableTearing=true`; confirmed at the swapchain: `VSync: 0 | Tearing: 1 | Flags 0x802`), NVCP VSync on
  + G-SYNC. Caveats that can mask it: MPO disabled in the registry and Windows HDR off can leave the SDR
  window in DWM "Composed: Flip", where tearing is ignored. The 09-01 crash rebuild had silently replaced
  the user's tuned DisplayTweaks ini with the vendor default — diff that file after any restore.
- **ShadowPlay duplicate-frame counting is NOT pacing evidence on this DX11-wrapper stack** — captures
  show only the real-frame rate in every config, FG on or off. Withdrawn.
- The plugin rewrites `SkyrimUpscaler.ini` on every menu save/exit — re-read `mEnableDynamicMFG`,
  `mFGFrames`, `mMipLodBias` after each session. `mDLSSNRIntensity` is NOT clamped on load or save
  (disassembly), so 2.0 works on Build 13 despite the ini comment's 0–1 range; dragging the F6 slider
  clamps and writes it back.
- **CS's own Upscaling must be locked out both ways:** move `Shaders/Upscaling` + `Features/Upscaling.ini`
  aside AND `Disable at Boot → Upscaling: true`. File removal survives a SettingsUser reset; the JSON lock
  does not. CS installs its swapchain/Streamline hooks only for a LOADED Upscaling feature; HDRDisplay
  must also stay disabled at boot (it installs its own present hooks).
- **Ground truth worth knowing:** before PureDark (08-29) the "no upscaling" profile was really CS's own
  DLSS at Quality (2560×1440 internal) + CS frame generation (FSR3). The remembered 40–60 fps was upscaled
  and frame-generated; native 4K DLAA + NR is ~20–32.
- **Normal log lines, not faults:** `SL not initialised or DLSSG not available.` (once, before slInit),
  `DLSSNR snippet GetCapabilityParameters = 0xbad00007 FAIL_NotInitialized`,
  `NGX_DLSSNR_GET_SCALING_RATIO = 0xbad0000c ratio=0.0000`, ReShade's first DX12 `CreateSwapChain E_FAIL`.
  Streamline's production build ignores `sl.interposer.json` — no `sl.log` is possible.
- Build 14 (assessed): multi-GPU + RTX40 MFG unlock, nothing for a single 5090; ships its own
  `mAdapterName = NVIDIA GeForce RTX 4070 Ti` — never copy the vendor ini over a tuned one; bundles the
  RenoDX-patched (HashMismatch) NR dll, the genuine Valid copy is the right one on a 50-series.

### "DLSS 5" ReShade add-ons (Nexus 190077 / 190154) are not an upscaler (assessed 2026-09-02, CS era)

Verified by disassembly: a DX11→D3D12 NGX bridge add-on that inline-patches whatever exports
`NVSDK_NGX_D3D11_CreateFeature/EvaluateFeature` and mirrors the DLSS evaluate onto a private D3D12
session, plus a RenoDX "neural rendering post-pass" add-on. Zero frame-generation strings. On a
PureDark stack the bridge would hook PureDark's own NGX exports and run NR twice with a cross-device
fence in front of the FG proxy. Their NR knobs are the same snippet keys PureDark drives; the page's
"needs ReShade 6.8.0" is not encoded in the binaries (API 18 is accepted by 6.7.3). Not installed.
Bundled facts: the NGX / Streamline DLLs are byte-identical to PureDark Build 13's (310.8.0, sl.* 2.13);
190154's `nvngx_dlssnr.dll` is the HashMismatch RenoDX patch plus an unsigned ReShade 6.8.0.2155 `dxgi.dll`;
the only extra knob, "Enable Upscaling", runs NR at half resolution (a quality loss, not a capability).
**Superseded for 190154 on 2026-09-17:** its v1.0 main file is no longer these add-ons but the standalone
SKSE plugin DynamicShaderFrameGen (below); the 08-31 "do not install" verdict applies only to the add-on
pair (190077, and 190154's earlier files).

## Methods that worked

- **Distinct-frames-per-second from a ShadowPlay mp4** with cv2 (duplicate threshold 0.35 mean abs
  diff at 480×270) — valid on the pre-PureDark stack, invalid on the DX11 wrapper (above).
- **NVAPI DRS dump with ctypes** (`nvapi_QueryInterface` ids 0x0150E828 / 0x0694D52E / 0x375DBD6B /
  0x7E4A9A0B / 0xAE3039DA / 0xD61CBE6E / 0xDA8466A0, `NVDRS_SETTING` ver 0x13020) proves whether a driver
  profile carries overrides (here: six defaults, no Smooth Motion, no DLSS override).
- **A GPU/CPU sampler** (nvidia-smi + `Processor(_Total)` once a second, waits for the process) tells
  GPU-bound from CPU-bound in one session (~100% util at 500 W = GPU-bound).
- **Timeline forensics:** save-file mtimes = when they actually played; your own `.bak-<tag>-<date>` files
  = when a Claude session changed something; `dxdiag /t` for the current mode. `AdvancedColorEnabled` in
  dxdiag is Windows Auto Color Management, NOT HDR mode — the user states HDR is off.
- **`dumpbin /DISASM` from Git Bash needs `MSYS_NO_PATHCONV=1`** or the switch is rewritten into a path.

## DynamicShaderFrameGen (the open-source FG + DLSS 5 NR plugin), Nexus 190154 - 2026-09-17 to 09-27

Switched on 2026-09-17 (plugin 0.48) on the CS AIO profile; updated to the Experimental 0.57 on 2026-09-24
and measured from 09-25 on the PBR profile with Bottled's Upscaling parked. Lessons below say which.

- **What it is:** a fork of CS's own Upscaling feature (same D3D12 swap-chain proxy, same
  `Shaders/Upscaling/` paths) plus doodlum's ENBFrameGeneration FSR 3.1 code, with DLSS 5 NR built in. The
  public GitHub (jatelop8/DynamicShaderFrameGen) stops at v0.40 with no NR code. Unsigned DLL. It has **no
  upscaler**: v0.48 removed DLSS upscaling, so `EnableUpscale` / `QualityMode` / `RenderResolutionScale` are
  dead keys and the game renders native 4K. Never both it and PureDark enabled (it replaces PureDark's job).
  CS 1.8's blacklist probe list does not include its DLL name, so no rename was needed.
- **On RTX 50, swap in a genuine signed `nvngx_dlssnr.dll`.** The archive's copy (310.8.0.0, md5 58df574b)
  is an Authenticode HashMismatch RenoDX-style patch and, per Nexus reports on 5090 / 5080 / 5070 Ti, gives
  `status=parameter-allocation-failed` / `Feature 18 create failed 0xBAD00002`. Two users fixed it with a
  genuine copy; the plugin only checks the file VERSION (310.8.x). Park the bundled one beside it.
- **Ini choices that held:** `Provider 0` (FSR3 2x; the DLSSG provider flickers at boot on RTX 50, Nexus bug
  1132658, and the author says stay at 2x at 4K), `QualityMode 0` (any upscaling level on a CS profile draws
  a small image top-left), `ForceBackBufferCopy 1` (0 freezes the picture), shipped `.shipped-1.0` /
  `.shipped-exp-20260922` kept. ReShade coexists: it attaches to the game-facing proxy and its effects (incl.
  depth effects) land in the shared D3D11 texture BEFORE DLAA / NR / FG, with no HUD-fix trade-off. Home menu
  = HOLD ~1 s (a tap toggles FG). The proxy presents the D3D12 chain itself, so the author's Display Tweaks
  pacing keys are moot.
- **Known risks from Nexus (v1.0):** FSR3 FG "doesn't feel like it works" (overlay 2x, motion feels base); a
  4090 user's NR collapsed fps to 0.3 within minutes ("FPS Rampdown freeze", bug 1135029); lockpick UI black
  under FG; black screen at boot when game resolution differs from the monitor. The 0.57 branch has a 4K
  camera-turn edge blur the author has not fixed (`clipToPrevClip[3].w = 1.003906`).
- **First launch of 0.57 (2026-09-25 15:02) was a GPU TDR on the loading screen, not a plugin bug.**
  Watchdog: render thread stuck in the D3D12 Present from 15:02:47, black at :51, nvlddmkm 153 at :56.9,
  device removed, then CS "Failed to create pixel shader" x hundreds, NR "BeginD3D12 failed", and a Detection
  Meter null-deref at DataLoaded (the crash log's face). The CPU was pegged by CS's 30-thread first-launch
  compile (real fps 3.2). The ini was on `FenceWaitBusy=0`; the author's note: mode 0 "can stall the D3D11
  QUEUE if the fence is never signalled", mode 1 (CPU poll) "can only drop a frame". Escalation order if it
  freezes again: `NeuralRenderingEnabled=0`, then ReShade off (it hooks the FG D3D12 device, queues and swap
  chain; read `ReShade.log`), then `FrameGeneration=0`.
- **`FenceWaitBusy` must stay 1 while NR is on (2026-09-27).** Mode 0 measured +13 real fps (silent p50 / p90
  12 / 25 ms vs 15-20 / 36-40; floor 22 to 34-35 together with the grass mips) but produced an occasional
  full WHITE frame on the main menu and in play: a frame presented before the NR / FG work had written it.
  The author's docs have no fix. Mode 0 is only an option with NR off. Also: the render thread sits in the
  CPU poll 80-95% of rows in every session (the cost of mode 1).
- **`NRRenderScale` is NOT a render-resolution lever (2026-09-26).** At 0.75 the game still rendered native
  4K (render scale 1.000) while NR ran 2880x1620 guides plus a 3840x2160 copy path, and real fps FELL from a
  22 floor to 15-18 (+13.8 ms at the same camera). Reverted to 1.00. The only NR lever is
  `NeuralRenderingEnabled` itself.

### Lessons that apply to any FG / NR plugin update (learned 2026-09-24)

- **An "experimental" archive can ship the author's test-bench ini.** The 2026-09-22 branch's ini was
  literally configured for his DLSS-G 4x freeze hunt (PixelProbe on, Provider 1, QualityMode 1). Never
  drop a shipped ini in; enumerate the keys the DLL actually reads (its ini-key string table - 35 here,
  12 new since the previous build) and write every one explicitly, because a missing new key falls to a
  compiled default you cannot read from strings (`NRAllowWithFrameGen` absent = NR silently suppressed
  while FG runs).
- **Diff an update file-by-file before "reinstalling":** only 3 of 27 payload files changed; a
  whole-folder reinstall would have replaced the genuine signed `nvngx_dlssnr.dll` with the archive's
  HashMismatch copy (the RTX 50 `parameter-allocation-failed` failure).
- **A game-root DLL proxy is a singleton per filename.** Two mods shipping `Root/dinput8.dll` (a DLL
  loader and DLSSG-Transfusion) both chain to System32 and neither looks for a renamed original, so Root
  Builder can only deploy one - check `Root/` conflicts across enabled mods before staging any proxy.
  Also read what an unlocker IS (Transfusion retargets Blackwell kernels for RTX 40 and forces its own
  multiplier every frame) before enabling it on hardware that does not need it.
- **An FG plugin's author-provided Display Tweaks ini is not automatically better than a tuned one**:
  diff every key, classify pacing vs unrelated, and look for a rationale in the file - none here.
- The plugin's own known issue at 4K (camera-turn edge blur, non-affine reprojection matrix) is documented
  in its readme; judge it in play rather than as a config error.
- **A Root Builder / `Root/` proxy mod can be a second unlocker in disguise.** MFG Game Root File (Nexus
  810039) is DLSSG-Transfusion 1.4.1, an RTX 40 kernel-retargeting unlocker that Detours the Streamline
  interposer and NGX; dead weight on FSR3 and 6x smears at 4K. Left staged disabled in all six profiles.

## Frame budget at native 4K with NR + FG (measured 2026-09-26/27, Bottled, PBR profile with DSFG)

GPU / render bound and LOCATION bound: every plateau is flat for minutes at a fixed camera; no leak, no
periodic hitch; loads and teleports are the only stalls. Main menu alone ran 60 fps until the NR + FG chain
attached, then 40-44: the DSFG present path costs at least 8 ms per frame at 4K, so no in-world setting can
beat ~40 while it is chained.

- **Grass atlases without mipmaps were a real cost.** The test build's atlases had none; re-encoding with full
  mip chains (originals backed up) was one of the two standing gains (the other: ReShade
  `SkipLoadingDisabledEffects=1`). Together with `FenceWaitBusy 0` the measured floor went 22 to 34-35 real
  fps (09-27 launch 10); with the fence back on 1 the expectation was ~30-32.
- **ReShade `PerformanceMode=1` makes unused effects fail to compile** (the METEOR long-exposure banner,
  harmless); `SkipLoadingDisabledEffects=1` (this build's name for load-only-enabled) fixes the banner.
- **A flicker report right after a perf pass: bisect by reverting the low-value changes first** (ReShade
  PerformanceMode, `SSDO_MipSampling`, Skylighting 66/0.5). Here none was the cause; the occasional white
  flash was the raced frame from `FenceWaitBusy=0`.
- **Cost estimates, not measured individually:** NR 8-15 ms of ~40 (author: about half the render rate);
  ReShade Northman II SSDO + screen-space GI + bokeh DoF on top of CS 4-7 ms; `uLargeRefLODGridSize` 11 to 9
  0.3-1 ms; Grass Optimizations `FarLODPixelSize` 4 to 6/8 0.5-1.5 ms; the new DynDOLOD LOD only ~1.2 ms.
  Rejected as contradicting dense far grass: `MinDensity`, `MinPixelSize`, `FullDetailPixelSize`; also
  rejected: volumetric grid, Light Limit Fix cuts, water SSR, any `fBlockLevel` edit in SkyrimPrefs
  (a runtime writer owns it). `Astralite_*.json` overrides pin CloudShadows / GrassLighting / Skylighting
  (MaxZenith, MinVisibility) / SkySync / Wetness keys, so edits to those in `SettingsUser.json` do not land.
- **User decisions, dated (they change):** 09-26 NR stays on and "never propose `NeuralRenderingEnabled=0`";
  09-27 ReShade SSDO / PCGI / MagicDOF stay. **The NR-stays rule was SUPERSEDED on 2026-10-11** when the user
  asked to peel back to "just testing Picta and CS" (NR and frame gen off), and again on 10-14 ("we still
  wanted DLSS5"). Ask which is current before leaning on either.
- **Ground truth for the fps problem:** Bottled's CS 1.9 build carries CS's own Upscaling feature (settings
  persisted: `upscaleMethod` 3 DLSS, `qualityMode` 1 Quality, `frameGenerationMode` 1 FSR3 FG, the pre-08-29
  40-60 fps config) but its shader files were parked (`_backups\2026-09-24 - Bottled Shaders Upscaling
  parked`) and `Disable at Boot / Upscaling = true` locked it. Bottled has no neural rendering. The only
  route to usable fps with NR kept is rendering below 4K again.

## Bottled's own Upscaling + the dlss-unlocked (OptiScaler NR fork) proxy (Nexus 192945, built 2026-10-01 to 10-14)

Renderer: **Bottled** (Picta lane). dlss-unlocked = ShyVortex's OptiScaler fork with DLSS 5 NR, versions
NR-v0.9.32 then 0.9.51. Read from the fork's source and Bottled's Upscaling source; outcomes below.

- **Interception:** OptiScaler answers `LoadLibrary` of `nvngx.dll` / `_nvngx.dll` with itself; if NGX is
  already loaded at attach it only wraps it, so the proxy must load BEFORE Bottled loads Streamline (device
  creation). `SkyrimSE.exe` imports WINMM directly and not version.dll, so the proxy goes in the game root as
  **`winmm.dll`** (winhttp and dinput8 were taken; version.dll enters only via ReShade's dxgi.dll).
- **NR needs D3D12:** `Dx11Upscaler=dlss_12` (a background D3D12 device that reuses the queue Bottled's FG
  creates); native `dlss` has no NR. `FGInput=fsrfg` hooks `amd_fidelityfx_loader_dx12.dll` +
  `amd_fidelityfx_framegeneration_dx12.dll`, the names Bottled loads. Bottled hands a premultiplied UI texture
  and no HUD-less colour, so `DrawUIOverFG=true` is mandatory and `DisableUI` stays auto.
- **Package traps, each of which gives a silent "it runs but nothing happened":**
  1. The shipped ini has `[FrameGen] External=true` and `[DLSSG] AmpereMfgUnlock=true`, which forces
     FGInput / FGOutput to NoFG and refuses sl.* loads (log: "External frame generation: leaving
     Streamline/Reflex and MFG control..."). Set BOTH false.
  2. DLSS availability is decided in DllMain by a PHYSICAL-filesystem search from the exe folder before
     usvfs exists, so Bottled's `nvngx_dlss.dll` (only inside a mod folder) is never found: "nvngx_dlss.dll
     not found, disabling DLSS" then silent FSR 2.2.1 on D3D11, no bridge, no NR. Fix: a byte-identical copy
     at `Root\OptiScaler\nvngx_dlss.dll` (NOT under `OptiScaler\streamline`, which the search skips). Refresh
     it when Bottled updates (the old copy went stale at 1.0.11's 310.9.1). `[Log] LogLevel=2` hides the
     debug markers "nvngx_dlss.dll found at" and "UiResource found".
  3. `[ProcessFilter] TargetProcessName=SkyrimSE.exe`.
  4. The zip's root `nvngx_dlssnr.dll` is a patched copy plus an obsolete `nvngx.dll_dlssnr.dll` forwarder;
     replace with a genuine Valid 310.8 (SHA-256 E16BCF15...1FC8E) and drop the forwarder.
  5. `[Log] LogFileName` must be an absolute path outside the game root, or the log syncs into
     `overwrite\Root` and deploys into every profile. `[Hotfix] CheckForUpdate` defaults true (a GitHub call
     per launch): set false. The package ini has two bare-LF lines, edit with per-line terminators kept.
  6. Default hotkeys: Insert (menu), End (FG toggle, polled with NO modifier check, so Shift+End for the
     Bottled editor also toggles FG), PageUp / PageDown (fps overlay). Set to -1 / Alt+Insert.
- **Bottled side:** its blacklist is 11 `Data/SKSE/Plugins/*.dll` names only. The parked Upscaling runtime
  (20 files: `Features\Upscaling.ini`, `Shaders\Upscaling\` Streamline 2.10.3 + FidelityFX 2.3 + hlsl) goes in
  its OWN mod (`Bottled - Upscaling runtime`), enabled only in the profiles that want it: a feature whose
  Features ini is absent never loads, so the others stay upscaling-free whatever the shared
  `SettingsUser.json` says. DSFG's whole mod must be OFF first (its Streamline 2.13 + FFX DLLs sit in the same
  paths). `qualityMode` 0 = DLAA, 1 = Quality; `upscaleMethod` 3 = DLSS; `frameGenerationMode` 1 = FSR3 FG;
  Reflex forced off under FG. `GetUpscaleMethod()` falls back silently to FSR when Streamline does not report
  DLSS: "[FidelityFX] Created FSR3 context" in the log is the tell. `DX12SwapChain.cpp` does not null-check a
  failed `ffx::CreateContext`, so an XeFG / XeLL runtime failure is a crash at device creation; with
  `frameGenerationMode` 0 the D3D12 proxy path is skipped entirely. `frameLimitMode` 1 caps real frames at
  refresh/2 (82.5) when FG ran.
- **Root Builder hygiene:** `overwrite\Root` is deployed into EVERY profile and receives every new root file on
  a clean exit; a crash leaves the previous profile's root in place. Before a profile switch check the game
  root is the 12 vanilla files and `BuildData.json` is absent.
- **Log markers (OptiScaler.log):** "OptiScaler working as winmm.dll, system dll loaded"; "nvngx call: ...,
  returning this dll!"; "Captured D3D12 device from command queue"; "Creating new DLSS w/Dx12 feature";
  "DLSS-NR: feature created at WxH through NVIDIA NGX driver"; "DLSS-NR: the D3D11 bridge reached the
  hand-off"; "XeFG swapchain created"; "SetEnabled: true, result: XEFG_SWAPCHAIN_RESULT_SUCCESS (0)".

**Outcome history (read as dead ends):**
- **NR before the upscale is invisible.** `RunBeforeSR=true` runs NR on the render-size input, and DLSS then
  averages it away (user: invisible at 1440p). `WorkingScale` must equal the DLSS render width / 3840
  (Quality 0.6667, Performance 0.5, never Balanced).
- **Finished-picture NR is dead on this proxy (2026-10-02 to 10-06).** The fork refuses `FinishedPicture=true`
  for a DX11 bridge + DX12 swap chain; a 3-byte patch of `winmm.dll` (0x3186E2 `75`->`EB`; 0x32234D and
  0x32235C `59`->`10`) got it running every frame but the picture went near-black and speckled, also with the
  FP16 spatial variant. Suspect: the model is handed Bottled's 10-bit R10G10B10A2 back buffer. Reverted to
  the original DLL. Any proxy update silently replaces the DLL and nothing logs the MV patch, so check the hash.
- **NR after SR at 4K (config A, 2026-10-06/07)** ran right (NR 8.0-8.5 ms; 4.1 ms at 2560x1440; 46 real / 92
  shown) but was followed by an unexplained **half-speed GPU state**: 99% util at ~345 W (vs 575), memory
  controller ~21%, +20-23 ms per real frame, 22.6 real / 45 shown, seen in RaceMenu with FG off and from ~2 min
  into play to quit, not cleared by a cell load. NR's own time did not grow; CPU / VRAM / heat / shaders /
  location ruled out; the first-person camera state differed between fast and slow saves (cheapest untested
  test: toggle first / third person in the slow state). Likely the same thing as the 10-14 finding below.
- **CS frame generation + ReShade = FG stops after a few minutes and fps collapses until restart** (guide
  192945 v1.2 claim). The 10-14 build ran FG with ReShade off and the user concluded "so reshade wasn't the
  cause", so treat the claim as unconfirmed here.
- **Result of NR-v0.9.51 + DLAA + XeFG 2x, ReShade off (2026-10-14):** NR after SR on the linear-HDR DLAA
  output at 3840 (~8 ms) ran, ~40 fps, and the user found NR "basically imperceptible": "the ONLY time NR
  showed up a way I liked it was with PureDark's". Dropped for PureDark. 0.9.32 to 0.9.51 changed only
  `dxgi.dll` and the ini (new `DlssNr DenoiseFirst*` and XeMFG keys, default off).
- 2026-10-08 the S7 build ran right at 2560x1440 and then took an NVIDIA compiler crash on stepping out of the
  Vilemyr Inn (see the nvgpucomp64 section). Windows Update installed during that 150 s load screen.

## PureDark Build 19 / 20 on Bottled (2026-10-06 to 10-14)

- **Build 19 Hotfix1 was the first build with a "Community Shaders mode":** if `CommunityShaders.dll` +
  `Data/Shaders/Features/Upscaling.ini` exist and Disable at Boot Upscaling is not true, it turns its own
  upscaling off and only does FG + NR (NR at Present = finished picture). It also rewrites CS
  `frameGenerationMode`. Bottled 1.0.7 and 1.0.11 still blacklist `SkyrimUpscaler.dll` (a UTF-16 string): rename
  to `SkyrimUpscalerNew.dll` and its `_preload.txt`. NR strength is capped at 1.0 per pass (two passes chosen).
- **CS mode flickers on Bottled (B19 on 2026-10-06, B20 on 10-14 13:56), constantly, everywhere.** PureDark's
  AsyncLook installs 11 camera entry hooks ~8 s after load; Bottled verifies at InitD3D ~2 s later:
  "Legacy jitter/SetCameraData functions do not match the verified 1.5.97/1.6.1170 binaries;
  camera-projection adapters not installed", so DLAA jitter breaks. B19 also treated Bottled's 1440p MV /
  depth sub-rect as native 3840x2160, and NR still went to the companion device. Load order does not help.
  **A "no camera hooks" fix was INERT:** `mEnablePDFrameWarp` is not an ini key and the preload marker is
  irrelevant. Verdict: CS mode is dead; PureDark and Bottled's DLAA cannot share the frame.
- **Non-CS mode (Bottled's Upscaling runtime OFF) lets PureDark do its own DLAA, but then Picta / Effects 11
  never reached the screen** (user 10-14: editor changes did nothing, "still dark"; frame missing Picta's ~+2.7
  EV). A one-PureDark test with `mRenderReShadeBeforeUpscaling=false` was built to see whether the darkness was
  ReShade (Northman) applied to the pre-tonemap buffer instead of an E11 bypass; its result is not recorded in
  these memories (untested as of 2026-11-07). Judge ambient-light changes only on a frame known to include E11.
- **PureDark HUD Fix (method 0) can leave item menus blank: barter was "blur only" (2026-10-20 to 10-29, B20
  beside Bottled).** Using a Wanderers Fair stall counter opened BarterMenu with only the background blur; the
  ordinary inventory later went blank too, and Belethor's trade worked. Disproven by in-game tests: a
  dialogue-first script (Souls log "Dialogue mode: true"), renaming the keeper to remove "&" from the Souls
  target, stall data, Sanguine's Trade. Proven by logs: the SWF loaded (Vel'dun UI loose `bartermenu.swf`), the
  item data reached it (Description Framework looked up all items), Back Pocket reported READY. A SWF
  disassembly showed the item panel is shown only from `onConfigLoad` (`skyui.util.ConfigManager`, then
  `inventoryLists.showPanel`). **A Papyrus probe** (`SkyrimFairProbe` lines at 0.5 / 2 / 5 / 10 s after
  `ShowBarterMenu`, reading ConfigManager `_loadPhase`, Menu_mc visible / alpha, inventoryLists state / frame,
  category and item counts) showed the menu FULLY built and shown inside Flash (phase 2, state 1, visible, alpha
  100, 22 categories, 21 items). So the fault was in drawing the UI to the screen. The renderer then was B20 with
  `mEnableHUDFix = true`, `mHUDFixMethod = 0` (log "Game UI target hook native=false"). Setting
  `mEnableHUDFix = false` fixed it (user: "stalls workin now"). HUD Fix left off; its price is UI ghosting under
  FG, and method 1 is the user's call (it flickers, see the CS-era entry). An invalid first test: the 11:57
  launch was the quarter-screen Performance-mode ini damage described above. Skyrim Souls menus must stay on
  (the user refused turning any off). Lesson: when a menu's Flash state is correct and nothing shows, suspect the
  UI-capture layer before the mod stack.
- **B20 setup facts:** NR as TWO NR PASS sections at ExecutePoint 2 (Present), intensity 1.0 each (B20 caps 1.0;
  B13 ran 2.0); genuine Valid dlssnr (e16bcf15); log line "Community Shaders: dll= Upscaling.ini=
  disabledAtBoot= ... mCSUpscaling=" tells which mode engaged. Hotfix zips are loose DLL + PDPerfPlugin deltas.
- **Only PureDark's NR looked right to the user** (10-14); OptiScaler's and DSFG-era alternatives were judged
  imperceptible or costly. The renderer-side conflict, not the NR, is what blocks it on Bottled.

## ReShade before the UI on a D3D11 chain with depth (built 2026-10-13, Bottled)

- **Why the UI smeared:** under PureDark `mRenderReShadeBeforeUpscaling=true` ran ReShade's effects before the
  UI; in the Picta lane to 10-11 ReShade sat on a frame-gen D3D12 chain with no scene depth, so MagicDOF did
  nothing. Bottled 1.0.11 without FG leaves ReShade on the plain D3D11 chain WITH depth, so DOF ran after the
  UI and blurred it. Three extra DOFs (Matso / Ring / GP65 added via the overlay with PerformanceMode 0 +
  AutoSavePreset 1) also caused "double vision in the distance" (10-12).
- **Fix:** `AuthoriaReShadeBeforeUI.dll` (`_tools\reshade-before-ui`) wraps the call at ID 82084 +0x17A (1.6.1170
  RVA 0xFA507A, target ID 77247) and calls ReShade's `render_effects` there; ReShade 6.7.3 skips its Present
  pass and restores D3D11 state. Same method as doodlum / PureDark's SSE ReShade Helper, which CS and Bottled
  list as an incompatible DLL BY FILE NAME (do not install the original). It stands aside on a D3D12 runtime, so
  re-test the UI and read `SKSE\AuthoriaReShadeBeforeUI.log` if DLSS / FG / CS HDR is switched on. A PureDark
  setup rebinds ReShade to its own backbuffers and the plugin never completes a pre-UI pass beside it.
  Verified in game 10-13 04:28. Rebuild and re-verify the bytes after a game or ReShade update.
- With PerformanceMode 0 + AutoSavePreset 1 overlay edits overwrite the preset; keep a pristine byte copy
  (`Northman II.ini.original-159125-1.0`). Toggling effects live rewrote `TechniqueSorting`.

## No anti-aliasing looks like a shadow bug (2026-10-12 to 10-14, Bottled)

Black one-pixel horizontal dashes on far flat snow and faint stripes on dark walls appeared when the upscaler
was disabled at boot (Bottled 1.0.11's DLSS Quality blurred the picture and thinned the grass), leaving
`bUseTAA 0` and FXAA 0 = zero anti-aliasing. Wrong turns, in order: Screen Space Shadows off (not it);
shadow map 2048 to 4096 and `iNumFocusShadow` 0 to 4 (not it; a runtime writer resets focus shadow to 0 on a
screenshot); ReShade GloomAO + RadiantGI as prime suspect (ruled out: every ReShade effect one by one,
Effects 11 off, all CS effects off, the lines stayed; snow textures have full mip chains). The user's tests
ended it at undersampling. **Fix: Bottled Upscaling ON with `qualityMode 0` (DLAA) and `upscaleMethod 3`;
"spots are WAAAAY better."** On any Picta / CS profile "upscaling off" means no AA at all; never leave Upscaling
disabled at boot without another AA. Harmless log lines there: Effects 11 "Failed to load ...
SMAAAreaTexDX10.dds / SMAASearchTex.dds" (Picta 1.1.2 ships `AA - Enable SMAA=false`). Residual specks: post-DLAA
sharpening (ReShade CAS 0.83 + Clarity) is the next lever. `SettingsUser.json` is shared by all CS / Bottled
profiles and is CRLF; an in-game toggle without "Save Settings" does not persist.
