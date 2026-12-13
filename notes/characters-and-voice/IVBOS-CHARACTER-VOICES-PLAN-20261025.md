# IVBOS character voices — plan (2026-10-25)

Goal: books and notes written by a character are read in **that character's own voice** (Kaidan's notes by Kaidan, etc.).
Everything else keeps a narrator.

## What is already true (checked 10-25)

- **Already installed since 2026-09-30, enabled in all six profiles:** `Voiced Books of Skyrim` (2.2.7),
  `IVBOS - Immersively Voiced Books of Skyrim` (1.2, Female Narrator Vampira + NPC Voices),
  `IVBOS - Mod Patches` (1.1: 3DNPC, Quest, DAc0da, Vigilant, Glenmoril, Unslaad, Follower). Ledger:
  `notes/installs-and-updates/MODS-ADDED-20260930-BATCH3-WWM-IVBOS-BOTTLED104.md`.
- The IVBOS main and patches archives in Downloads are the **same versions** already installed. Nothing to update there.
- **Voiced Books of Skyrim Part 1 2.3.0 is a real update:** the DLL, its subtitle ini and the 3 scripts changed.
  The esp, the books ini and the .seq are identical. Audio (Part 2) is not in this download and stays as is.
- The Topic Files + Tutorial are the **text of every voiced book** and the author's recipe for making a new voice pack.
  They are what makes this project possible.
- **Today Kaidan's notes are read by the Vampira narrator** (IVBOS only uses vanilla voices for NPCs; it lists
  "Kaidan IF AIO (Not Kaidan Revoiced)"). Only a few Kaidan-mod letters (dossier, Mei letter, Addy letters) use a
  vanilla NPC voice, because someone else wrote them.

## How the swap works (no plugin needed)

VBoS links each book (FormID) to one sound path, e.g. `sound\fx\voicedbooksofskyrim\kaigiftkawk3.xwm`.
IVBOS ships those files inside BSAs. A new mod with **loose files at the same paths**, placed above
`IVBOS - Mod Patches` in MO2, wins over the BSA. No esp, no load order change, no new plugin slot.

New mod: `Authoria - IVBOS Character Voices` (loose `.xwm`), above `IVBOS - Mod Patches`.

## Kaidan (phase 1)

- 175 Kaidan-mod entries in the Follower patch. About **160 are written by Kaidan himself** (signed "Ka'dn", or his
  diary-style gift notes: KaiGift*, KaiKawk*, KaiDaedric*, KaiThane*, KaiErik*, KaiUlfric*, KaiAOM*, KaiBryn*,
  KaiAddy* crumpled notes, KaiJournal, KaiHMLetter, KaiYngvild, KaiForelhost, ...).
- Stay with the narrator: the poems and books he carries (Byron 1–4, Poe, Ghost Stories, Lusty Argonian, Kagouti
  mating habits, gem recipe), Oren's journal and note, the wanted poster, and letters already in a vanilla NPC voice.
- About **110,000 characters ≈ 2 hours of audio**.
- Voice source: Kaidan's own recorded lines in `mods\Immersive Kaidan AIO - rerun\Sound\Voice\...\KaiVoice` and
  `0kaidan.esp\kaivoice` (thousands of clips) → pick 3 clean clips as the clone reference.
- Generator: **OmniVoice, already installed at `D:\OmniVoice`** (local, free, the same tool that did the Eleonora lines).
  Not ElevenLabs, so no credit cost.
- Long notes are split into sentences, generated, then joined; language pinned to English; auto-QA (Whisper word
  check + rising-ending check) re-rolls bad pieces. Then 44.1 kHz mono → xWMAEncode → `.xwm`.
- **User listens to a sample of ~10 notes before the full run.**

## Other characters (phase 2, same method)

Follower patch entries by plugin: Khajiit Will Follow 52, Miraak 46+9, Val Serano 35, Ashe 24, Inigo 16,
Remiel 13, Auri 9, Xelzaz 6, Thogra 3, Lucien 2, Serana 1 (+ FDE ones that already use vanilla voices).
Each needs the same author check as Kaidan (only notes **they wrote** change voice).
Quest-mod authors with custom voices (Vigilant, Glenmoril, Unslaad, 3DNPC) are a possible phase 3.

## USER DECISION 10-25

