# Banter gate language (build step 1)

Every gate, code, quiet rule and event in the trigger files is translated into ONE expression in this small language.
The generator (step 2) compiles it to data the controller script evaluates. Anything that cannot be written in it is
`todo("why")`. Never invent a FormID or a stage: look it up (`lookup.py`, or houseCARL `housecarl_records`).

## Records
Write a record as its plugin-qualified FormID `XXXXXX:Plugin.esp` (6 hex digits, the DEFINING plugin, from lookup.py
or housecarl_records). Follower shorthands are allowed: `Kaidan Gore Val Remi Xelzaz Inigo Lucien Redcap Serana Ashe`
(the follower's actor) and `player`.

## Atoms
| Atom | Meaning |
|---|---|
| `done(Q,n)` | GetStageDone Q n |
| `stage(Q)` | current stage (number; use with comparisons) |
| `running(Q)` / `completed(Q)` | quest running / completed |
| `glob(G)` | global value (number) |
| `rank(A,F)` | faction rank of actor A in faction F (-2 = not in faction); `infac(A,F)` = in faction |
| `dead(N)` | NPC is dead. N = NPC_ base FormID (unique NPC) or a placed ref FormID |
| `disabled(R)` | ref disabled |
| `inloc(L)` | player in location L or a child of it |
| `loctype(K)` | player's current location (or a parent) has location keyword K (e.g. LocTypeInn 01CB87:Skyrim.esm) |
| `ws(W)` | player in worldspace W |
| `cell(C)` | player in cell C |
| `interior` / `exterior` | player cell type |
| `near(R,d)` | player within d units of placed ref R |
| `nearnpc(N,d)` | a loaded live actor of base NPC N within d units |
| `nearkw(K,d)` | a loaded live actor with keyword or race K within d units (critters, giants...) |
| `follows(X)` | follower X is in the party (Free() is checked separately; use this only for "X also following") |
| `item(F)` | player item count of F (number) |
| `spell(S)` | player has spell/shout S |
| `haskw(A,K)` | actor A has keyword K (incl. worn armour keywords) / `race(A,R)` |
| `av(A,"Name")` | actor value (number), e.g. `av(player,"Health")` percent use `avpct` |
| `avpct(A,"Health")` | actor value percent 0..1 |
| `rain` `snow` `pleasant` `cloudy` | current weather classification |
| `weather(W)` | current weather is W |
| `wind` | GetWindSpeed 0..1 |
| `hour` `month` `day` | game time (month 0 = Morning Star, day 1-based) |
| `sneaking` `riding` `swimming` `sleeping` `vampire` `werewolf` | player state |
| `level` | player level |
| `plugin("X.esp")` | plugin loaded |
| `flag("name")` | controller flag set earlier (see "flags" below) |
| `count("name")` | controller counter; for a flag name, how many times that flag has turned on |
| `hours_since("name")` | game hours since a flag was set |
| `polls_since("name")` | 60-second polls since the flag last turned on (-1 = never) |
| `played(ID)` | talk ID already played |
| `code(NAME)` | another gate code (from this or another trigger file) |
| `todo("reason")` | cannot be expressed; says why |

Operators: `&` `|` `!` `( )`, comparisons `== != >= <= > <`, range `a..b` (inclusive) as `stage(Q) in 5..24`,
set `x in [1,2,3]`. Example: `stage(06D900:0Kaidan.esp) in 5..49 & !(stage(06D900:0Kaidan.esp) in [37,42])`.

## Events
`T` talks have `event: null`. `E` talks have an event expression made of ONE trigger plus optional state conditions:
- **Engine/edge triggers** (the controller hooks these): `on(LOCCHANGE)` (entered a new location; add `inloc(...)`/
  `loctype(...)` as conditions), `on(FIRSTVISIT,L)` (first time ever in L), `on(AFTERFIGHT[,"class"])` (8 s after player
  combat ends; class = `dragon draugr bandit Thalmor vampire spider troll giant falmer dwemer hagraven necromancer dremora
  undead animal werewolf` or a race/faction FormID), `on(COMBAT[,"class"])` (in-fight bark; scene must not end on combat),
  `on(STAGE,Q,n)` (quest stage n just set), `on(ITEM,F)` (player picked up F; F may be a FormList), `on(READ,B)`,
  `on(SOUL)` (dragon soul absorbed), `on(SHOUT)` (player shouted), `on(SLEEP)` (woke up), `on(CRAFT,"smith|alchemy|enchant|cook")`,
  `on(SPELL,S)` (learned), `on(LEVELUP)`, `on(JAILOUT)`, `on(FASTTRAVEL)`, `on(HIT_LOW)` (player health fell below 25%
  during the fight; pair with AFTERFIGHT as `on(AFTERFIGHT) & flag("lowhp_fight")`), `on(MOUNT)`, `on(DISMOUNT)`,
  `on(WAIT)` (waited 1+ h), `on(TRANSFORM)`, `on(BOUNTY)`, `on(PICKPOCKET)`, `on(KILL,"class")`.
- **State triggers** (everything else: CAMP, INN, NIGHT, RAIN, CITY:X, LOC:X, WILD, WATER, HOUSE...): write
  `on(STATE)` plus the condition. The controller fires the talk on the poll where the condition has just become true.
  Example `E CAMP+NIGHT` -> `on(STATE) & code(CAMP) & code(NIGHT)`.
- Need another hook? Use `on(NEW,"what")` and list it in `new_events`.

## Flags
If a gate needs remembered history ("first time", "seen this winter", "last fight had a troll"), use `flag("x")` and add
a `flags` entry saying exactly when the controller sets it: `{"name":"x","set_on":"<event expr>","clear_on":"<expr or null>"}`.
A `set_on` that names a state (`on(STATE) & ...`, `on(NEW,"WS_ENTER:...")`, `on(NEW,"OBJ_DONE:...")`) is checked on every
60-s poll and is sticky unless `clear_on` is given (a plain state expression such as `!ws(...)`, also checked each poll).
A `set_on` with no `on(...)` is a plain level: on while true, off when false. Every flag counts how often it turned on
(`count("x")`) and stamps the poll it turned on (`polls_since("x")`), so "first visit" = `count("x") == 1` and
"first minute after x" = `flag("x") & polls_since("x") < 1`.

## Status per item
`exact` = looked up and confirmed; `fallback` = the trigger file's own fallback used; `guess` = best reading, not
verified (say what to check in game); `ungateable` = no way to gate it safely: say why and what you recommend
(drop the talk, or play it ungated as a timer talk).
