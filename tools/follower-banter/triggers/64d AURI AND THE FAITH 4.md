# 64d AURI AND THE FAITH 4 - trigger rows (prefix AU, batch 4 = AU207-AU261, 55 talks)

Script: `C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS\64d AURI AND THE FAITH 4.txt`.
Uses codes from `triggers\64 ...md` (`AURI`, `PDV_BOS`, `PDV_BRE`, `BOS_SET`, `BRE_SET`, `TIER*`, `TOLD_BOS`, `TOLD_BRE`, `sint()`), `64b` (`OLDC`, `EXCH`, `BANDIT`, path flags), `64c` (`GREEN`, `KNIGHT`, `HIDDEN`, tradition flags).
Everything also obeys TRIGGERS.md section 2 (`WorldQuiet`) and section 3 (`Free`). **[UNC]** = check at build.

## 1. Build rule: path intros (applies to batches 1-3 too)

A path's "telling" talk (AU26/66/93/120, AU147/173/190) only plays if Auri hasn't been told ANY path yet (`!TOLD_BOS` / `!TOLD_BRE`). After a change, the change talk is the new path's introduction. So at build, every `after:<intro>` in batches 1-3 becomes an INTRO code:

| Code | = any of |
|---|---|
| `INTRO_LIVING` | after:AU26, after:AU207, after:AU208, after:AU214 (only when now LIVING) |
| `INTRO_OLDC` | after:AU66, after:AU209, after:AU210, after:AU214 (when now OLDC) |
| `INTRO_EXCH` | after:AU93, after:AU211, after:AU215, after:AU214 (when now EXCH) |
| `INTRO_BANDIT` | after:AU120, after:AU212, after:AU213, after:AU214 (when now BANDIT) |
| `INTRO_GREEN` | after:AU147, after:AU225 |
| `INTRO_KNIGHT` | after:AU173, after:AU227, after:AU229 |
| `INTRO_HIDDEN` | after:AU190, after:AU228, after:AU230 |

AU214 is a path-neutral intro: it unlocks whichever path Luna is on when it plays. Also, `TOLD_BOS` / `TOLD_BRE` count any of these.

## 2. New gate codes

| Code | Expression |
|---|---|
| flag `au_left_<p>` (p = living, oldc, exch, bandit, green, knight, hidden) | `set_on: on(STATE) & count("au_<p>") >= 1 & !<P>`, `clear_on: <P>` |
| `INTO(p)` | `flag("au_<p>") & polls_since("au_<p>") < 60 & count("au_<p>") == 1` and some `au_left_*` flag turned on in the last 60 polls (= a real switch, not the starting path) |
| `FROM(q)` | `polls_since("au_left_<q>") < 60` |
| `RETURN(p)` | `flag("au_<p>") & polls_since("au_<p>") < 60 & count("au_<p>") >= 2` |
| `BOS_CHANGES` | `count("au_left_living") + count("au_left_oldc") + count("au_left_exch") + count("au_left_bandit")` |
| `BRE_CHANGES` | `count("au_left_green") + count("au_left_knight") + count("au_left_hidden")` |
| `CHANGED_RECENT` | some `au_left_*` turned on in the last 120 polls |
| flag `au_t1` / `au_t2` / `au_t3` | level flags: `TIER1+` / `TIER2+` / `TIER3` (on while true). count() = times reached |
| flag `au_t0` | level flag: `glob(00945B:Devotion.esp) == 0 & count("au_t1") >= 1` (Distant after having been higher) |
| `SHRINE` | near a shrine activator **[UNC: keyword or formlist of shrine furniture]** |
| `TOLD` | `TOLD_BOS` or `TOLD_BRE` (on every row) |

Priority: a FROM-specific change talk (AU208, AU210, AU213, AU214, AU215, AU229, AU230) beats the generic INTO talk for the same switch; the generic one stays unplayed for a later switch.

## 3. Rows

