# 64b AURI AND THE FAITH 2 - trigger rows (prefix AU, batch 2 = AU66-AU146, 81 talks)

Script: `C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS\64b AURI AND THE FAITH 2.txt`.
Uses every code from `triggers\64 AURI AND THE FAITH.md` section 2 (`AURI`, `PDV_BOS`, `BOS_SET`, `TIER1+/2+/3`, the `sint()` atom, Auri as speaker U).
Everything also obeys TRIGGERS.md section 2 (`WorldQuiet`) and section 3 (`Free`). **[UNC]** = check at build.

## 1. New gate codes

| Code | Expression |
|---|---|
| `OLDC` | `PDV_BOS & BOS_SET & glob(0499D1:Devotion.esp) == 0` |
| `EXCH` | `PDV_BOS & BOS_SET & glob(0499D1:Devotion.esp) == 2` |
| `BANDIT` | `PDV_BOS & BOS_SET & glob(0499D1:Devotion.esp) == 3` |
| flag `au_oldc` / `au_exch` / `au_bandit` | `set_on: on(STATE) & OLDC` (resp. EXCH, BANDIT), `clear_on: !OLDC` (resp.). count() feeds the later path-change batch |
| flag `au_oldc_dev` / `au_exch_dev` / `au_bandit_dev` | `set_on: on(STATE) & <PATH> & TIER3`, `clear_on: !(<PATH> & TIER3)` |
| flag `au_pact_pen` | `set_on: on(STATE) & OLDC & sint("PDV.Bosmer.GreenPactPenaltyActive") == 1`, `clear_on: sint("PDV.Bosmer.GreenPactPenaltyActive") != 1` |
| `LAPSED` | `PDV_BOS & sint("PDV.Bosmer.LapsedFromPact") == 1` |
| `SPRIGGAN` | `nearkw(SprigganRace, 3000)` **[UNC: look up race FormID]** |
| `GILDERGREEN` | `near(<Gildergreen tree ref>, 2000)` **[UNC: look up ref]** |
| `FOREST` | exterior & not in a hold capital & tree-heavy region **[UNC: fallback = exterior + Falkreath/Rift hold]** |
| `LOOTED` | `on(LOCCHANGE)` leaving a `CAVE` location **[UNC: fallback = T talk]** |

Existing codes used: `CAMP`, `NIGHT`, `MORNING`, `INN`, `CITY:*`, `CITYLEAVE` (64), `AFTERFIGHT:bandit`, `AFTERFIGHT:Thalmor`, `AFTERFIGHT:animal`, `on(BOUNTY)`, `on(JAILOUT)`, `K_CRUSH`, `after:X`.

## 2. Rows

### Part 6 - Old Contract
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU66 | P U | ASK AU_FAITH, else T | AURI, OLDC, after:AU1; fallback T needs hours_since("au_told_wait") >= 48 (first Old Contract talk; all other Part 6 rows need after:AU66) |
| AU67 | U P | E CAMP | AURI, OLDC, after:AU66 |
| AU68 | X P | T | AURI, OLDC, after:AU66 |
| AU69 | K U P | E CAMP | AURI, OLDC, after:AU66 |
| AU70 | U P | T | AURI, OLDC, MORNING, after:AU66 |
| AU71 | P U | E on(LOCCHANGE) | AURI, OLDC, CITY:*, after:AU66 |
| AU72 | U P | T | AURI, OLDC, after:AU66 |
| AU73 | U P | E on(STATE) | AURI, OLDC, SPRIGGAN, after:AU66 |
| AU74 | U P | E on(STATE) | AURI, OLDC, GILDERGREEN, after:AU66 |
| AU75 | G P | T | AURI, OLDC, after:AU66 |
| AU76 | V U | T | AURI, OLDC, after:AU66 |
| AU77 | I U | T | AURI, OLDC, after:AU66 |
| AU78 | L P | T | AURI, OLDC, after:AU66 |
| AU79 | S U | T | AURI, OLDC, NIGHT, after:AU66 |
| AU80 | C P | T | AURI, OLDC, after:AU66 |
| AU81 | R U | E CAMP | AURI, OLDC, after:AU66 |
| AU82 | A P | T | AURI, OLDC, after:AU66 |
| AU83 | U P | E AFTERFIGHT:animal | AURI, OLDC, after:AU66 |
| AU84 | P U | T | AURI, OLDC, FOREST, after:AU70 |
| AU85 | U P | E on(STATE) | AURI, flag("au_pact_pen") & polls_since("au_pact_pen") < 30 & count("au_pact_pen") == 1, after:AU66 |
| AU86 | U P | E on(STATE) | AURI, flag("au_pact_pen") & polls_since("au_pact_pen") < 30 & count("au_pact_pen") >= 2, after:AU85 (may replay once per new break; cap 2 plays) |
| AU87 | U P | T | AURI, LAPSED, after:AU66 |
| AU88 | U P | T | AURI, OLDC, TIER2+, NIGHT, after:AU66 |
| AU89 | U P | E on(LOCCHANGE) | AURI, OLDC, TIER2+, INN, after:AU66 |
| AU90 | U P | E on(STATE) | AURI, flag("au_oldc_dev"), after:AU66 |
| AU91 | K U | T | AURI, OLDC, TIER3, after:AU90 |
| AU92 | U P | T | AURI, OLDC, TIER3, MORNING, after:AU90 |

