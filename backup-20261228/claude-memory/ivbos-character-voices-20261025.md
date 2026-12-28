---
name: ivbos-character-voices-20261025
description: "IVBOS re-voice project 10-25 - notes voiced by their writer/sender, everything else Eleonora; VBoS 2.3.0 installed; stage 1 samples made, waiting on user listen"
metadata:
  node_type: memory
  type: project
  originSessionId: fc48502c-16b0-4b22-b0bd-ca2814e667af
  modified: 2026-10-25T09:53:08.739Z
---

2026-10-25. **User rule (HARD): notes/letters are voiced by their writer/sender; anything else is voiced by Eleonora** (replaces the IVBOS Vampira narrator). Keep IVBOS NPC-voice files where the writer already has the right voice.

Plan + full state: `D:\1. MOD STUFF\authoria-repo\notes\characters-and-voice\IVBOS-CHARACTER-VOICES-PLAN-20261025.md`. Tools: `C:\1. AUTHORIA\_tools\ivbos-voices` (book_gen.py = OmniVoice + Whisper QA per chunk). Samples: `Notes and Files\IVBOS SAMPLES`.

- VBoS Part 1 updated to 2.3.0 (user ScrollSpeed=51.5 kept); backup `_backups\2026-10-25 - VBoS 2.2.7 pre-2.3.0`.
- Output design: loose .xwm at the IVBOS paths (`sound\fx\voicedbooksofskyrim\<name>.xwm`) in a new mod above `IVBOS - Mod Patches`; no plugin.
- 1,284 narrator books (~3.06 M chars); ~160 of 175 Kaidan entries are written by Kaidan. Beyond Reach skipped (not installed).
- Kaidan take 1 "a little flat" -> OmniVoice copies the ref clip mood; take 2 uses 6 mood refs (`_tools\ivbos-voices\kai_mood_refs`), one per note. **VERDICT 10-25: user says take 2 (with feeling) is "much better" -> use per-note mood refs for Kaidan in the full run.** Other samples' verdict still owed.
- 10-25 "build it": sorting, voices, jobs and xwm packer DONE (see plan note section "Full build prep"). 1,081 books, ~80 h GPU gentle. Writers part (269 notes) generated + INSTALLED in all 9 profiles above IVBOS - Mod Patches as mod "Authoria - IVBOS Character Voices"; in-game listen owed. Eleonora part (812 books, ~75 h) = nightly runs, not started.
- **10-30: Eleonora run FINISHED, all 812 books packed + installed; mod now 1,081 xwm, all win over IVBOS (asset_status). Gentle rests shortened 10-30 at user request ("go faster"): BATCH 10, REST_CHUNK 0.2, REST_BATCH 45, still BELOW_NORMAL. bsa_x deleted. In-game listen owed.**

Related: [[omnivoice-eleonora-test-20261018]], [[batch-install-20260930-batch3]], [[usage-and-cost-rules]].
