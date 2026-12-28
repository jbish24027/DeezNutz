---
name: eleonora-dbvo-coverage-audit
description: "The exact DBVO/Eleonora topic-extraction and filename rules, and how to regenerate the missing-line topic files"
metadata: 
  node_type: memory
  type: project
  originSessionId: 4d18e68f-0479-4505-842e-1022c42d8555
  modified: 2026-08-28T12:35:55.445Z
---

Eleonora is the user's DBVO player voice pack. Voice id `elnordvoice`; recordings live in
`Sound\DBVO\elnordvoice\`. "Patching a mod for Eleonora" = generating the `.fuz` files for
that mod's player dialogue.

**Their pipeline** lives in `D:\1. MOD STUFF\1. SKYRIM FILES\- 1 TOOLS\z. DBVO crap\`:
`DBVO-SSEEdit-Topic-Extract.pas` (xEdit) writes `topic files<PluginBase>.txt`, then
`DBVO Voice Pack Maker.exe` + ElevenLabs + Yakitori produce the `.fuz`. Topic files are
**CP1252, CRLF, sorted and de-duped by Windows collation** (`CompareStringW` + `NORM_IGNORECASE`),
one line per topic. Match that format exactly — never write UTF-8.

**The extraction rule** (from the .pas): for every DIAL and INFO, take `INFO.RNAM` and
`DIAL.FULL`. Drop a line if it starts `(` and ends `)`, starts `[` ends `]`, starts `--` ends
`--`, or contains the record's EditorID or the decimal FormID.

**The filename rule:** trim the line first, then space and `\ / : * ? " < > |` become `_`;
everything else verbatim (curly quotes, ellipsis, parens); append `.fuz`. Trimming is proven,
not assumed — of 235 padded topics, 78 match only their trimmed name and 0 match the raw name.
Lines with an interior line break have no legal filename and cannot be voiced at all.
Token lines (`<Alias=Player>`) ARE voiced, under DBVO's fallback name
`0x<FormID>___Broken___<same encoding>.fuz`.

**Two things the .pas gets wrong that my scripts fix:** plugin text is CP1252, not UTF-8; and a
line must be attributed to the plugin that WINS the record, not the one that defines it — a
`DBVO Fix - *.esp` rewrites the text the menu shows, so the original mod's version is dead
(239 SDA topics, 1985 Amorous Adventures topics, plus Vigilant/Moonpath/Olenveld blocks).

**Scripts:** `_tools\eleonora-dbvo\` — `espdial.py` (plugin parser), `vfs.py` (MO2 winner for a
plugin file), `bsa.py` (BSA v105 reader, needs the `lz4` package), `pasrepro.py` (byte-exact .pas
clone, reproduces all five of their hand-made gold files line for line), `winners.py` (load-order
winner per dialogue string, cached in winners.pkl), `gen2.py` (writes the topic files),
`report.py` (CSV + markdown tables). Run `winners.py` then `gen2.py` after any mod update.

**Three traps this cost me, all worth remembering beyond DBVO:**
- `plugins.txt` is NOT the plugin universe. MO2 leaves the always-on plugins out of it entirely
  — Skyrim.esm, the DLC, all 55 CC plugins, `_ResourcePack.esl`, 60 in total. Read `loadorder.txt`
  and subtract the plugins.txt rows with no `*`. See [[plugin-census-wrong-while-mo2-open]].
- A localized plugin's `Strings\<name>_English.STRINGS` is usually inside a BSA, not loose.
  Vanilla's live in `Skyrim - Interface.bsa`. A loose-only lookup drops the plugin in silence.
- `espdial.parse_header()` runs twice per plugin, so it must clear `self.masters` — a duplicated
  master list silently corrupts every winner key and makes unrelated plugins appear to override
  each other.

**2026-08-28 result:** 13,148 lines missing (13,048 unique) across 191 mods / 242 plugins, out of
56,888 live player-menu strings and 41,616 existing `.fuz`. Output in
`z. DBVO crap\topic files missing 20260828\`, report `ELEONORA-DBVO-GAPS-20260828.md`,
CSV `ELEONORA-DBVO-MISSING-LINES-20260828.csv`.

**Trap:** the mod folder `Authoria - Eleonora - IFD Lydia` does NOT hold IFD Lydia lines. It
holds 217 Sanguine's Trade recordings and only 36 of the 393-line IFD manifest. IFD Lydia is
still 357 lines short.
**THE FILENAME RULE WAS WRONG UNTIL 2026-08-28 (second pass).** DBVO drops the trailing
parenthetical tag before looking a file up: `Please don't leave, Xelzaz. (Persuade)` is
`Please_don't_leave,_Xelzaz..fuz`. Proven, not assumed - of 2,239 tagged topics the pack holds
the stripped name for 2,080 and the full name for 13. Only strip when a SPACE precedes the `(`:
`you... (Persuade)` loses the tag, `you...(<BribeCost> gold)` keeps it. Full rule now lives in
`_tools\eleonora-dbvo\dbvoname.py` - import it, never re-derive it. This one error made the
2026-08-28 gap audit over-report by roughly 4x (it claimed 94.1% coverage when the truth was
98.4%) and dumped 1,530 correctly-named recordings into an "unattributed" bucket.

