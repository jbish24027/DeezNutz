---
name: authoria-machine-instability-14900k
description: "The PC hard-crashes repeatedly with kernel faults in the file I/O stack, zero-filling files - i9-14900K + 4x DDR5-6400; two Oct-2026 nvgpucomp64 game crashes carry impossible-for-software exception records; user declined BIOS/XMP steps - treat any perf measurement as suspect"
metadata: 
  node_type: memory
  type: project
  originSessionId: d6732ee6-3db0-4c52-9f0f-657f3b161dbb
  modified: 2026-10-12T10:46:04.783Z
---

**The machine is unstable and it has already destroyed data.** On 2026-08-31 16:23:44 a bugcheck zero-filled 28 files in the MO2 instance - NTFS kept the file sizes but every byte read back as `0x00`. Casualties included `plugins\data\rootbuilder\...\BuildData.json` (315,583 bytes, all NUL -> Root Builder threw `JSONDecodeError: Expecting value: line 1 column 1`), the profile's `plugingroups.txt` (rewritten by MO2 as a bare header), `SkyrimUpscaler.ini`, and ~20 mod config inis.

**Also Kernel-Power 41 (no minidump) on 2026-08-30 06:47:03 - a sixth hard crash.** 2026-09-01 check: GPU has 0 PCIe replays, no throttle reasons, no WHEA events; it runs PCIe **x8** Gen5 (M.2 lane sharing on the Dark Hero, not a fault).

**Five minidumps, every one in the file I/O stack:**

| Date | Bugcheck | Module | Process |
|---|---|---|---|
| Aug 12 | PAGE_FAULT_IN_NONPAGED_AREA (0x50) | `WdFilter.sys` | TiWorker.exe |
| Aug 13 | SYSTEM_SERVICE_EXCEPTION (0x3b) | `FLTMGR.SYS` | SkyrimSE.exe |
| Aug 16 | SYSTEM_SERVICE_EXCEPTION (0x3b) | `FLTMGR.SYS` | housecarl-mcp |
| Aug 18 | PAGE_FAULT_IN_NONPAGED_AREA (0x50) | `bfs.sys` | find.exe |
| Aug 31 | KMODE_EXCEPTION_NOT_HANDLED (0x1e) | `Ntfs.sys` | System |

Aug 31 bucket: `AV_R_Ntfs!NtfsLookupInFileRecord`. **The decisive detail is the two FLTMGR crashes: exception `C000001D` = STATUS_ILLEGAL_INSTRUCTION inside Microsoft-signed kernel code.** Signed Microsoft drivers do not contain illegal instructions - the CPU executed bytes that were not valid code. That is a memory/CPU integrity fault, not a driver bug.

**Hardware:** Intel Core i9-14900K (Raptor Lake, the degradation family) - 4 x 16GB DDR5-6400 Team Group UD5-6400 running at 6400 - ASUS ROG MAXIMUS Z790 DARK HERO, BIOS 1801 dated 2024-11-29 (microcode 0x12B; BIOS 2001 of 2025-05-19 carries 0x12F). Both Corsair MP700 SSDs report **Healthy** with no NTFS error-level events, so storage is NOT the cause.

Two compounding suspects: (1) 14900K silicon degradation from elevated voltage - BIOS is old and Intel shipped later microcode mitigations since; (2) 4 DIMMs of DDR5-6400 is well past the 14900K IMC's rating (5600 at 1 DIMM/channel, lower with 4 populated).

