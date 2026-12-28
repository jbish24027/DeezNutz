---
name: deeznutz-custom-work-repo
description: Custom-work git repo D:\1. MOD STUFF\authoria-repo -> private GitHub jbish24027/DeezNutz; where notes live now and the sync rules
metadata:
  node_type: memory
  type: project
  originSessionId: 8ab727a9-b9ce-4ed7-bfa3-f8f7d5cbbcee
  modified: 2026-12-13T14:50:15.697Z
---

Created 2026-10-22. Local `D:\1. MOD STUFF\authoria-repo`, remote private `https://github.com/jbish24027/DeezNutz` (branch main).

- `notes/` = the plan/install/diagnosis .md/.csv files MOVED out of the MO2 root (4 topic folders; map in `notes/MOVED-FROM-MO2-ROOT-20261022.csv`). New notes go here, not the MO2 root.
- `tools/` and `mods/` = COPIES of `_tools` and the `Authoria - …` / `houseCARL - Authoria - …` mod folders (~2.7 GB). MO2 untouched.
- Excluded: generated outputs, grass caches, NPC/3DNPC merges, BodySlide projects, Vanilla Bodyslides, SMP Hair Grafts, dlss-unlocked, menu videos, Reqtificator `app`/backups; files >50 MB; bin/obj/build/__pycache__/.pdb/.mohidden/.bak*.
- `.gitattributes: * -text` keeps CRLF byte-exact. Push big updates commit-by-commit (<~700 MB each).
- Auth: repo-local `credential.helper manager` (Git Credential Manager); user signed in once. No `gh` CLI installed.

**State 2026-12-13:** Follower Banter mod + full `_tools\follower-banter` (incl. `build`) and 47 authored mod folders created after 10-22 are pushed. Banter's two BSAs (1.9 GB, too big for GitHub) are in `D:\1. MOD STUFF\- ARR STUFF\follower-banter-bsa-20261213`. Same day, on the user's yes: full re-sync of every mod/tool folder already in the repo, plus IVBOS Character Voices, Expression Strength Global, `tools/eleonora-hjertesten` and the SMP Vanilla Coats meshes (3 GB) all pushed; repo `.git` now ~4.6 GB. Left out on purpose: `game-test-driver\results` (10 GB) and the built `Reqtificator\` app folder inside `Authoria - Reqtificator and Requiem Tweak` (a plain re-copy pulls it in; remove it). Bulky tool folders (coat-smp, cnf-convert, picta-astralite-baby, bf-baby-holders) were updated in place (robocopy /XL) plus new small script/text files only. robocopy /L flags nearly every folder, so only a real re-copy + `git status` shows true changes. To push big sets: batches of ~600 MB, one commit + push each; keep temp list files under `.git\` (Windows python cannot see `/tmp`).

**How to apply:** "sync the repo" = re-run robocopy with the same rules (/MAX:52428800), commit, push. AGENTS.md has a pointer line.
