---
name: gentle-mode-voice-runs
description: "HARD user rule 10-25 - every voice generation run (OmniVoice/Whisper, any GPU-heavy job) uses gentle mode and needs the user's OK first"
metadata:
  node_type: memory
  type: feedback
  originSessionId: fc48502c-16b0-4b22-b0bd-ca2814e667af
  modified: 2026-10-25T09:33:32.911Z
---

**Rule:** any voice run (OmniVoice, Whisper QA, or similar GPU/CPU-heavy job) uses gentle mode: small batches, low process priority, rests between batches, each output flushed to disk right away. **Ask the user before every run** - no run starts on an earlier approval.

**Why:** 2026-10-25 the PC bugchecked ~2 min after my IVBOS sample job (OmniVoice + Whisper on the 5090); user: "you crashed my computer again". The machine is unstable under heavy load ([[authoria-machine-instability-14900k]]).

**How to apply:** `C:\1. AUTHORIA\_tools\ivbos-voices\book_gen.py` has gentle mode built in (defaults on). Give the batch size and expected run time when asking. Related: [[ivbos-character-voices-20261025]].
