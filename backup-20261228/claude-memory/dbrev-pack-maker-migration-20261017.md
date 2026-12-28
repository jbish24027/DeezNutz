---
name: dbrev-pack-maker-migration-20261017
description: DBReV Voice Pack Maker 1.7.10 installed 10-17; Legacy Migration of the Eleonora pack - what the numbers mean, where the app and pack now live, OmniVoice is bundled
metadata:
  type: project
---

**State on 2026-10-17.** The user installed DBReV Voice Pack Maker 1.7.10 (Nexus 184169, by the DBReV author) and ran
its Legacy Migration on the Eleonora pack. Two things moved that day, both by the user:
- The pack mod folder `Eleonora Female Nord Dbvo Pack With Patches` was moved OUT of `mods\` into
  `C:\Users\User\Downloads\` (PICTA backup 03:46 still listed it; by 12:30 it was gone from mods and from PICTA's
  modlist/plugins/loadorder - MO2 pruned its 25 `DBVO Fix - *.esp` + `Eleonora - Ashe.esp`). The other 7 profiles still
  list it. It is the ONLY copy holding the August 2026 additions (52,968 fuz; the D: rar is the 1.4.2 original).
  PICTA plays with no player voice pack until a pack is back in.
- The tools folder `- 1 TOOLS\z. DBVO crap` was renamed to `- DBVO crap` AFTER the app was installed inside it
  (`- DBReV\DBVReV\DBReV Voice Pack Maker.exe`). Registry InstallLocation, the Start Menu shortcut and the app's
  `general_settings.json` sessions_dir still say `z.` -> rename back or relaunch from the exe and reset the sessions dir.

**How the migration page works (help_migration.md):** it matches legacy fuz FILENAMES against the text of the plugins
you add with "(+) Add plugin(s) or reference text file(s)"; it parses esp/esm/esl itself (SSEEdit DBReV_Export.pas txt
is the fallback). Output = DBReV pack `<pluginID>/dbrev_line_<formID>.fuz` keyed by defining plugin + FormID, no fuz
regenerated. Converted packs reopen in the editor to generate missing lines. The app knows the MO2 instance
(`general_settings.json` mo2_instances = C:\1. AUTHORIA, profile PICTA).

**Reading the status line:** "Matched 46,749/52,968" = fuz files mapped (52,968 = the pack's fuz count);
"Unmatched 6,219" = fuz files no loaded plugin explains (my census: 6,226 orphans = mods not installed + old text
variants + tagged/untagged twins - harmless, they simply do not carry over); "3,453 Missing FUZ" = loaded-plugin lines
with no fuz. The user had loaded 326 plugins = roughly the live PICTA order (my 08-30 snapshot: 333 plugins carry
player lines) MINUS the 26 fix plugins now sitting in the Downloads pack folder. Those fix plugins win the SHOWN text
for the lines whose fuz were named after the fixed text (526 lines across 24 fix plugins on the 08-30 snapshot: SDA 234, Vanilla 47, Unslaad 31, Sirenroot 28, Val Serano 27 ...), so without them the app reports
those as missing. Fix: add the 26 plugins from the Downloads folder as sources.

**True coverage (winners.pkl 08-30 snapshot, dbvoname rule):** 47,060 live player lines; 46,742 covered by the
Downloads pack + 255 by `mods\Authoria - Eleonora - IFD Lydia` = 46,997 (99.9%); 63 missing (Improved Companions 12,
Ashe 5, 3DNPC 4, Everdamned 4 ...). Census tool: scratchpad `tools/eleonora_census.py`; outputs `census/missing_lines.csv`,
`census/orphan_files.txt`. winners.pkl predates every install since 08-30 (Flint, Fair, Holidays, Sorceress Hearth...)
and `vfs.PROFILE` is still hard-coded to the PBR profile - refresh before quoting a final missing count.

**DBReV template format:** `.dbrevtemplate` = plain JSON (`lines`, `line_overrides` keyed `Plugin.esp|FormID8|variant`,
`line_groups`, `stats`). Nexus ships templates for Skyrim+DLC+CC and SDA (downloaded 10-17 to `- DBReV\`).

**OmniVoice:** the GitHub project the user linked (k2-fsa/OmniVoice, Apache-2.0, zero-shot cloning from a 3-10 s
clip, 24 kHz) is BUNDLED in the pack maker (vendor/omnivoice_src.zip, pinned commit) with a one-click installer under
Settings -> OmniVoice (needs ~10 GB, NVIDIA 8 GB+; the RTX 5090 qualifies; Git present, uv auto-installed privately;
Python 3.13 via uv because 3.14 has no PyTorch). Server = FastAPI on localhost:8001 `/v1/audio/speech`; voices =
reference clips under 20 s managed in-app; Cutoff Guard should stay on; Whisper Trim already set to GPU. Eleonora is an
ElevenLabs voice (pack credits), so an OmniVoice clone is an approximation - A/B a small batch first.

Related: [[eleonora-dbvo-coverage-audit]], [[sc-horses-switch-plan-20261014]] (DBReV switch parked until this pack exists).

**OmniVoice test kit (user said 'omni test yes', 10-17):** `C:. AUTHORIA\_staging\omnivoice-test-20261017\` - 3 reference clips (~8 s, 24 kHz mono wav; ref3 = original pack SDA line, ref1/2 = August Flint lines) + TRANSCRIPTS.txt, 20 Skyrim.esm A/B originals as wav, test-lines.txt, TEST-LINES.md (run steps + listening guide). FUZ = 'FUZE' + u32 version + u32 lipsize + lip + RIFF xWMA; decode with the app's bundled ffmpeg (scratchpad tools/omni_testkit.py, omni_refs.py). Vanilla player lines are short: no single Skyrim.esm recording reaches 6 s, so references come from longer mod lines. Verdict + chosen clip owed by the user; pick 1 (pack back into the instance or not) still open.

**10-17 later (user: "i need extremely clear next steps"):**
- FIXED: app shortcut (Start Menu, both .lnk) + `general_settings.json` sessions_dir now point at the RENAMED folder
  `- 1 TOOLS\- DBVO crap\- DBReV\DBVReV` (user renamed `z. DBVO crap` -> `- DBVO crap` at 12:15, deliberately - keep it).
  Backups in session scratchpad `dbrev_app_backup_20261017`. Registry uninstall entry still says `z.` - an app UPDATE
  installer will offer the old path; point it at the new one. My pipeline paths (gen2.py OUT, `z. DBVO crap\topic files...`)
  are stale too - fix when next used.
- Step sheet for the user: `_staging\omnivoice-test-20261017\NEXT-STEPS.md` (Part A setup, B 20-line test, C conversion,
  D what to report). Test template `Eleonora OmniVoice test.dbrevtemplate` (20 Skyrim.esm lines, tags stripped).
- Template format: JSON, CRLF, `lines` = "Plugin | FORMID8 | ORIGINAL text" (text edits live in line_overrides with
  has_text_override); `stats_fingerprint` = "1:" + blake2b(16) over "\n".join(lines) + json.dumps(line_overrides,
  sort_keys, compact) - reproduced on both shipped templates; mismatch only makes the app recount.
- Plugin reader: line plugin = BASENAME of the file read; FormID = low 24 bits (0xFFF for ESL-own). So a fix plugin's
  overriding line is keyed `DBVO Fix - X.esp/dbrev_line_<id>`. DBReV.dll 1.5.2 resolves a clicked line through a "chain"
  of candidate plugins (log strings `[ResolveDialoguePath] ... chain [...]`, `NG-candidate fallback`) - so those lines play
  ONLY while the fix plugins stay loaded. At the DBReV switch: keep the 26 fix plugins enabled (split them into their own
  small mod when the legacy pack is retired).
- App BSA packing = BSArch `-sse -mt:yes -split:0`, no `-z` = uncompressed (DBReV.dll has a guardrail: compressed voice
  BSAs crash the audio streamer). Built archives land in `<app>\outputs` by default (Settings "Archive Output Directory").
- Hard Replace ships `<Alias=Player>` -> "Serenity" (the author's name): change it to the user's character name before any
  generation that includes name lines.
- Whisper NOT installed in the app yet; Cutoff Guard needs it (Settings -> Whisper Trim (Optional) -> Set Up Whisper...).
- Pick 1 restore READY, not run: scratchpad `tools/restore_eleonora_pack.py` (copies Downloads pack -> mods, PICTA modlist
  +1 after IFD Lydia, plugins/loadorder +26 after Vergi Backpack Recipe Gates, plugingroups +26; dry run clean; refuses if
  MO2/game run; backs up to `_backups\2026-10-17 - eleonora pack restore`). Other 7 profiles still list the pack.
