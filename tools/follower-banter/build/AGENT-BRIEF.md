# Brief: translate banter trigger files into the gate language

You are one of several helpers. Each of you owns some trigger files in
`C:\1. AUTHORIA\_tools\follower-banter\triggers\`. Goal: every talk row, every gate code and every file-level rule in YOUR
files becomes a machine-readable expression, and every `[UNC]`/`[unconfirmed]`/`[inferred]` item in your files is
resolved by looking at the real records. Nothing is written into the game or MO2; you only write one JSON per file.

## Read first
1. `build\GATE-DSL.md` - the gate language. Use ONLY its atoms.
2. `TRIGGERS.md` sections 2-4 and 8 (global quiet rules, Free(), shared codes) - skim; do not translate them (another helper does).
3. Your trigger files, in full (part-1 before part-2: part 2 reuses part-1 codes).
4. `build\drafts\<file>.json` - an auto draft per row: `gate`/`event` already translated where simple, `residue` = text
   it could not translate. Use it as a starting point; fix it where it is wrong.
Research files exist (`research\triggers\*.md`, `research\content\*.md`, `research\bibles\*.md`) - open only the
section you need (search first, read excerpts).

## Looking things up
- `python -I "C:\1. AUTHORIA\_tools\follower-banter\build\lookup.py" EditorID ...` exact EditorID / FormID, or
  `lookup.py -c text [-t Quest]` contains-search. Covers QUST GLOB LCTN RACE FACT WTHR KYWD FLST VTYP WRLD SCEN REGN
  NPC_ CELL BOOK MGEF SPEL SHOU WOOP (load-order winners, profile DEEZ CS NUTZ - PICTA). Fast; use it freely.
- houseCARL `housecarl_records` (load it with ToolSearch "select:mcp__housecarl__housecarl_records") for anything else:
  quest stages and journal text (`formids=["XXXXXX:Plugin.esp"]`, `project={"form":"fields","fields":["Stages"],"depth":3}`),
  other record types, placed refs. Keep calls small (named fields, few formids per call). It only reads.
- Stage questions: check the stage exists and its journal/log text matches what the trigger file claims. For a talk
  that needs "quest finished", prefer `completed(Q)` unless a specific ending matters.
- Do NOT run Synthesis, Reqtificator, LOOT, MO2 or the game. Do not write anything outside `build\spec\`.

## Rules for translating
- A code used in your file but defined in ANOTHER trigger file: just write `code(NAME)`; its owner translates it.
  Define every code that YOUR files define (`codes`), even if unused.
- Chains: `after X` / `after:X` -> `played(X)`; `after:X+2h` -> `played(X) & hours_since("played:X") >= 2`.
  "first meeting" / "after meets" -> `code(MEETS)` (the global helper defines it). Keep chains in the gate.
- File-level rules ("every row with K carries ...", "add these zones to WorldQuiet", "KS rows only while KID_NEAR")
  go in `rules`, not copied into every row.
- Luna (+Luna, P, U) is never a gate. Speakers' Free() checks are added by the build - don't write them.
- Romance/progress codes shared by everyone (K_CRUSH, K_TOG+, DB, SHOUT1, HELGEN...) are in TRIGGERS.md section 4:
  use `code(NAME)`.
- If a gate is truly impossible, mark `ungateable` with a recommendation (drop, or keep with a looser gate you name).
- Be faithful to the trigger file; do not invent story. When the file gives a fallback, use it and mark `fallback`.

## Output: `build\spec\<trigger file name without .md>.json` (UTF-8), exactly this shape
```json
{
 "file": "10 DRAGONBORN SOLSTHEIM.md",
 "codes": {"SOLST": {"expr": "ws(000800:Dragonborn.esm)", "status": "exact", "note": ""}},
 "rules": [{"applies": "all | speaker:K | ids:DR1,DR2 | rows_without:KS", "kind": "gate | quiet | scene",
            "expr": "...", "status": "exact", "note": ""}],
 "rows": {"DR1": ["<gate expr>", "<event expr or null>", "exact|fallback|guess|ungateable", "short note or empty"]},
 "flags": [{"name": "...", "set_on": "...", "clear_on": null}],
 "new_events": [{"name": "...", "what": "..."}],
 "resolved": [{"item": "what was unconfirmed", "answer": "what you found", "how": "record/stage you read"}]
}
```
- `rows` must contain EVERY talk row of the file, nothing else. `kind: "quiet"` = a no-talk condition (silence zone);
  `kind: "scene"` = scene flag such as "in-fight bark: no CombatEnd" (expr names the flag, e.g. `"no_combat_end"`).
- Write the JSON with a small Python script (json.dump) so it is valid; then reload it to check it parses and that
  the row count equals the file's `| ID |` row count.

## Report back (short, plain)
Per file: rows, how many exact / fallback / guess / ungateable, and a list of the guesses and ungateable talks with
one line each. Then any code you saw defined twice with different meanings. Nothing else.
