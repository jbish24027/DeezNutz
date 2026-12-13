# 64c AURI AND THE FAITH 3 - trigger rows (prefix AU, batch 3 = AU147-AU206, 60 talks)

Script: `C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS\64c AURI AND THE FAITH 3.txt`.
Uses every code from `triggers\64 AURI AND THE FAITH.md` section 2 (`AURI`, `PDV_BRE`, `BRE_SET`, `TIER1+/2+/3`, the `sint()` atom, Auri as speaker U) and `64b` (`FOREST`).
Everything also obeys TRIGGERS.md section 2 (`WorldQuiet`) and section 3 (`Free`). **[UNC]** = check at build.

## 1. Devotion facts used (verified 30 Oct, Devotion source + houseCARL)
- Tradition = `sint("PDV.Breton.Tradition")`: 0 Knight's Road (Stendarr, Mara, Arkay: "vow and mercy"), 1 Hidden Art ("forbidden power"; Julianos lawful or a Daedric patron), 2 Green Way (nature rites, standing stones, old druids; Kynareth, Y'ffre allowed).
- Druidic fork = global `PDV_GLO_State_BretonDruidicFork 0714EC:Devotion.esp`: 0 none, 1 Druidic, 2 Werewolf (unresolved), 3 Betrayed.
- Druidic standing = `sint("PDV.Breton.DruidicStanding")`: < 30 = frayed ("The Green Way is fraying, and the forest begins to forget you.").
- Witchcraft exposure = `sint("PDV.Breton.WitchcraftExposure")`: >= 100 = ruptured (found out).
- **[UNC]** whether `PDV_GLO_ActiveTier 00945B` tracks the Breton tradition's deity; if not, use the tradition's own standing value.

## 2. New gate codes

| Code | Expression |
|---|---|
| `GREEN` | `PDV_BRE & BRE_SET & sint("PDV.Breton.Tradition") == 2` |
| `KNIGHT` | `PDV_BRE & BRE_SET & sint("PDV.Breton.Tradition") == 0` |
| `HIDDEN` | `PDV_BRE & BRE_SET & sint("PDV.Breton.Tradition") == 1` |
| flag `au_green` / `au_knight` / `au_hidden` | `set_on: on(STATE) & <TRAD>`, `clear_on: !<TRAD>` |
| flag `au_green_dev` / `au_knight_dev` / `au_hidden_dev` | `set_on: on(STATE) & <TRAD> & TIER3`, `clear_on: !(<TRAD> & TIER3)` |
| flag `au_frayed` | `set_on: on(STATE) & GREEN & sint("PDV.Breton.DruidicStanding") in 0..29`, `clear_on: sint("PDV.Breton.DruidicStanding") >= 30` |
| flag `au_fork_druid` / `au_fork_wolf` / `au_fork_betrayed` | `set_on: on(STATE) & PDV_BRE & glob(0714EC:Devotion.esp) == 1` (resp. 2, 3), `clear_on: glob(0714EC:Devotion.esp) != 1` (resp.) |
| flag `au_exposed_half` | `set_on: on(STATE) & HIDDEN & sint("PDV.Breton.WitchcraftExposure") >= 50`, sticky |
| flag `au_exposed` | `set_on: on(STATE) & PDV_BRE & sint("PDV.Breton.WitchcraftExposure") >= 100`, sticky |
| `STONE` | near a standing stone ref **[UNC: list the 13 stone refs, or nearkw on the activator]** |
| `TEMPLE` | `loctype(LocTypeTemple)` **[UNC: look up FormID]** |
| `EVENING` | `hour in 17..20` |

Existing codes used: `CAMP`, `NIGHT`, `MORNING`, `REACH` (64), `CITY:*`, `FOREST` (64b), `AFTERFIGHT:bandit`, `after:X`.

## 3. Rows

