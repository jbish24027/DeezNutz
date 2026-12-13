# 64g AURI AND THE FAITH 5 - trigger rows (prefix AU, batch 6 = AU432-AU501, 70 talks + Auri's menu lines)

Script: `C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS\64g AURI AND THE FAITH 5.txt`.
Uses codes from `64`, `64b`, `64c`, `64d`, `64e-f`. Everything obeys TRIGGERS.md section 2 (`WorldQuiet`) and section 3 (`Free` for every speaker). **[UNC]** = check at build.

## 1. New gate codes

| Code | Expression |
|---|---|
| `FAITH_ON` | Luna has a Devotion path: `BOS_SET` or `BRE_SET` or (other race: Devotion setup complete **[UNC: find the generic setup key]**) |
| `AURI_OOZE` | Auri has talked about being forgotten: any of after:AU31, AU35, AU58, AU60, AU84, AU90, AU107, AU163, AU187, AU204, AU301, AU396, AU403, or `AURI_FIRE_TOLD` (64e-f) |
| `NO_AURI` | `!follows(Auri)` (talks behind her back: AU433, AU448-AU454) |
| `FALLBACK` | `!plugin("Devotion.esp")` or `!(glob(02C5C6:Devotion.esp) in [2,4])` |
| `GREENISH` | (`OLDC`) or (`GREEN`) |

## 2. Rows

### Part 25 - The party and Luna's faith
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU432 | K G | T | FAITH_ON |
| AU433 | I K | T | NO_AURI, AURI_OOZE, NIGHT |
| AU434 | V R | T | FAITH_ON |
| AU435 | L X | T | FAITH_ON, PDV_BOS |
| AU436 | S A | T | FAITH_ON |
| AU437 | C K | T | FAITH_ON, MORNING |
| AU438 | I S | T | FAITH_ON, NIGHT |
| AU439 | R G | T | FAITH_ON |
| AU440 | L V | T | FAITH_ON, after:AU435 |
| AU441 | K S | T | PDV_BOS, BOS_SET, K_ANY |
| AU442 | R I | T | FAITH_ON, NIGHT |
| AU443 | V K | T | GREENISH |
| AU444 | X G | T | FAITH_ON |
| AU445 | L S | T | FAITH_ON, NIGHT |
| AU446 | R A | T | FAITH_ON |
| AU447 | C I | E CAMP | FAITH_ON |
| AU448 | K R | E on(LOCCHANGE) | NO_AURI, AURI_OOZE, INN |
| AU449 | V G | T | NO_AURI, AURI_OOZE |
| AU450 | L X | T | NO_AURI, AURI_OOZE |
| AU451 | I G | T | NO_AURI, AURI_OOZE |
| AU452 | S K | T | NO_AURI, AURI_OOZE, NIGHT |
| AU453 | A L | T | NO_AURI, AURI_OOZE |
| AU454 | C R | T | NO_AURI, AURI_OOZE |
| AU455 | K U | T | AURI, TOLD, after:AU262 |
| AU456 | I U | T | AURI, AURI_OOZE, NIGHT, after:AU283 |
| AU457 | S U | T | AURI, AURI_OOZE, NIGHT, after:AU386 |
| AU458 | X U | T | AURI, after:AU349 |
| AU459 | G U | E CAMP | AURI, AURI_OOZE, after:AU298 |
| AU460 | R U | T | AURI, AURI_OOZE, after:AU329 |
| AU461 | V U | T | AURI, AURI_OOZE, NIGHT, after:AU320 |
| AU462 | L U | T | AURI, AURI_OOZE, NIGHT, after:AU358 |
| AU463 | C U | E CAMP | AURI, AURI_OOZE, after:AU372 |
| AU464 | A U | T | AURI, AURI_OOZE, ASHE_REVEAL, NIGHT, after:AU400 |
| AU465 | K P | T | PDV_BOS, BOS_SET, K_TOG+ |
| AU466 | G P | T | FAITH_ON |
| AU467 | I P | T | FAITH_ON, MORNING |
| AU468 | R P | E on(LOCCHANGE) | FAITH_ON, DWEMER |
| AU469 | X P | T | SNOW, (PDV_BOS & BOS_SET) or GREEN |
| AU470 | S P | T | FAITH_ON, NIGHT |
| AU471 | A P | T | FAITH_ON |
| AU472 | V P | E on(LOCCHANGE) | FAITH_ON, CITY:* |
| AU473 | L P | T | FAITH_ON, MORNING |
| AU474 | C P | T | FAITH_ON, MORNING |
| AU475 | U K I | E CAMP | AURI, TOLD, after:AU262, after:AU283 |
| AU476 | G S U | T | AURI, AURI_OOZE, NIGHT, after:AU298, after:AU386 |
| AU477 | L R P | T | FAITH_ON |
| AU478 | V X U | E CAMP | AURI, after:AU313, after:AU344 |
| AU479 | K A | T | FAITH_ON |
| AU480 | C I | T | CLEARNIGHT |
| AU481 | U P | T | AURI, TOLD, EVENING |

### Part 26 - Fallback (Luna neither Bosmer nor Breton)
Every row: `AURI`, `FALLBACK`.

| ID | Speakers | Type | Extra gates |
|---|---|---|---|
| AU482 | U P | T | (first fallback talk; the rest need after:AU482) |
| AU483 | U P | T | after:AU482 |
| AU484 | P U | T | FOREST |
| AU485 | U P | E CAMP | |
| AU486 | U P | T | |
| AU487 | P U | T | NIGHT, AURI_OOZE |
| AU488 | U P | E on(STATE) | SHRINE (64d) |
| AU489 | P U | E SPELLCAST (64) | |
| AU490 | P U | T | NIGHT, AURI_OOZE |
| AU491 | U P | E AFTERFIGHT | |
| AU492 | P U | E CAMP | AURI_OOZE |
| AU493 | I U | T | after:AU283 |
| AU494 | U P | T | NIGHT |
| AU495 | U P | E CAMP | |
| AU496 | U P | T | NIGHT, AURI_OOZE |
| AU497 | P U | T | NIGHT |
| AU498 | G U | T | after:AU298 |
| AU499 | P U | E on(LOCCHANGE) | (CITY:* or INN) |
| AU500 | U P | T | level >= 25 **[UNC: or 30+ days with Auri]** |
| AU501 | P U | E CAMP | |

### Part 27 - Auri's menu lines
- `EV-AURI-START-1..4`, `EV-AURI-NOTHING-1..8`, `EV-AURI-NOTNOW-1..4`: plug into the "What does everyone think?" system exactly like the other followers (TRIGGERS.md section 7). Auri becomes the 11th follower with that topic.
- `EV-AURI-FAITH-NOTNOW-1..2`: Auri's reply when "About my faith..." is chosen but `WorldQuiet()` or `Free(Auri)` blocks it (see `64 ...md` section 2, ask `AU_FAITH`).

## 3. Notes
- Luna speaks in 30 of 70 here. Across all 501 Auri talks she is in 238 (47%). In one playthrough Luna walks only one path, so the share she actually hears is lower (most path talks never play).
