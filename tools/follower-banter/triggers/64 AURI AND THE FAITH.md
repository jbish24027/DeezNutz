# 64 AURI AND THE FAITH - trigger rows (prefix AU, batch 1 = AU1-AU65, 65 talks)

Script: `C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS\64 AURI AND THE FAITH.txt`.
Plan: `D:\1. MOD STUFF\authoria-repo\notes\characters-and-voice\FOLLOWER BANTER - AURI AND BOSMER FAITH PLAN 2026-10-30.md`.
Sources: `STYLE-GUIDE.md`, `TRIGGERS.md` sections 2-4, `research\bibles\auri.md`, `research\content\devotion_read_points.md`.
Everything also obeys TRIGGERS.md section 2 (`WorldQuiet`) and section 3 (`Free`). Marks: **[UNC]** = unconfirmed, check at build.

Speakers: K Kaidan, G Gore, V Val, R Remi, X Xelzaz, I Inigo, L Lucien, C Redcap, S Serana, A Ashe, **U Auri (new)**, P Luna.
Type: T = timer, E = event.

## 1. New things the build needs

- **New speaker Auri.** Shorthand `Auri` = her actor ref `3139C8:018Auri.esp` **[UNC: confirm ref vs base NPC at build]**. Add to the cast list, `Free()` and `follows()`. Voice = OmniVoice clone from her EVR lines (GENTLE MODE runs).
- **New gate atom `sint("key")`** = `StorageUtil.GetIntValue(None, key, -1)` (PapyrusUtil). Controller + compile_gates change. Needed for SetupComplete and the Breton tradition.
- Devotion is a soft read: every row also needs `plugin("Devotion.esp")`. No master.

## 2. Gate codes (new)

