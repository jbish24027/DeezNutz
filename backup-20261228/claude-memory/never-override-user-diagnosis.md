---
name: never-override-user-diagnosis
description: "User directive (2026-08-16) - when the user says what the problem is, that IS the working hypothesis; never replace it with my own theory until theirs is PROVEN false by evidence they can see"
metadata: 
  node_type: memory
  type: feedback
  modified: 2026-08-16T13:27:45.861Z
  originSessionId: e3fa08c0-6a6e-4a8e-899c-0159abbcae64
---

**The rule, in the user's words (2026-08-16):** "NEVER override what I'm telling you is the problem until we've proven my idea is false."

**Why:** I did the opposite over the weekend of 2026-08-15/16. The user told me what the problem was. I chased my own theories instead. It cost their whole weekend and hundreds of dollars of tokens. They are incredibly upset and said "i never want it to happen again". This is a hard rule, not a preference. It sits next to [[never-override-explicit-choices]] - that one covers decisions, this one covers diagnoses.

**What "proven false" means.** Only one thing counts: a specific test whose result the user can see (a measurement, an A/B toggle, a file diff, a screenshot, a log line). These do NOT count: my inference, "the shader can't do that", "unlikely", "the config looks like a pass-through", "the code path is clean". If I have not run a test that would have come out differently were the user right, their idea is still alive and it is still first in line.

**How to apply - every investigation round:**
1. When the user says "the problem is X", write X down as THE working hypothesis. Repeat it back in one line so we agree what X is.
2. Round 1 tests X. Directly. Not "my theory first, then X". Not "also X". X first.
3. Name the test before running it: "if X is right we see A; if X is wrong we see B." Then run it and report A or B with the evidence.
4. If I think X is wrong, say so ONCE in one sentence. Then test X anyway. Their word beats my model of the pipeline.
5. Only after X is disproven by evidence, and I have shown that evidence, may I propose a different cause. Present it as a candidate. Ask if they agree before spending rounds on it.
6. If X is confirmed, fix X. Do not widen into other theories.
7. Keep a visible ledger in the reply each round: `user's stated cause: ___ | status: untested / testing / confirmed / disproven by ___`.

**Red flags that mean I am doing it again - stop and reset to X:**
- I am on round 2+ of MY theory and X is still marked untested.
- I have written "reverted", "theory wrong", or "killed by evidence" about my own idea more than once in the same hunt (this weekend: three rounds on a hue-rotation model that measurement later showed was never happening, two rounds on a deathbell value theory that was wrong, three RaceMenu-light theories killed, a shadowcasting patch failed and reverted - see [[cs-flora-color-investigation]], [[racemenu-light-still-unsolved]], [[shadowcasting-lights-patch]]).
- I am explaining why X "can't" be the cause instead of showing a result that says it isn't.
- The user has repeated X. A repeat means I did not test it. Test it now.

**Cheapest test first.** The user's screenshots, saves, and logs are files on disk. Measuring them settles in one command what a whole round of my theory only guesses at ([[cs-flora-color-investigation]] learned this the expensive way). When X can be checked from a file, check the file before proposing anything.

**Also:** if I recall a memory that says a theory was "killed", that applies to MY theories. It never retires the user's stated cause. Their cause is only retired by the evidence bar above.