### Part 9 - Green Way
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU147 | P U | ASK AU_FAITH, else T | AURI, GREEN, after:AU15; fallback T needs hours_since("au_told_wait") >= 48 (first Green Way talk; all other Part 9 rows need after:AU147) |
| AU148 | P U | E on(STATE) | AURI, GREEN, STONE, after:AU147 |
| AU149 | L P | T | AURI, GREEN, after:AU147 |
| AU150 | U P | E CAMP | AURI, GREEN, after:AU147 |
| AU151 | K P | T | AURI, GREEN, FOREST, after:AU147 |
| AU152 | G U | T | AURI, GREEN, after:AU147 |
| AU153 | U P | E on(LOCCHANGE) | AURI, GREEN, REACH, after:AU147 |
| AU154 | X P | T | AURI, GREEN, after:AU147 |
| AU155 | R P | T | AURI, GREEN, after:AU147 |
| AU156 | V U | T | AURI, GREEN, after:AU147 |
| AU157 | I P | T | AURI, GREEN, after:AU147 |
| AU158 | S P | T | AURI, GREEN, NIGHT, after:AU147 |
| AU159 | A U | T | AURI, GREEN, after:AU147 |
| AU160 | C P | E CAMP | AURI, GREEN, after:AU147 |
| AU161 | P U | T | AURI, GREEN, TIER1+, MORNING, after:AU147 |
| AU162 | U P | T | AURI, GREEN, after:AU147 |
| AU163 | U P | E on(STATE) | AURI, flag("au_frayed") & polls_since("au_frayed") < 30, after:AU147 (once) |
| AU164 | U P | E on(STATE) | AURI, GREEN, !flag("au_frayed"), count("au_frayed") >= 1, after:AU163 (once) |
| AU165 | U P | E on(STATE) | AURI, flag("au_fork_druid") & polls_since("au_fork_druid") < 60, after:AU147 |
| AU166 | U P | T | AURI, flag("au_fork_wolf"), after:AU147 |
| AU167 | U P | E on(STATE) | AURI, flag("au_fork_betrayed") & polls_since("au_fork_betrayed") < 60, after:AU147 |
| AU168 | U P | T | AURI, GREEN, TIER2+, NIGHT, after:AU147 |
| AU169 | P U | T | AURI, GREEN, TIER2+, EVENING, after:AU161 |
| AU170 | U P | E on(STATE) | AURI, flag("au_green_dev"), after:AU147 |
| AU171 | R U | T | AURI, GREEN, TIER3, after:AU170 |
| AU172 | U P | T | AURI, GREEN, TIER3, NIGHT, after:AU170 |

### Part 10 - Knight's Road
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU173 | P U | ASK AU_FAITH, else T | AURI, KNIGHT, after:AU15; fallback T needs hours_since("au_told_wait") >= 48 (first Knight's Road talk; all other Part 10 rows need after:AU173) |
| AU174 | U P | T | AURI, KNIGHT, after:AU173 |
| AU175 | K P | T | AURI, KNIGHT, after:AU173 |
| AU176 | G P | T | AURI, KNIGHT, after:AU173 |
| AU177 | U P | E AFTERFIGHT:bandit | AURI, KNIGHT, after:AU174 |
| AU178 | S P | T | AURI, KNIGHT, after:AU173 |
| AU179 | X P | T | AURI, KNIGHT, after:AU173 |
| AU180 | R P | T | AURI, KNIGHT, after:AU173 |
| AU181 | U P | E on(LOCCHANGE) | AURI, KNIGHT, TEMPLE, after:AU173 |
| AU182 | L P | T | AURI, KNIGHT, after:AU173 |
| AU183 | V U | T | AURI, KNIGHT, after:AU173 |
| AU184 | I P | T | AURI, KNIGHT, after:AU173 |
| AU185 | C P | E CAMP | AURI, KNIGHT, after:AU173 |
| AU186 | U P | T | AURI, KNIGHT, TIER2+, NIGHT, after:AU174 |
| AU187 | U P | E on(STATE) | AURI, flag("au_knight_dev"), after:AU174 |
| AU188 | K U | T | AURI, KNIGHT, TIER3, after:AU187 |
| AU189 | U P | T | AURI, KNIGHT, TIER3, NIGHT, after:AU187 |

### Part 11 - Hidden Art
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU190 | P U | ASK AU_FAITH, else T | AURI, HIDDEN, after:AU15; fallback T needs hours_since("au_told_wait") >= 48 (first Hidden Art talk; all other Part 11 rows need after:AU190) |
| AU191 | U P | T | AURI, HIDDEN, NIGHT, after:AU190 |
| AU192 | X P | T | AURI, HIDDEN, after:AU190 |
| AU193 | L P | T | AURI, HIDDEN, after:AU190 |
| AU194 | R U | T | AURI, HIDDEN, after:AU190 |
| AU195 | K P | E on(LOCCHANGE) | AURI, HIDDEN, CITY:*, after:AU190 |
| AU196 | G U | T | AURI, HIDDEN, after:AU190 |
| AU197 | S P | T | AURI, HIDDEN, NIGHT, after:AU190 |
| AU198 | V P | T | AURI, HIDDEN, after:AU190 |
| AU199 | I P | T | AURI, HIDDEN, after:AU190 |
| AU200 | A P | T | AURI, HIDDEN, after:AU190 |
| AU201 | U P | T | AURI, HIDDEN, TIER1+, after:AU191 |
| AU202 | U P | E on(LOCCHANGE) | AURI, HIDDEN, flag("au_exposed_half"), !flag("au_exposed"), CITY:*, after:AU190 |
| AU203 | U P | E on(STATE) | AURI, flag("au_exposed") & polls_since("au_exposed") < 60, after:AU190 |
| AU204 | U P | T | AURI, HIDDEN, TIER2+, NIGHT, after:AU201 |
| AU205 | P U | E on(STATE) | AURI, flag("au_hidden_dev"), after:AU191 |
| AU206 | X U | T | AURI, HIDDEN, TIER3, after:AU205 |

## 4. Notes
- AU166 (wolf question) only while the fork is unresolved; it stops when the druids or the wolf win.
- AU203 can fire after Luna leaves the Hidden Art (being found out stays true), so it gates on `PDV_BRE` only.
- Luna speaks in 51 of 60 (her own faith); the cast batch balances the addition.
