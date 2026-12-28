# Authoria — DBVO Player Voice Pack (Eleonora)

**Class:** REFERENCE field note. The exact rules for generating and auditing the user's DBVO player
voice pack, settled 2026-08-28 → 08-30. Several of these were WRONG in earlier passes and the errors
were expensive — one filename rule alone made a coverage audit over-report the gap by roughly 4×.

**Do not re-derive any of this.** The rules live in code at `_tools\eleonora-dbvo\` — import
`dbvoname.py` rather than reimplementing the filename rule.

## What the thing is

Eleonora is the user's DBVO player voice pack. Voice id `elnordvoice`; recordings live in
`Sound\DBVO\elnordvoice\`. **"Patching a mod for Eleonora" means generating the `.fuz` files for that
mod's player dialogue** — nothing else.

Their pipeline lives on D: (`- 1 TOOLS\z. DBVO crap\`): an xEdit script
`DBVO-SSEEdit-Topic-Extract.pas` writes `topic files\<PluginBase>.txt`, then
`DBVO Voice Pack Maker.exe` + ElevenLabs + Yakitori produce the `.fuz`.

## Topic file format

**CP1252, CRLF, sorted and de-duped by Windows collation** (`CompareStringW` + `NORM_IGNORECASE`), one
line per topic. Match it exactly — **never write UTF-8.**

## The extraction rule

For every DIAL and INFO, take `INFO.RNAM` and `DIAL.FULL`. Drop a line if it:

- starts `(` and ends `)`
- starts `[` and ends `]`
- starts `--` and ends `--`
- contains the record's EditorID or the decimal FormID

**Two things the shipped `.pas` gets wrong:**

1. **Plugin text is CP1252, not UTF-8.**
2. **A line must be attributed to the plugin that WINS the record, not the one that defines it.**
   A `DBVO Fix - *.esp` rewrites the text the menu shows, so the original mod's version is dead —
   239 SDA topics, 1,985 Amorous Adventures topics, plus Vigilant / Moonpath / Olenveld blocks.

## The filename rule (this is the one that was wrong)

1. **Trim the line first.** Proven, not assumed: of 235 padded topics, 78 match only their trimmed
   name and 0 match the raw name.
2. **Strip a trailing parenthetical tag — but only when a SPACE precedes the `(`.**
   `Please don't leave, Xelzaz. (Persuade)` → `Please_don't_leave,_Xelzaz..fuz`.
   `you... (Persuade)` loses the tag; `you...(<BribeCost> gold)` keeps it.
   Proven: of 2,239 tagged topics the pack holds the stripped name for 2,080 and the full name for 13.
3. Space and `\ / : * ? " < > |` become `_`. Everything else is verbatim — curly quotes, ellipsis,
   parentheses all survive.
4. Append `.fuz`.

Lines with an interior line break have no legal filename and cannot be voiced at all.

**Cost of getting rule 2 wrong:** the 2026-08-28 audit claimed 94.1% coverage when the truth was
98.4%, and dumped 1,530 correctly-named recordings into an "unattributed" bucket.

## Markup lines and the `___Broken___` name

The Voice Pack Maker writes `BrokenTopicList<Plugin>.txt` with rows `0x<FormID> | Broken | <text>` for
topics carrying `<Alias=...>`, `*an action*` or `[a bracket]`, and `| Length |` at 95+ chars. Broken
rows become `0x<FormID>___Broken___<same encoding>.fuz`.

- **Token lines ARE voiced**, under that fallback name.
- **Length is a red herring.**
- After the trailing tag is stripped, only 368 topics still carry markup — not the 889 it looks like
  before stripping — and they are 84% covered against 98% for ordinary lines.
- **Do NOT generate Broken names blind:** the FormID form in the pack is inconsistent (masked local
  `0x3356` vs load-order-stamped `0x500591C`).

## Player-name lines

**The player's name reaches dialogue through exactly ONE token in this load order: `<Alias=Player>`.**
No `<Alias.ShortName=Player>`, no custom alias. 85 live player topics carry it across 31 mods.
`<Alias.Race=Player>` appears once (Bruma, and it needs the race spelled out, not the name).

DBVO looks the `.fuz` up **by the text the game SHOWS**, so each of these needs one recording per
player name. Two traps make a name line silently never play:

- The trailing `(tag)` is stripped before lookup, so a mod hiding the token inside one needs **no**
  name recording at all.
- The line must be byte-exact — `I'm Luna` will not answer `I'm Luna.`, and one mod's line keeps its
  quote marks.

`namelines.py` regenerates the winner-resolved, mod-attributed list; re-run after any mod update.

## Three traps worth remembering well beyond DBVO

- **`plugins.txt` is NOT the plugin universe.** MO2 leaves the always-on plugins out of it entirely —
  Skyrim.esm, the DLC, all 55 CC plugins, `_ResourcePack.esl`: 60 in total. Read `loadorder.txt` and
  subtract the `plugins.txt` rows with no `*`.
- **A localized plugin's `Strings\<name>_English.STRINGS` is usually inside a BSA, not loose.**
  Vanilla's live in `Skyrim - Interface.bsa`. A loose-only lookup drops the plugin in silence.
- **A parser that runs its header pass twice must clear its master list.** A duplicated master list
  silently corrupts every winner key and makes unrelated plugins appear to override each other.

## TTS pipeline quirks — check after every run

All read off the pipeline's own output: non-ASCII becomes `_` (curly apostrophe, ellipsis, accent); a
resulting **trailing `_` is then dropped**; trailing whitespace is **not** trimmed. 27 files came out
mangled that way in one run. **DBVO matches the verbatim text, so each mangled file is a silent line.**

## Packaging

**Long `.fuz` names break Explorer's unzipper.** Filenames reach 176 characters; add
`<Mod>\Sound\DBVO\elnordvoice\` and Explorer throws `0x80010135: Path too long` at 260. **Fix is one
zip PER MOD, with the mod name in the zip filename rather than in the path** — that drops the longest
path to 199.

## The scripts

`_tools\eleonora-dbvo\`:

| script | job |
|---|---|
| `espdial.py` | plugin parser |
| `vfs.py` | MO2 winner for a plugin file |
| `bsa.py` | BSA v105 reader (needs the `lz4` package) |
| `pasrepro.py` | byte-exact clone of their `.pas`, reproduces all five hand-made gold files line for line |
| `winners.py` | load-order winner per dialogue string, cached in `winners.pkl` |
| `gen2.py` | writes the topic files |
| `dbvoname.py` | **the filename rule — import it, never re-derive it** |
| `namelines.py` | the `<Alias=Player>` line list |
| `report.py` | CSV + markdown tables |
| `attribute.py` / `attribute_fallback.py` / `package_by_mod.py` / `package_per_mod_zips.py` / `gen_rerun.py` | packaging |

Run `winners.py` then `gen2.py` after any mod update.

## State as of 2026-08-30

47,512 live player topics. Coverage 71.9% before the 2026-08-28 TTS run, **98.4% after**; 12,589 of
12,648 generated files gave real new coverage, zero duplicates. 776 lines still missing.

Two live gaps to know about:

- The mod folder `Authoria - Eleonora - IFD Lydia` does **not** hold IFD Lydia lines — it holds 217
  Sanguine's Trade recordings and only 36 of the 393-line IFD manifest. **IFD Lydia is still 357 lines
  short.**
- 25 `DBVO Fix - *.esp` plugins are active. They are hand-authored topic-text rewrites (moving a
  leading `...` to the end, stripping a trailing space, fixing a typo, splitting a semicolon, moving a
  tag or an `<Alias>` token into a trailing parenthetical so the filename comes out clean). **Honour
  them by resolving the load-order winner.**
  - Two of them were unparsable by Mutagen and were repaired 2026-08-28 — see
    [SKYRIM_PLUGIN_AND_RECORD_CRAFT.md](SKYRIM_PLUGIN_AND_RECORD_CRAFT.md), "houseCARL silently drops
    a whole plugin". **A pack update would reinstate the broken files.**