**Oct 2026 game crashes carry the same fingerprint.** Two SkyrimSE crashes in NVIDIA's shader compiler `nvgpucomp64.dll` (2026-10-08 Ivarstead exterior after a 15.9 s Lighting compile; 2026-10-11 Sev Cut cell load, DLSS 5/FG already off), both on the driver's own idle-priority compile thread during an all-core compile burst. Both exception records are impossible for correct hardware: the 10-08 one is a WRITE access violation on `test al, al` (register-only, cannot write memory); the 10-11 one has RIP two bytes INSIDE a real instruction (the return address of the preceding `call r8`) with an operand/fault-address mismatch. On-disk driver bytes confirm both. Everything software-side was cleared: all 3112 DXBC blobs hash+WARP valid; the 25 suspect blobs create cleanly on the RTX 5090; and (workflow wf_305c59f8, finished 2026-10-12) ALL 3112 blobs were mutated to defeat the driver cache and cold-compiled + drawn on the real GPU in one process with zero failures (161 s), the 247 Lighting mutants cycled hot for 60 s and the 18 largest drawn for 30 s each (~27 M draws) without a fault. Crash 3 (10-12 06:07, Bottled 1.0.11, fail-fast stack-cookie check in the same DLL, third distinct location, 2 s after a cell change) followed. NVIDIA DXCache file is preallocated not corrupt. The user then capped further crash work ([[crash-work-token-budget]]). Kernel WER buckets since 09-13: 14 distinct BlueScreen signatures + LiveKernelEvent 124 x6 (WHEA uncorrectable), 141, 117, 193; WHEA fatal firmware record 09-13. Scratch evidence: session e4556cce scratchpad `s10_blobs\` (hw_results.csv, dxbcscan), `s10_system\` (pe_rva_out.txt, wer buckets, whea parse).

**User position 2026-10-12: declined the BIOS/XMP steps ("this build was made by very smart people - i am not confident in my ability to do that") and asked for anything doable on my side.** Done: Bottled 1.0.11 + Compiler Threads 30->16 / Background 8->4 (smaller burst) - see [[picta-lane-profile-and-shipped-rebuild-20260930]]. Offered, not done (system settings are theirs): power plan Maximum processor state 100->99 as a no-BIOS diagnostic (disables turbo, big fps cost, reversible: `powercfg -setacvalueindex SCHEME_CURRENT SUB_PROCESSOR PROCTHROTTLEMAX 99` + `powercfg -setactive SCHEME_CURRENT`; current plan Balanced at 100), NVIDIA 616.56 -> 617.42 WHQL.

**Recommended hardware order, still NOT done as of 2026-10-12:** XMP/EXPO off -> JEDEC 4800 (cheap decisive test) -> BIOS 2001+ with Intel Default Settings -> MemTest86 -> `chkdsk C: /scan`. Offer to write the steps one key at a time or hand them to whoever built the PC; never push.

**How to apply this:**
- **Any framerate or performance number measured on this box is suspect** until it is stable ([[cs-puredark-dlss-upscaling-wrong-size]]).
- **Any crash during a shader-compile burst is hardware-first**: check the exception record against on-disk bytes (mid-instruction RIP, write-AV on a non-memory instruction) before hunting a shader. Keep compile concurrency low (Bottled Advanced block) and the fps logger running (it dies on reboot).
- **Back up before every write.** The `_backups\2026-08-31 - Upscaler Build13 Hotfix1 pre-Hotfix2\` copies are the only reason the upscaler ini was recoverable.
- **A JSON/ini error that reads like corruption may be all-NUL, not malformed.** Check with `open(p,'rb').read().count(b'\x00') == len(d)` before assuming an edit caused it. Zero-byte files are a separate case and a size-0 filter will miss the all-NUL ones.
- MO2 profile files (`modlist.txt`, `loadorder.txt`, `archives.txt`, `lockedorder.txt`, `initweaks.ini`, `plugingroups.txt`) are all rewritten together in the same second - matching mtimes across them means MO2 wrote them, not me.
**Crash 4 (2026-10-13 17:31):** same nvgpucomp64.dll 0xC0000409 fail-fast, offset 0x59ddb9 (fourth distinct spot),
driver 32.0.16.1742, on confirming a new character in RaceMenu (big first-use shader burst). No crash-*.log. Dump
SkyrimSE.exe.33780.dmp kept, not analysed (token cap). Unrelated to that day's Holidays lantern patch.
**Crashes 2026-10-25 04:39 (0x3b, c0000005) and ~05:28 (0x1e, c0000005), same family as Aug.** The 05:28 one came ~2 min after my OmniVoice+Whisper GPU job (IVBOS samples) finished, while copying files; user: "you crashed my computer again". Minidumps need admin (cdb access denied). All 88 files I wrote checked: none zero-filled. Rule from now on: heavy GPU/CPU jobs run in small batches at low priority with fsync'd outputs, and only after the user OKs it.
