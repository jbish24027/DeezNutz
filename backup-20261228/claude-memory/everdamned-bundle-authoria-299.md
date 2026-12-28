---
name: everdamned-bundle-authoria-299
description: "2026-09-25: Everdamned share bundle for a friend on PUBLIC Authoria 2.9.9 - one MO2 zip of the user's AS-BUILT patches (live ESP + SAN distr ini + Vitae bar meter.swf, byte-identical) + guide, in D:\\1. MOD STUFF\\1. SKYRIM FILES\\authoria own mods and patches\\Everdamned for Authoria 2.9.9; guide artifact EkGRVYxgSqvSGsKZWWe2jm"
metadata:
  node_type: memory
  type: project
  originSessionId: bf3c79ed-44eb-4283-94f2-f8f013bdf4a6
  modified: 2026-09-25T20:58:29.620Z
---

Built 2026-09-25 when the user asked to "bundle up our everdamned patches and make a guide for dummies who
dont use AI to add it to authoria" (for a friend). User chose: audience = public Authoria 2.9.9 players;
approved downloading the 2.9.9 .wabbajack (3.06 GB) to check fit (recycled afterwards).

**Deliverable (final, v2):** `D:\1. MOD STUFF\1. SKYRIM FILES\authoria own mods and patches\Everdamned for
Authoria 2.9.9\Authoria - Patch - Everdamned - Requiem.zip` (MO2-installable) + a loose copy of the guide.
The zip holds, byte-identical to the live files: `Authoria - Patch - Everdamned - Requiem.esp` (md5 cf86f62a),
`SunAffectsNPCVampires_DISTR.ini` (7f6f175d), `Interface\exported\Widgets\Everdamned\meter.swf` (1072adaa, the
Vel'dun chargemeter swap), plus `Everdamned for Authoria - Guide.html`. The patch mod goes below Everdamned, so
its meter.swf wins; the guide's manual copy step was removed. Guide artifact:
https://claude.ai/artifact/EkGRVYxgSqvSGsKZWWe2jm (v2; shared "anyone with the link" as of v2).

**v1 was rejected** ([[ship-built-patches-as-is]]): it added a Potion of Blood record + a Survival Mode master
to guard against 2.9.9's unreadable food mod (Requiem - Foods And Ingestibles Matter, loads after
Everdamned) and dropped the SAN ini. That risk still exists on 2.9.9 and was told to the user once.

**2.9.9 facts the guide relies on:** one profile `Authoria - Requiem Reforged`; Sacrilege, Manbeast, Sun
Affects NPC Vampires and Actor Value Generator removed; Lexicon SKSE 0.1.4.3 ships, so the guide pins AVG
**2.2.9.4** (AVG 2.3.x needs a newer Lexicon); same SkyrimSE.exe as the user's build. Slots: Everdamned's 3
plugins after `YASTM_InigoPatch.esp` (before Devotion.esp), patch after `Authoria - Master Patch - MGEF
Merge.esp`; mods go to the END of separator `Gameplay - Vampire and Werewolf Overhaul` so ED's 4 scripts beat
RCS, RCS PatchHub, `Requiem - Race Compatability SKSE Patch` and Vampire Feeding Tweaks; AVG to `Essential -
Utilities`. Tools per Authoria's Tool Running Guide: Pandora (tick Everdamned), Reqtificator, NPC Plugin
Chooser 2, Synthesis. Every readable 2.9.9 plugin touching the patch's records is identical to the user's
build; 95 plugins unreadable; 179 known full plugins, so ED's one full slot very likely fits.

**How to apply:** on an Everdamned or patch update, re-pack from the live folders the same way and re-check
against the newest public .wabbajack ([[public-authoria-wabbajack-inspection]]). The Vitae bar swf is
Nithog's (Vel'dun UI) art - fine for friends, needs Nithog's OK before any Nexus upload. Related:
[[everdamned-install-plan]], [[everdamned-vitae-bar-skin]], [[avg-alias-scoped-per-plugin]],
[[friend-cs-build-exports]].