### Part 12 - Changing roads
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU207 | P U | E on(STATE) | AURI, TOLD_BOS, INTO(living), not FROM(oldc) |
| AU208 | U P | E on(STATE) | AURI, TOLD_BOS, INTO(living) or RETURN(living), FROM(oldc) |
| AU209 | U P | E on(STATE) | AURI, TOLD_BOS, INTO(oldc), not FROM(bandit) |
| AU210 | U P | E on(STATE) | AURI, TOLD_BOS, INTO(oldc) or RETURN(oldc), FROM(bandit) |
| AU211 | U P | E on(STATE) | AURI, TOLD_BOS, INTO(exch), not FROM(oldc) |
| AU212 | U P | E on(STATE) | AURI, TOLD_BOS, INTO(bandit), not FROM(oldc) |
| AU213 | U P | E on(STATE) | AURI, TOLD_BOS, INTO(bandit) or RETURN(bandit), FROM(oldc) |
| AU214 | U P | E on(STATE) | AURI, TOLD_BOS, FROM(living), !LIVING (beats every generic INTO talk; it is the new path's intro) |
| AU215 | U P | E on(STATE) | AURI, TOLD_BOS, INTO(exch) or RETURN(exch), FROM(oldc) |
| AU216 | U P | E on(STATE) | AURI, TOLD_BOS, RETURN(living/oldc/exch/bandit), no FROM-specific talk unplayed for this switch |
| AU217 | U P | T | AURI, TOLD_BOS, BOS_CHANGES >= 3 |
| AU218 | U P | T | AURI, TOLD_BOS, BOS_CHANGES >= 1, NIGHT |
| AU219 | K P | T | AURI, TOLD, CHANGED_RECENT |
| AU220 | X P | T | AURI, TOLD, CHANGED_RECENT |
| AU221 | L P | T | AURI, TOLD, CHANGED_RECENT |
| AU222 | G U | T | AURI, TOLD, CHANGED_RECENT |
| AU223 | I P | T | AURI, TOLD, CHANGED_RECENT |
| AU224 | S P | T | AURI, TOLD, CHANGED_RECENT |
| AU225 | U P | E on(STATE) | AURI, TOLD_BRE, INTO(green) or RETURN(green) |
| AU226 | U P | E on(STATE) | AURI, TOLD_BRE, FROM(green), !GREEN |
| AU227 | U P | E on(STATE) | AURI, TOLD_BRE, INTO(knight), not FROM(hidden) |
| AU228 | U P | E on(STATE) | AURI, TOLD_BRE, INTO(hidden), not FROM(knight) |
| AU229 | U P | E on(STATE) | AURI, TOLD_BRE, INTO(knight) or RETURN(knight), FROM(hidden) |
| AU230 | U P | E on(STATE) | AURI, TOLD_BRE, INTO(hidden) or RETURN(hidden), FROM(knight) |
| AU231 | U P | T | AURI, TOLD_BRE, BRE_CHANGES >= 2 |

Note: AU226 (leaving Green Way) and the INTO talk for the new tradition may both be due; play AU226 first, the INTO talk on a later poll (normal timer spacing).

### Part 13 - Rising and drifting
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU232 | U P | E on(STATE) | AURI, TOLD, flag("au_t1") & count("au_t1") == 1 & polls_since("au_t1") < 120 |
| AU233 | U P | E CAMP | AURI, TOLD, TIER1+ |
| AU234 | U P | E on(STATE) | AURI, TOLD, flag("au_t2") & count("au_t2") == 1 & polls_since("au_t2") < 120 |
| AU235 | U P | T | AURI, TOLD, TIER2+, NIGHT, after:AU234 |
| AU236 | U P | E on(STATE) | AURI, TOLD, flag("au_t0") & count("au_t0") == 1 & polls_since("au_t0") < 120 |
| AU237 | U P | T | AURI, TOLD, flag("au_t0") & hours_since("au_t0") >= 168, MORNING, after:AU236 |
| AU238 | K U | T | AURI, TOLD, flag("au_t0"), after:AU236 |
| AU239 | U P | E on(STATE) | AURI, TOLD, count("au_t3") >= 1 & !TIER3 & polls_since("au_t3") > 0 (first drop from Devoted; controller stamps the drop poll) **[UNC: needs a "turned off" stamp; else flag au_t3_lost set_on !TIER3 & count("au_t3")>=1]** |
| AU240 | U P | E on(STATE) | AURI, TOLD, flag("au_t1") & count("au_t1") == 2 & polls_since("au_t1") < 120 |
| AU241 | U P | E on(STATE) | AURI, TOLD, flag("au_t3") & count("au_t3") == 2 & polls_since("au_t3") < 120 |
| AU242 | P U | T | AURI, TOLD, MORNING |
| AU243 | A U | T | AURI, TOLD, TIER1+ |
| AU244 | R U | T | AURI, TOLD, TIER2+ |
| AU245 | X U | T | AURI, TOLD, TIER2+ |
| AU246 | V U | T | AURI, TOLD, TIER2+ |
| AU247 | C U | T | AURI, TOLD, TIER2+, MORNING |
| AU248 | L U | T | AURI, TOLD, TIER2+ |
| AU249 | G U | T | AURI, TOLD, TIER2+ |
| AU250 | I U | T | AURI, TOLD, TIER2+ |
| AU251 | S U | T | AURI, TOLD, TIER2+ |
| AU252 | K U | T | AURI, TOLD, TIER2+, MORNING, K_CRUSH (Luna oblivious) |
| AU253 | U P | T | AURI, TOLD_BOS, PDV_BOS, TIER2+, MORNING |
| AU254 | U P | T | AURI, TOLD_BRE, PDV_BRE, TIER2+, MORNING |
| AU255 | U P | T | AURI, TOLD, TIER3, NIGHT, after any of AU60/AU90/AU115/AU142/AU170/AU187/AU205 |
| AU256 | U P | T | AURI, TOLD_BRE, PDV_BRE, flag("au_t0") |
| AU257 | U P | T | AURI, TOLD_BOS, PDV_BOS, flag("au_t0") |
| AU258 | U P | E on(STATE) | AURI, TOLD, TIER1+, SHRINE |
| AU259 | K G U | E CAMP | AURI, TOLD, TIER2+ |
| AU260 | U P | T | AURI, TOLD, TIER3, MORNING, after any of AU60/AU90/AU115/AU142/AU170/AU187/AU205 |
| AU261 | U P | E on(STATE) | AURI, TOLD, flag("au_t1") & count("au_t1") >= 3 & polls_since("au_t1") < 120, MORNING |

## 4. Notes
- Devotion's 7-day lockout between changes keeps Part 12 rare.
- Tier talks depend on `PDV_GLO_ActiveTier` following Luna's path; still **[UNC]** until checked in game (see 64 and 64c).