**Notes and letters are voiced by their writer/sender. Everything else is voiced by Eleonora** (replaces Vampira).
- Writer has a custom voice (Kaidan, Inigo, Vigilant cast, ...) → clone from that character's own lines.
- Writer uses a vanilla voice type and IVBOS already voiced it (NPC Voices BSAs) → keep IVBOS's file.
- Writer uses a vanilla voice type but IVBOS gave it to the narrator → clone that voice type.
- No known writer (books, spell tomes, unsigned notes, dead/historical authors) → Eleonora.
- Narrator text left to do (topic files, 10-25 count): 1,284 books, ~3.06 M characters. Beyond Reach (58) skipped, not installed.

## Stage 1 DONE 10-25 (waiting on the user's listen)

- **VBoS Part 1 updated 2.2.7 -> 2.3.0** (MO2 + game closed): DLL/pdb, 3 pex + 3 psc, 12 translations, subtitle ini.
  User's `ScrollSpeed=51.5` kept (stock is 12.5). meta.ini updated. Backup: `C:\1. AUTHORIA\_backups\2026-10-25 - VBoS 2.2.7 pre-2.3.0`.
- **Samples:** `C:\1. AUTHORIA\Notes and Files\IVBOS SAMPLES\` — `1 - KAIDAN` (10 notes), `2 - ELEONORA` (5 books), `QA-LOG.txt`.
  All chunks Whisper WER <= 0.10 except two book titles (names misheard: Fjori, Hircine).
- Kaidan reference = `0kaidan.esp\kaivoice\K03_AThal01_00061240_3.fuz` (calm story line, 7 s); 8 refs + Whisper transcripts kept.
  Eleonora reference = `_staging\omnivoice-test-20261017\reference\eleonora-ref1`.
- Tools in `C:\1. AUTHORIA\_tools\ivbos-voices` (+ `kai_refs\`, `topic-files\`, `jobs.tsv`): `book_gen.py` (topic text -> clean ->
  ~220-char chunks, pauses 0.35 s / 0.8 s at `----`, 4 seeds per chunk, best WER kept, peak-normalised 24 kHz wav),
  `kai_refs.py`, `transcribe.py`. Cleaning: "Ka'dn" -> Kaidan, ALL-CAPS words -> Capitalised, & -> and.
- Encoders: `mods\Creation Kit Platform Extended for Skyrim\Root\Tools\LipGen\LipGenerator\ffmpeg.exe` + `xWMAEncode.exe`.
- Not done yet: xwm conversion (44.1 kHz mono) and the output mod. Speed: 12 min of audio (15 files, with QA) took only a few minutes, so the full ~60 h job is roughly a long evening, not days.
  Run with `HF_HOME=D:\OmniVoice\.hf` and `D:\OmniVoice\.venv\Scripts\python.exe`.

## Kaidan take 2 — "with feeling" (10-25)

User: first Kaidan set "a little flat emotionally". Cause: OmniVoice has no emotion control; it copies the reference clip's
delivery, and take 1 used a calm story line. Fix: 6 mood refs in `_tools\ivbos-voices\kai_mood_refs\` (`MOODS.tsv`: tender,
flustered, frustrated, angry, grateful, worried; picked by pitch/loudness spread from `kai_expressive.csv`, text from the INFO
records). Each note gets one mood (`jobs_kai_mood.tsv`). Written outbursts ("FUCK...", "SHIT...") -> `[sigh] FUCK!`.
Ran in gentle mode, no crash; all WER <= 0.08. Output `Notes and Files\IVBOS SAMPLES\3 - KAIDAN WITH FEELING`. Verdict owed.
For the full run every Kaidan note needs a mood tag (I assign it from the text).

## Narrator (earlier question, now answered above)

IVBOS treats the narrator as **the player reading**, so it matches the player voice. The player voice here is
Eleonora, but the narrator is Vampira. Options: keep Vampira, or regenerate the narrator in Eleonora's voice.
Eleonora narrator = ~3 million characters (~60 hours of audio) — many hours of local GPU time, but no credit cost.
Could be done in stages (patched mods first, vanilla books later).

## Integration rules (AGENTS.md)

- **Eleonora / DBReV:** only applies if Eleonora becomes the narrator (above). Audio-only mod otherwise.
- **HIMBO / UBE, Requiem, Seasons:** not applicable — no armor, NPC, item, spell or world records are added.

## Steps

1. Update VBoS Part 1 to 2.3.0 (MO2 + game closed; back up the 9 changed files first).
2. Build the Kaidan author list (file) and make a 10-note sample → user listens.
3. Full Kaidan run → `Authoria - IVBOS Character Voices` mod, placed above `IVBOS - Mod Patches`, all profiles.
4. User tests in game (open a gift note from Kaidan).
5. Phase 2 characters, one at a time, same check.


## 25 Oct - Kaidan verdict
User: Kaidan take 2 (6 mood refs, one per note) is "much better" than take 1. Full run uses per-note mood refs for Kaidan. Other sample verdicts still owed. Full run waits for the go-ahead (gentle mode).

## Full build prep DONE 10-25 (user: "build it") — generation run NOT started, waiting on OK

Tool dir `C:\1. AUTHORIA\_tools\ivbos-voices`, pipeline in order:
1. `build_master.py` -> `master.tsv`: 1,228 topic books; **1,081 active** (132 skipped: plugins off in every profile;
   15 have no ini line). PARTn merged unless the ini voices each part (Brief History 1-4); aliases for 2 topic typos.
2. `auto_sort.py` -> `sort.tsv` / `review.tsv`: 162 Kaidan-own, 13 Kaidan-carried, 130 long vanilla books, 6 tomes, 770 read by me.
3. `writers.tsv`: my per-book writer calls (103 books). Rule: a letter/note/journal by a named NPC -> that NPC;
   lore books, ESO/Daggerfall fiction, player journals, contracts, "It's a contract..." summaries -> Eleonora.
4. Voices: NPC records -> VoiceType -> clips (`voice_assets.jsonl`, `bsa_x\` extracted from 3DNPC/UHDAP/stock/Lucien/Xelzaz/Val
   BSAs; delete `bsa_x` after the build). `pick_refs.py` ranks clips by expressiveness, **never AI-made lines**
   (Follower Banter, town criers), original-actor (Skyrim.esm) clips for generic types. Texts from INFO records -> `refs_text.tsv`.
5. `build_jobs.py` -> `jobs_full.tsv` + `jobs_full_voices.tsv` + `texts\*.txt` + `voice_map.tsv`. 33 writers voiced;
   33 named writers fall back to Eleonora (no NPC/voice found, corpse/skeleton voices, Langley has no files, and the six
   3DNPC writers on the shared `3DNPCVoice` type: Larsdon, Olfrim, Skrag, Eldritch, Deneris, Gren).
   Kaidan moods by keyword: flustered 74, grateful 33, angry 28, worried 20, tender 7.
6. `book_gen.py <jobs> <out> [max books]` gentle mode: rest 120 s every 5 books or 300 s of audio; `STOP` file in out dir stops cleanly; resumes.
7. `pack_xwm.py <wav dir> <staging mod> <ffmpeg> <xWMAEncode>` tested OK (44.1 kHz mono wmav2).
Size: 2.77 M chars ~ **47 h audio, ~80 h GPU in gentle mode**. Writers part (Kaidan + 33 writers) ~4.5 h; Eleonora ~75 h.

## Writers part INSTALLED 10-25
- Run: `jobs_writers.tsv` (269 = 162 Kaidan + 107 other writers), gentle mode, no crash, ~3 h. QA flags = dates/names only.
  wavs `_staging\ivbos-voices-wav\out`, QA `_staging\ivbos-voices-wav\QA-LOG.txt`.
- `pack_xwm.py` -> 269 xwm, 60 MB. `install_mod.py` copied to `mods\Authoria - IVBOS Character Voices` (meta.ini, no plugin)
  and inserted it directly above `IVBOS - Mod Patches` in all 9 profiles (backups `modlist.txt.bak-ivbos-voices-20261025`).
  Verified: 1 line per profile, only diff line; houseCARL asset_status: all 269 paths now won loose by the new mod.
- NEXT: Eleonora part `jobs_eleonora.tsv` (812 books, ~75 h gentle) in nightly runs, same out dir (resumes); then
  re-run pack_xwm.py + install_mod.py (adds files only; modlists already done).

## Eleonora run log
- 10-25 run 1: 67 books, then stopped 14:27 (not a PC crash): a >30 s chunk made Whisper refuse (long-form needs
  return_timestamps). Fixed in book_gen.py. 67 converted + added to the installed mod (336 xwm total) on 10-29.
- 10-29 run 2 started (resumes; skips finished books).

## 2026-10-30 - DONE
Eleonora run finished (812/812). pack_xwm + install_mod added 745 xwm; mod holds 1,081 xwm, all winning (houseCARL asset_status). Rests shortened at user request. bsa_x deleted. In-game listen owed.
