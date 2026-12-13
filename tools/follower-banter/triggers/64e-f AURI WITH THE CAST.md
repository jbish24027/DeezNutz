# 64e + 64f AURI WITH THE CAST - trigger rows (prefix AU, batch 5 = AU262-AU431, 170 talks)

Scripts: `C:\1. AUTHORIA\Notes and Files\FOLLOWER BANTER SCRIPTS\64e AURI WITH THE CAST 1.txt` (AU262-AU343) and `64f AURI WITH THE CAST 2.txt` (AU344-AU431).
Speaker U = Auri (see `triggers\64 AURI AND THE FAITH.md` section 1). Everything also obeys TRIGGERS.md section 2 (`WorldQuiet`) and section 3 (`Free` for EVERY speaker).
**No Devotion gates in this batch.** Every row needs `AURI` plus each other speaker following. **[UNC]** = check at build.

## 1. Chain rule (TRIGGERS.md "meets")
Each pair's first talk must play before that pair's other talks: Kaidan AU262, Inigo AU283, Gore AU298, Val AU313, Remi AU329, Xelzaz AU344, Lucien AU358, Redcap AU372, Serana AU386, Ashe AU400.
Group talks (Part 24) need the first talk of every Auri pair in them.

## 2. Gate codes used
Existing (TRIGGERS.md section 4 and the per-file sheets): `K_CRUSH`, `K_TOG`, `K_TOG+`, `K_LOVE+`, `K_MAR`, `K_ANY`, `VAL_FATHIS`, `LUC_ADMIT`, `RC_HOMESICK`, `ASHE_REVEAL` (Ashe showed Luna her father's workshop **[UNC: confirm this is the workshop code]**), `A_ANY` (Ashe has feelings for Luna), `DG_SCROLL_CARRIED`, `DG_CAIRN_BACK`, `CAMP`, `NIGHT`, `PREDAWN`, `MORNING`, `CLEARNIGHT`, `RAIN`, `SNOW`, `INN`, `CITY:*`, `CITYLEAVE` (64), `CAVE`, `DWEMER`, `CRYPT`, `FALMER`, `WATER`, `COAST`, `AFTERFIGHT[:class]`, `THISTLEFOOT` (64), `FOREST` (64b).
New:

| Code | Expression |
|---|---|
| `AUTUMN` | `month in [7,8,9]` (Hearthfire, Frostfall, Sun's Dusk) |
| `SUNNY` | exterior & `pleasant` & `hour in 8..17` |
| `EVENING` | `hour in 17..20` (also in 64c) |
| `MARSH` | `inloc(HjaalmarchHoldLocation)` exterior, or Morthal swamp cells **[UNC: look up]** |
| `LOTD_GALLERY` | `inloc(<Dragonborn Gallery location>)` **[UNC: see 11 LOTD.md]** |
| `VAL_MORA_OPEN` | `!completed(Val005)` (Val still says "Mora and I have history") |
| `DG_JOINED` | Luna has joined the Dawnguard **[UNC: see 20 DAWNGUARD.md]** |
| `REMY_MET` | Luna has met Remy in Ashe's story **[UNC: find the stage in Ashe's mod]** |
| `AURI_FIRE_TOLD` | Auri has told her sister story in her own mod (`5FC0DB` tree done) **[UNC: find the quest/stage in 018Auri.esp]** |
| `SPIDER` | `AFTERFIGHT` with a frostbite spider (race) |
| `NECRO` | `AFTERFIGHT:necromancer` |
| `SNEAK` | `sneaking` (allowed for AU269 only, like A9) |

## 3. Rows

### 64e
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU262 | U K | T | AURI (Kaidan meets) |
| AU263 | U K | T | K_CRUSH, after:AU262 (Luna not a speaker) |
| AU264 | U K | T | K_CRUSH, after:AU263 |
| AU265 | K U | E CAMP | K_CRUSH, after:AU263 |
| AU266 | U K | E on(STATE) | K_TOG, first poll after K_TOG turns on (flag `au_ktog`, polls_since < 120), after:AU262 |
| AU267 | U K | T | K_TOG+, after:AU266 |
| AU268 | K U | E CAMP | after:AU262 |
| AU269 | U K | E SNEAK, else T | after:AU262 |
| AU270 | K U | T | after:AU262 |
| AU271 | U K | T | (RAIN or SNOW), after:AU262 |
| AU272 | U K | T | PREDAWN, after:AU262 |
| AU273 | K U | T | THISTLEFOOT, after:AU262 |
| AU274 | U K | E AFTERFIGHT:Thalmor | after:AU262 |
| AU275 | U K | T | NIGHT, after:AU262 (no cult content; tattoo only) |
| AU276 | U K | T | after:AU262 |
| AU277 | U K | T | AUTUMN, exterior, after:AU262 |
| AU278 | K U | E AFTERFIGHT | after:AU262 |
| AU279 | U K | E on(STATE) | RAIN, exterior, after:AU262 |
| AU280 | U K | T | K_LOVE+, after:AU266 |
| AU281 | U K | T | K_MAR, after:AU280 |
| AU282 | K U | T | after:AU262 |
| AU283 | I U | T | (Inigo meets) |
| AU284 | I U | E SPIDER | after:AU283 |
| AU285 | U I | T | NIGHT, after:AU283 |
| AU286 | U I | E CAMP | after:AU283 |
| AU287 | U I | T | NIGHT, exterior, after:AU283 |
| AU288 | I U | E AFTERFIGHT:animal | after:AU283 |
| AU289 | U I | E CAMP+NIGHT | after:AU283 |
| AU290 | U I | T | after:AU283 |
| AU291 | I U | T | CLEARNIGHT, after:AU283 |
| AU292 | U I | T | SNOW, after:AU283 |
| AU293 | I U | T | MORNING, after:AU283 |
| AU294 | I U | E CAMP | after:AU283 |
| AU295 | I U | T | WATER, after:AU283 |
| AU296 | U I | E COMBAT | after:AU283 (bark) |
| AU297 | I U | T | after:AU283 |
| AU298 | G U | T | (Gore meets) |
| AU299 | U G | T | after:AU298 |
| AU300 | U G | E CAMP | after:AU298 |
| AU301 | G U | T | NIGHT, after:AU298 |
| AU302 | U G | T | after:AU298 |
| AU303 | U G | T | after:AU298 |
| AU304 | G U | E on(LOCCHANGE) | INN, after:AU298 |
| AU305 | G U | E AFTERFIGHT:troll | after:AU298 |
| AU306 | G U | T | THISTLEFOOT, after:AU298 |
| AU307 | U G | T | after:AU298 |
| AU308 | U G | T | exterior, not CITY, after:AU298 |
| AU309 | G U | T | WATER, after:AU298 |
| AU310 | G U | T | after:AU298 |
| AU311 | G U | E AFTERFIGHT | after:AU298 |
| AU312 | G U | T | MORNING, after:AU298 |
| AU313 | V U | T | (Val meets) |
| AU314 | U V | T | after:AU313 |
| AU315 | U V | E on(LOCCHANGE) | CITY:*, after:AU313 |
| AU316 | U V | T | after:AU313 |
| AU317 | V U | E CAMP | MORNING, after:AU313 |
| AU318 | U V | T | (COAST or WATER), after:AU313 |
| AU319 | V U | E AFTERFIGHT | after:AU313 |
| AU320 | U V | T | after:AU313 |
| AU321 | U V | T | NIGHT, after:AU313 |
| AU322 | U V | T | NIGHT, VAL_FATHIS, after:AU313 |
| AU323 | U V | T | VAL_MORA_OPEN, after:AU313 |
| AU324 | V U | T | after:AU313 |
| AU325 | V U | E on(LOCCHANGE) | INN, after:AU313 |
| AU326 | V U | E CITYLEAVE | after:AU313 |
| AU327 | V U | T | NIGHT, after:AU313 |
| AU328 | V U | E CAMP | after:AU314 |
| AU329 | R U | T | (Remi pair first talk) |
| AU330 | U R | T | after:AU329 (Scrap must be out **[UNC]**) |
| AU331 | R U | E CAMP | after:AU329 |
| AU332 | U R | T | after:AU329 |
| AU333 | R U | E on(LOCCHANGE) | (DWEMER or CAVE), after:AU329 |
| AU334 | U R | T | after:AU329 |
| AU335 | U R | E on(LOCCHANGE) | CITY:*, after:AU329 |
| AU336 | U R | E on(LOCCHANGE) | DWEMER, after:AU329 |
| AU337 | R U | T | K_CRUSH, after:AU329 (Luna not a speaker) |
| AU338 | U R | E CAMP | after:AU329 |
| AU339 | U R | E on(STATE) | RAIN, exterior, after:AU329 |
| AU340 | U R | E CAMP+NIGHT | after:AU329 |
| AU341 | R U | E NECRO | after:AU329 |
| AU342 | U R | T | AUTUMN, exterior, after:AU329 |
| AU343 | R U | T | DWEMER, after:AU336 |

### 64f
| ID | Speakers | Type | Gates |
|---|---|---|---|
| AU344 | U X | T | SNOW (fallback: any T after 3 days with both) (Xelzaz pair first talk) |
| AU345 | U X | T | after:AU344 |
| AU346 | U X | T | after:AU344 |
| AU347 | U X | E CAMP | after:AU344 (Roovi out **[UNC]**) |
| AU348 | X U | T | after:AU344 |
| AU349 | U X | T | NIGHT, after:AU344 |
| AU350 | X U | E AFTERFIGHT (necromancer or undead) | after:AU344 |
| AU351 | X U | T | after:AU344 |
| AU352 | U X | T | CLEARNIGHT, after:AU344 |
| AU353 | U X | T | NIGHT, AURI_FIRE_TOLD, after:AU344 |
| AU354 | X U | T | after:AU344 |
| AU355 | U X | T | SUNNY, after:AU344 |
| AU356 | U X | T | MARSH, after:AU344 |
| AU357 | X U | E CAMP | after:AU344 |
| AU358 | L U | T | (Lucien pair first talk) |
| AU359 | L U | T | THISTLEFOOT, after:AU358 |
| AU360 | U L | T | LUC_ADMIT, after:AU358 |
| AU361 | L U | E on(LOCCHANGE) | CRYPT, after:AU358 |
| AU362 | U L | T | after:AU358 |
| AU363 | U L | T | after:AU358 |
| AU364 | U L | E CAMP | after:AU358 |
| AU365 | L U | E AFTERFIGHT | after:AU358 |
| AU366 | L U | E on(LOCCHANGE) | LOTD_GALLERY, after:AU358 |
| AU367 | L U | T | NIGHT, after:AU358 |
| AU368 | L U | T | after:AU358 |
| AU369 | L U | T | after:AU358 |
| AU370 | L U | E CAMP | after:AU358 |
| AU371 | L U | E on(LOCCHANGE) | FALMER, after:AU358 |
| AU372 | C U | T | (Redcap meets) |
| AU373 | U C | T | after:AU372 |
| AU374 | C U | T | exterior, not CITY, after:AU372 |
| AU375 | C U | T | TOLD_BRE & (after:AU147 or after:AU190 or after:AU225 or after:AU228), after:AU372 |
| AU376 | C U | E AFTERFIGHT:Thalmor | after:AU372 |
| AU377 | U C | E CAMP | after:AU372 |
| AU378 | C U | T | THISTLEFOOT, after:AU372 |
| AU379 | U C | E CAMP | after:AU372 |
| AU380 | U C | T | FOREST, after:AU372 |
| AU381 | C U | T | RC_HOMESICK, after:AU372 |
| AU382 | C U | E AFTERFIGHT:bandit | after:AU372 |
| AU383 | C U | T | after:AU372 |
| AU384 | C U | E CAMP | after:AU372 |
| AU385 | U C | T | after:AU373 |
| AU386 | U S | T | SUNNY (Serana pair first talk; fallback any T) |
| AU387 | U S | T | EVENING, after:AU386 |
| AU388 | U S | T | NIGHT, after:AU386 |
| AU389 | S U | E CAMP+NIGHT | after:AU386 |
| AU390 | U S | T | DG_SCROLL_CARRIED, after:AU386 |
| AU391 | U S | E CAMP | after:AU386 |
| AU392 | S U | T | PREDAWN, after:AU386 |
| AU393 | S U | E CAMP | after:AU386 |
| AU394 | U S | T | DG_JOINED, after:AU386 |
| AU395 | U S | T | NIGHT, after:AU386 |
| AU396 | S U | T | NIGHT, DG_CAIRN_BACK, after:AU386 |
| AU397 | S U | T | NIGHT, after:AU386 |
| AU398 | U S | E CAMP | after:AU386 |
| AU399 | S U | T | NIGHT, exterior, after:AU386 |
| AU400 | A U | T | (Ashe meets) |
| AU401 | A U | E AFTERFIGHT | after:AU400 |
| AU402 | A U | E CAMP | after:AU400 |
| AU403 | A U | T | NIGHT, after:AU400 |
| AU404 | U A | T | REMY_MET, after:AU400 |
| AU405 | U A | T | ASHE_REVEAL, after:AU400 |
| AU406 | U A | T | after:AU400 |
| AU407 | A U | T | THISTLEFOOT, after:AU400 |
| AU408 | U A | T | SNOW, after:AU400 |
| AU409 | A U | T | after:AU400 |
| AU410 | U A | T | A_ANY, after:AU400 |
| AU411 | A U | E CAMP | MORNING, after:AU400 |
| AU412 | A U | T | FOREST, after:AU400 |
| AU413 | A U | T | after:AU400 |
| AU414 | G K U | E AFTERFIGHT:animal | after:AU262, after:AU298 |
| AU415 | V R U | E CITYLEAVE | after:AU313, after:AU329 |
| AU416 | S X U | E CAMP+NIGHT | after:AU344, after:AU386 |
| AU417 | L R U | E on(LOCCHANGE) | DWEMER, after:AU329, after:AU358 |
| AU418 | I K U | E CAMP | after:AU262, after:AU283 |
| AU419 | U G C | T | after:AU298, after:AU372 |
| AU420 | A L U | T | after:AU358, after:AU400 |
| AU421 | K S U | E CAMP | after:AU262, after:AU386 |
| AU422 | X U I | T | SNOW, after:AU283, after:AU344 |
| AU423 | V K U | E on(LOCCHANGE) | CITY:*, after:AU262, after:AU313 |
| AU424 | R S U | E CAMP | K_ANY, after:AU329, after:AU386 |
| AU425 | G L U | E CAMP | after:AU298, after:AU358 |
| AU426 | C V U | T | after:AU313, after:AU372 |
| AU427 | A X U | E CAMP | after:AU344, after:AU400 |
| AU428 | U L I | E CAMP | after:AU283, after:AU358 |
| AU429 | U K P | T | after:AU262 (Luna speaks; any romance stage) |
| AU430 | G I U | T | after:AU283, after:AU298 |
| AU431 | R X U | T | after:AU329, after:AU344 |

## 4. Notes
- Luna speaks in 1 of 170 (AU429). This batch balances the faith batches (Luna ~78% there).
- Auri needs her own lines for the "What does everyone think?" option (4 START, 8 NOTHING NEW, 4 NOT NOW), plus the "not now" line for the "About my faith..." option. Still owed; small, can ride along with the last batch.