| Code | Expression |
|---|---|
| `AURI` | `follows(Auri)` (on every row) |
| `PDV_BOS` | `plugin("Devotion.esp") & glob(02C5C6:Devotion.esp) == 4` |
| `PDV_BRE` | `plugin("Devotion.esp") & glob(02C5C6:Devotion.esp) == 2` |
| `BOS_SET` | `sint("PDV.Bosmer.SetupComplete") == 1` |
| `BRE_SET` | `sint("PDV.Breton.SetupComplete") == 1` |
| `LIVING` | `PDV_BOS & BOS_SET & glob(0499D1:Devotion.esp) == 1` |
| `TIER1+` / `TIER2+` / `TIER3` | `glob(00945B:Devotion.esp) >= 1` / `>= 2` / `== 3` (0 Distant, 1 Observant, 2 Faithful, 3 Devoted) **[UNC: in-game check that the active-tier global follows Y'ffre for the Living Story]** |
| flag `au_bos_chosen` | `set_on: on(STATE) & PDV_BOS & BOS_SET`, sticky |
| flag `au_bre_chosen` | `set_on: on(STATE) & PDV_BRE & BRE_SET`, sticky |
| flag `au_living` | `set_on: on(STATE) & LIVING`, `clear_on: !LIVING` (count() later feeds path-change talks) |
| flag `au_devoted` | `set_on: on(STATE) & LIVING & TIER3`, `clear_on: !(LIVING & TIER3)` |
| `TOLD_BOS` | any of after:AU26, after:AU66, after:AU93, after:AU120 (Luna has told Auri her Bosmer path) |
| `TOLD_BRE` | any of after:AU147, after:AU173, after:AU190 (Luna has told Auri her Breton tradition) |
| ask `AU_FAITH` | NEW player dialogue option on Auri only, text "About my faith..." (Luna's first line of the talk is the menu text; Eleonora voices it). Visible when Auri is Free and following, Luna's path/tradition is set (BOS_SET or BRE_SET), and that path's first talk has not played. Choosing it plays that path's first talk at once (AU26/66/93/120 by Bosmer path, AU147/173/190 by Breton tradition). Obeys WorldQuiet(); if blocked, Auri gives a "not now" line (to be written with her ask lines in the cast batch). |
| flag `au_told_wait` | `set_on: on(STATE) & AURI & (BOS_SET or BRE_SET)`, sticky. Fallback: a path's first talk also fires on its own as a T talk once `hours_since("au_told_wait") >= 48` (two game days with Auri), so it isn't lost if you never ask. |
| `FALKREATH_WOODS` | exterior & `inloc(FalkreathHoldLocation)` **[UNC: look up FormID]** |
| `REACH` | `inloc(ReachHoldLocation)` **[UNC: look up FormID]** |
| `GRAVE` | `near` a barrow/grave marker, or `loctype(LocTypeDraugrCrypt)` on LOCCHANGE as fallback **[UNC]** |
| `THISTLEFOOT` | Auri's mount loaded within 2000 units **[UNC: find the antelope's base NPC in 018Auri.esp]** |
| `CITYLEAVE` | `on(LOCCHANGE)` & previous location a hold capital **[UNC: or use CITY:* arrival instead]** |
| `SPELLCAST` | `on(NEW,"player cast a spell")` **[UNC: fallback = T talk]** |

Existing codes used: `INN`, `CAMP`, `NIGHT`, `CAVE`, `DWEMER`, `HOUSE`, `AFTERFIGHT:bandit`, `AFTERFIGHT:troll`, `K_CRUSH`, `after:X`.

## 3. Rows

### Part 1 - Luna the Bosmer
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU1 | U P | T | AURI, PDV_BOS (first AU talk for a Bosmer; all other Part 1 rows need after:AU1) |
| AU2 | U P | T | AURI, PDV_BOS, after:AU1 |
| AU3 | U P | T | AURI, PDV_BOS, BOS_SET, !TOLD_BOS, after:AU1 (hint that Auri wants to know; nudges the ask) |
| AU4 | K U P | E CAMP | AURI, PDV_BOS, after:AU1 |
| AU5 | U P R | T | AURI, PDV_BOS, after:AU1 |
| AU6 | U P | E CITYLEAVE | AURI, PDV_BOS, after:AU1 |
| AU7 | U P | E on(LOCCHANGE) | AURI, PDV_BOS, FALKREATH_WOODS, after:AU1 |
| AU8 | V U | T | AURI, PDV_BOS, after:AU1 |
| AU9 | U P | T | AURI, PDV_BOS, after:AU2 |
| AU10 | U P | T | AURI, PDV_BOS, NIGHT, after:AU1 |
| AU11 | U P | T | AURI, PDV_BOS, after:AU1 |
| AU12 | K U | T | AURI, PDV_BOS, after:AU1 |
| AU13 | U P | T | AURI, PDV_BOS, THISTLEFOOT, after:AU1 |
| AU14 | U P | T | AURI, PDV_BOS, TOLD_BOS |

### Part 2 - Luna the Breton
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU15 | U P | T | AURI, PDV_BRE (first AU talk for a Breton; all other Part 2 rows need after:AU15) |
| AU16 | L U P | T | AURI, PDV_BRE, after:AU15 |
| AU17 | U P | T | AURI, PDV_BRE, exterior, after:AU15 |
| AU18 | U P | T | AURI, PDV_BRE, BRE_SET, !TOLD_BRE, after:AU15 (hint; nudges the ask) |
| AU19 | K U P | T | AURI, PDV_BRE, after:AU15 |
| AU20 | U P | E SPELLCAST | AURI, PDV_BRE, after:AU15 |
| AU21 | U P X | E on(LOCCHANGE) | AURI, PDV_BRE, REACH, after:AU15 |
| AU22 | U P | T | AURI, PDV_BRE, NIGHT, after:AU15 |
| AU23 | U R P | T | AURI, PDV_BRE, after:AU15 |
| AU24 | U P | T | AURI, PDV_BRE, TOLD_BRE |
| AU25 | I U | T | AURI, PDV_BRE, after:AU15 |

### Part 3 - Living Story: first steps
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU26 | P U | ASK AU_FAITH, else T | AURI, LIVING, after:AU1; fallback T needs hours_since("au_told_wait") >= 48 (first Living Story talk; all Parts 3-5 rows need after:AU26) |
| AU27 | U P | T | AURI, LIVING, after:AU26 |
| AU28 | U P | E on(LOCCHANGE) | AURI, LIVING, CAVE, after:AU26 |
| AU29 | U P | T | AURI, LIVING, after:AU2, after:AU26 |
| AU30 | U P | T | AURI, LIVING, after:AU29 |
| AU31 | U P | T | AURI, LIVING, NIGHT, after:AU26 |
| AU32 | U P | T | AURI, LIVING, after:AU30 |
| AU33 | U P | T | AURI, LIVING, TIER1+, after:AU26 |
| AU34 | U P | E on(LOCCHANGE) | AURI, LIVING, INN, after:AU26 |
| AU35 | U P | E on(LOCCHANGE) | AURI, LIVING, GRAVE, after:AU31 |
| AU36 | U P | E CAMP+NIGHT | AURI, LIVING, after:AU26 |
| AU37 | U P | T | AURI, LIVING, TIER1+, after:AU31 |
| AU38 | U P | T | AURI, LIVING, 3+ followers in the party, after:AU26 |
| AU39 | U P | E AFTERFIGHT:bandit | AURI, LIVING, after:AU26 |
| AU40 | U P | T | AURI, LIVING, after:AU26 |
| AU41 | U P | T | AURI, LIVING, TIER1+, after:AU26 |

### Part 4 - Living Story: the party
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU42 | K U | T | AURI, LIVING, after:AU26 |
| AU43 | I U | T | AURI, LIVING, after:AU26 |
| AU44 | L U P | T | AURI, LIVING, after:AU26 |
| AU45 | G U | T | AURI, LIVING, after:AU26 |
| AU46 | U C | E CAMP | AURI, LIVING, after:AU26 |
| AU47 | U X | T | AURI, LIVING, after:AU26 |
| AU48 | U R | E on(LOCCHANGE) | AURI, LIVING, DWEMER, after:AU26 |
| AU49 | V U P | T | AURI, LIVING, after:AU26 |
| AU50 | U S | T | AURI, LIVING, NIGHT, after:AU26 |
| AU51 | A U | T | AURI, LIVING, after:AU26 |
| AU52 | U G K | E CAMP+NIGHT | AURI, LIVING, after:AU26 |
| AU53 | K U | T | AURI, LIVING, K_CRUSH, after:AU42 (Luna does not speak; she is oblivious) |
| AU54 | V R U | E AFTERFIGHT:troll | AURI, LIVING, after:AU26 |
| AU55 | K U P | T | AURI, LIVING, after:AU42 |

### Part 5 - Faithful and Devoted
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU56 | P U | T | AURI, LIVING, TIER2+, after:AU29 |
| AU57 | U P | T | AURI, LIVING, TIER2+, NIGHT, after:AU37 |
| AU58 | U P | T | AURI, LIVING, TIER2+, after:AU35 |
| AU59 | U P | T | AURI, LIVING, TIER2+, after:AU26 |
| AU60 | U P | E on(STATE) | AURI, flag("au_devoted"), after:AU26 |
| AU61 | P U | T | AURI, LIVING, TIER3, after:AU33, after:AU60 |
| AU62 | K G U | T | AURI, LIVING, TIER3, after:AU60 |
| AU63 | U P | T | AURI, LIVING, TIER3, NIGHT, after:AU61 |
| AU64 | I U | T | AURI, LIVING, TIER3, after:AU60 |
| AU65 | U P | E on(LOCCHANGE) | AURI, LIVING, TIER2+, HOUSE, after:AU27 |

## 4. Notes
- Part 1 talks keep playing after Luna changes path (they're about race, not path). Parts 3-5 stop while she's off the Living Story (`LIVING` fails); path-change talks come in a later batch.
- AU60 is the payoff. If the active-tier global turns out not to track the Living Story, fall back to the StorageUtil standing value **[UNC]**.
- Luna speaks in 49 of 65 (this batch is her own faith; Part F balances the whole addition).
