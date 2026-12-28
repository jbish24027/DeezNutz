---
name: eleonora-public-fomod-20261024
description: Public Eleonora FOMOD (base game + DLC + 16 CC) built 10-24 for DBReV + DBVO2-legacy + PC Head Tracking; user has repost permission; where it is and the choices made
metadata:
  node_type: memory
  type: project
  originSessionId: 5c20432c-7996-4395-ab66-ecf363fcdef0
  modified: 2026-10-24T19:13:36.504Z
---

2026-10-24. User has permission from FibonacciSequin to repost Eleonora. Built (NOT published, NOT test-installed in MO2):
`C:\1. AUTHORIA\_staging\eleonora-fomod-20261024\Eleonora - Base Game and Official Content.7z` (274 MB, 18,073 files) + unpacked folder beside it.

**User's choices:** DBVO2 half = DBVO LEGACY format (voice id elnordvoice; DBVO2 2.0.2.2's native format names files by a text hash made by a Discord-only tool, not reproduced); Luna name lines left out; OmniVoice extras (228 variants + HearthFires logs line) = optional unticked, no extra disclosure needed ("the mod itself is AI-cloned").

**Installer:** step 1 framework (DBReV pre-ticked if DBReV.esp active, DBVO2 if DBVO.esp active; at least one); step 2 base game (required) + 16 CC options each pre-ticked when its plugin is active (old Eleonora pattern: Optional -> Recommended on fileDependency Active) + extras; step 3 PCHT (voice + renamed ESL `Eleonora - PC Head Tracking All Clips.esp`, or voice only). Files installed via conditionalFileInstalls on flags.
**Sources:** DBReV files from `mods\Eleonora DBReV` (byte-verified); DBVO = original 1.4.2 rar main-game + AE names ∪ coverage.csv legacy sources, from the live legacy pack folder; + DBVO Fix - Skyrim Vanilla Game / Dawnguard DLC esps. USSEP added 10-24 as auto-detected option (user asked); Saints & Seducers EC not included. Build script: session 5c20432c scratchpad `build_fomod.py` (needs \\?\ long paths), `verify.py`.

Related: [[omnivoice-eleonora-test-20261018]], [[dbrev-pack-maker-migration-20261017]], [[pc-head-tracking-eleonora-5-file-cap]].

**10-24 later - FULL PACK (user: include all my added mod lines):** now `C:. AUTHORIA\_staging\eleonora-fomod-20261024\Eleonora - Player Voice.7z` (1.99 GB, 107,527 files). Adds 203 mod options (234 plugins, 47,632 DBReV lines incl. 228 added after 10-18; DBVO side 46,965 legacy files + 549 renamed from DBReV) on 5 alphabetical pages, each pre-ticked when ANY of its plugins is active; 24 mod DBVO Fix plugins install only for DBVO when all their masters are active (no missing-master CTD). Left out: Authoria's own 4 plugins (Follower Banter, Carry Me, Kaidan Holds Baby, Basic Wenches OStim), 82 Luna name lines (incl. 4 bare "Luna." lines). Archive folders shortened (DBReV/m/M001...) - longest path 236. Plan script `plan_mods.py` -> mods_plan.json. Old 'Base Game and Official Content' folder + .7z still in staging (my delete was blocked) - superseded.

**Final archive MOVED 10-24 to** D:/1. MOD STUFF/1. SKYRIM FILES/- 1 TOOLS/Eleonora - Player Voice.7z (tested OK). It is for the user to POST TO NEXUS, not to install themselves - never suggest a personal test install of it.

**Nexus kit 10-24:** D:/1. MOD STUFF/1. SKYRIM FILES/- 1 TOOLS/Eleonora - Nexus page/ (how-to, summary, BBCode description, requirements CSV with notes, eleonora.jpg = user screenshot with dialogue UI removed). FOMOD author = "Jbish - stewarding FibonacciSequin's work" (user wording; NOT "repackaged"), FOMOD image = eleonora.jpg. Credits: Fibbi, houseCARL, OmniVoice. Requirements all marked optional via notes. Off-Nexus: Beeing Female NG, SoS NG (LoversLab), Kaidan Meeko Patch V2 (no page).

**Requirements DONE 10-24 (session 7853352d):** legacy mode, 184 Nexus + 2 LoversLab off-site (BF NG files/46328, SoS AE-NG files/46580), all with "Optional - ..." notes; verified 186 rows after reload. Not linkable: hidden 141689 (original Eleonora pack), 154706 (Animated Carriages), 18330 (IWE); deleted 19281, 194339. Kaidan Meeko Patch V2 has no page. Method that worked: Chrome extension + in-page script driving the Headless UI combobox (needs full pointer-event sequence to select an option; match option by name + author OR uploader).

**Published 10-24 as Nexus mod 196631** ("Eleonora Voice Suite"). Edit page: https://www.nexusmods.com/games/skyrimspecialedition/mods/196631/edit/requirements . Use Claude in Chrome (user is signed in to Nexus there). The built-in browser fails Nexus's human check, so don't use it. In session 88261ae0 the Chrome extension showed 0 connected browsers even though the user was signed in correctly. Don't tell them to re-check their account. Retry once in a fresh session.