**2026-08-28 TTS run, corrected result.** 47,512 live player topics. Coverage 71.9% before the
run, 98.4% after. 12,589 of the 12,648 generated files gave real new coverage, zero duplicates.
776 lines still missing - topic files in `z. DBVO crap\topic files still missing 20260828-run2\`.
Report `ELEONORA-DBVO-PACKAGE-20260828.md`.

**Three more quirks of their TTS pipeline**, all read off its output: non-ASCII becomes `_`
(curly apostrophe, ellipsis, accent); a resulting TRAILING `_` is then dropped; trailing
whitespace is not trimmed. 27 files came out mangled that way. DBVO matches the verbatim text,
so each one is a silent line - check after every run.

**Markup lines and the `___Broken___` name.** The Voice Pack Maker writes
`BrokenTopicList<Plugin>.txt` (archive in `z. DBVO crap\topic files\done\`) with rows
`0x<FormID> | Broken | <text>` for topics carrying `<Alias=...>`, `*an action*` or `[a bracket]`,
and `| Length |` at 95+ chars. Broken rows become `0x<FormID>___Broken___<same encoding>.fuz`.
Length is a red herring. AFTER the tag is stripped only 368 topics still carry markup (not the
889 it looks like before), and they are 84% covered against 98% for ordinary lines - a real but
small gap. Do NOT generate Broken names blind: the FormID form in the pack is inconsistent
(masked local `0x3356` vs load-order-stamped `0x500591C`).

**What a `DBVO Fix - *.esp` is.** Hand-authored topic-text rewrites, not script output: move a
leading `...` to the end, strip a trailing space, fix a typo, split a semicolon, move a tag to
the back, move an `<Alias>` token into a trailing parenthetical (which then gets stripped, so
the filename comes out clean). 25 active. Honour them by resolving the load-order WINNER.

**Long .fuz names break Explorer's unzipper.** Filenames reach 176 chars; add
`<Mod>\Sound\DBVO\elnordvoice\` and Explorer throws `0x80010135: Path too long` at 260. Fix is one
zip PER MOD - mod name in the zip filename, not the path - which drops the longest path to 199.

**Packaging:** `attribute.py` (winner map), `attribute_fallback.py` (every plugin on disk),
`package_by_mod.py` (flat zip), `package_per_mod_zips.py` (per-mod zips), `gen_rerun.py`.
`<Stock Game>` = Skyrim.esm only; it ships as `Skyrim - Base Game`.

Related: [[write-reports-in-plain-short-sentences]], [[mo2-files-are-crlf-sed-flattens-them]].

**Player-name lines (2026-08-30).** The player's name reaches dialogue through exactly ONE
token in this load order: `<Alias=Player>`. Nothing else - no `<Alias.ShortName=Player>`, no
custom alias. 85 live player topics carry it, in 31 mods; `<Alias.Race=Player>` appears once
(Bruma, needs the race spelled out, not the name). DBVO looks the .fuz up by the text the game
SHOWS, so each of these needs one recording per player name. `_tools\eleonora-dbvo\namelines.py`
regenerates the list to `namelines.json` (winner-resolved, mod-attributed) - re-run it after any
mod update. Two traps that make a name line silently never play: the trailing `(tag)` is stripped
before lookup, so a mod that hides the token inside one (`May I come in? (Tell <Alias.ShortName=
Friend> it's <Alias=Player>.)`, Simply Knock via a DBVO Fix) needs NO name recording; and the
line must be byte-exact - `I'm Luna` will not answer `I'm Luna.`, and 3DNPC's Argonians line
keeps its quote marks.

**2026-10-17.** Pack folder now lives in Downloads, not in mods (user moved it for the DBReV pack maker) - see [[dbrev-pack-maker-migration-20261017]]. Census that day (08-30 winners): 99.9% covered counting the IFD Lydia mod folder, 63 missing.