### Part 7 - Exchange
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU93 | P U | ASK AU_FAITH, else T | AURI, EXCH, after:AU1; fallback T needs hours_since("au_told_wait") >= 48 (first Exchange talk; all other Part 7 rows need after:AU93) |
| AU94 | U P | E CAMP | AURI, EXCH, after:AU93 |
| AU95 | V U | T | AURI, EXCH, after:AU93 |
| AU96 | X P | T | AURI, EXCH, after:AU93 |
| AU97 | U P | E AFTERFIGHT:Thalmor | AURI, EXCH, after:AU93 |
| AU98 | U P | T | AURI, EXCH, after:AU93 |
| AU99 | G P | T | AURI, EXCH, after:AU93 |
| AU100 | K P | T | AURI, EXCH, K_CRUSH, after:AU93 (Luna oblivious) |
| AU101 | I U | T | AURI, EXCH, NIGHT, after:AU93 |
| AU102 | R P | T | AURI, EXCH, after:AU93 |
| AU103 | S U | T | AURI, EXCH, after:AU93 |
| AU104 | A P | T | AURI, EXCH, after:AU94 |
| AU105 | L P | T | AURI, EXCH, after:AU93 |
| AU106 | C P | E CAMP | AURI, EXCH, after:AU93 |
| AU107 | U P | T | AURI, EXCH, TIER1+, NIGHT, after:AU94 |
| AU108 | U P | T | AURI, EXCH, TIER2+, FOREST, after:AU107 |
| AU109 | K U | T | AURI, EXCH, after:AU93 |
| AU110 | U P | T | AURI, EXCH, after:AU93 |
| AU111 | V R P | E LOOTED | AURI, EXCH, after:AU93 |
| AU112 | U P | T | AURI, EXCH, TIER2+, NIGHT, after:AU94 |
| AU113 | U P | T | AURI, EXCH, TIER2+, after:AU107 |
| AU114 | U P | E on(LOCCHANGE) | AURI, EXCH, CITY:*, after:AU93 |
| AU115 | U P | E on(STATE) | AURI, flag("au_exch_dev"), after:AU107 |
| AU116 | X U | T | AURI, EXCH, TIER3, after:AU115 |
| AU117 | U P | T | AURI, EXCH, TIER3, NIGHT, after:AU115 |
| AU118 | U P | T | AURI, EXCH, after:AU93 |
| AU119 | U P | E AFTERFIGHT:bandit | AURI, EXCH, after:AU93 |

### Part 8 - Bandit Road
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU120 | P U | ASK AU_FAITH, else T | AURI, BANDIT, after:AU1; fallback T needs hours_since("au_told_wait") >= 48 (first Bandit Road talk; all other Part 8 rows need after:AU120) |
| AU121 | U P | E CITYLEAVE | AURI, BANDIT, after:AU120 |
| AU122 | R P | T | AURI, BANDIT, after:AU120 |
| AU123 | U P | T | AURI, BANDIT, after:AU120 |
| AU124 | K P | E CITYLEAVE | AURI, BANDIT, after:AU120 |
| AU125 | V U | T | AURI, BANDIT, after:AU120 |
| AU126 | X P | T | AURI, BANDIT, after:AU120 |
| AU127 | G P | E CAMP | AURI, BANDIT, after:AU120 |
| AU128 | I P | T | AURI, BANDIT, after:AU120 |
| AU129 | L P | E CITYLEAVE | AURI, BANDIT, after:AU120 |
| AU130 | S P | T | AURI, BANDIT, NIGHT, after:AU120 |
| AU131 | A U | T | AURI, BANDIT, after:AU120 |
| AU132 | C P | E on(LOCCHANGE) | AURI, BANDIT, CITY:*, after:AU120 |
| AU133 | U P | T | AURI, BANDIT, NIGHT, after:AU120 |
| AU134 | U P | T | AURI, BANDIT, after:AU120 |
| AU135 | U P | E on(BOUNTY) | AURI, BANDIT, after:AU120 |
| AU136 | U P | E on(JAILOUT) | AURI, BANDIT, after:AU120 |
| AU137 | P U | E CAMP | AURI, BANDIT, after:AU120 |
| AU138 | R U | T | AURI, BANDIT, after:AU120 |
| AU139 | K U | E AFTERFIGHT:bandit | AURI, BANDIT, after:AU123 |
| AU140 | U P | T | AURI, BANDIT, TIER2+, after:AU120 |
| AU141 | U P | T | AURI, BANDIT, TIER2+, NIGHT, after:AU133 |
| AU142 | U P | E on(STATE) | AURI, flag("au_bandit_dev"), after:AU133 |
| AU143 | R U | T | AURI, BANDIT, TIER3, after:AU142 |
| AU144 | U P | T | AURI, BANDIT, TIER3, NIGHT, after:AU142 |
| AU145 | G U | T | AURI, BANDIT, TIER3, after:AU142 |
| AU146 | U P | E on(LOCCHANGE) | AURI, BANDIT, INN, after:AU120 |

## 3. Notes
- Path talks stop while Luna is off that path; the path-change batch will react to the flags' counts.
- AU85/AU86 read Devotion's own Pact-penalty value, so they only fire when Devotion itself says the Pact was broken.
- Luna speaks in 65 of 81 (her own faith); the cast batch balances the addition.
