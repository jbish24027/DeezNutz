---
name: main-menu-music-stack
description: "The main menu song is an exe-hardcoded .xwm path (a .wav there is inert) that Main Menu Video's audio track silently suppresses — plus the Authoria install state as of 2026-08-22"
metadata: 
  node_type: memory
  type: project
  originSessionId: d0f3d0d2-513f-45ab-bcee-7e2f41994147
  modified: 2026-08-22T09:23:45.253Z
---

Playing since 2026-08-22: **Skyrim Lofi - Main Menu Replacer** (Nexus 38968), enabled in all 4 profiles. "Main Menu Music - Touch the Sky" (Nexus 62320) is installed but DISABLED — it was the wrong song, an orchestral Jeremy Soule homage, not the lofi track the user wanted. Full ledger with revert steps and encoding rules: `MODS-ADDED-20260822-MAIN-MENU-MUSIC.md`. Test pending; the user runs their own sessions, see [[never-launch-mo2-or-game]].

Two facts, both proven the hard way over three failed rounds:

1. **The path is hardcoded in SkyrimSE.exe as `\Data\Music\Special\MUS_MainTheme.xwm` — `.xwm` only.** No MUSC/MUST record is involved, so nothing can re-route it, and **a `mus_maintheme.wav` at that path is completely inert.** Two wavs in this build (inside "Authoria - UI Positioning" and "Peaceful Nerevar Rising") never played a note. Grep the exe for the string rather than trusting mod-page folklore about wav-vs-xwm precedence — an earlier version of this memory asserted "wav beats xwm" and that was flatly wrong.
2. **Main Menu Video (po3) suppresses the menu music whenever the video has an audio track**, via `if (Manager::GetSingleton()->IsPlayingVideoAudio()) return true;`. `bPlayAudio = false` is NOT a dependable off switch. The fix is a video with **no audio stream at all**: mod "Authoria - Main Menu Video - No Audio Track" holds an `ffmpeg -an -c:v copy` clone at higher priority, same filename so the plugin still counts 1 video. Verified from the plugin's log by frame count (4355 = the silent copy, 4356 = the original).

Encoding: legal xWMA here is 48 kbps/blockAlign 1008 (vanilla and the lofi mod) or 192 kbps/blockAlign 8192 (UHDAP). `xWMAEncode.exe` and `ffmpeg.exe` both live under `mods\Creation Kit Platform Extended for Skyrim\Root\Tools\LipGen\LipGenerator\`. Don't chase encoding as a cause without testing it — a suspect Nexus file re-encoded byte-identically with Bethesda's own tool, killing that theory in one command. `UHDAP - MusicHQ.bsa` carries the vanilla track and loses only because BSAs lose to loose files; it surfaced only by parsing the name tables of all 567 BSAs, which a plain file search never touches.

**Why:** Three test cycles were burned because two independent invisible layers stacked, and because the mod the user first handed over was not the song they had in mind.

**How to apply:** For any menu-music swap, do all of it in one pass — confirm the file is `.xwm`, strip the video's audio, check BSAs. And **confirm the actual track before installing**: decode the archive's audio to an mp3 and have the user listen, rather than trusting the mod title. That one step would have caught the wrong-song problem on day one. Related: [[reports-for-a-person-not-a-spec]].
