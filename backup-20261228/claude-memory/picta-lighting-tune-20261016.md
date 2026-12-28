---
name: picta-lighting-tune-20261016
description: "LIVE 2026-10-16, in-game check owed: Picta-lane lighting tune = (1) interiors routed by LOCATION through Effects 11 _locationweather.ini section [0] to three MINIMAL Authoria templates (house AA001 / inn AA004 / dungeon AA007: ambient -11/-13/-16% with log2 EV on the live root 2.402, point +10-20%, fire 1.19 -> 1.30/1.35, bloom mixing 0.09, teal tint 0.10 -> 0.08/0.09), start room + 786 keyword-less interiors untouched; (2) five summer sunny weathers INJECTED into the Picta esm FormID space by the Seasonal ESL (5AFA01-03, 5AFB01-02; warm sun via DirectLightingDesaturationDay 0.6 + record 255,241,220), region entries split four-way per season with identical odds; (3) +0.02 contrast / +0.1 bloom-glow saturation on sunrise/day/sunset of the four A/B masters only. Overlay stage in picta_darken_v3_full.py, values in overlay\\tune_values.json"
metadata:
  node_type: memory
  type: project
  originSessionId: 9ea63e96-b8a4-417d-8b2e-d870f1f4494e
  modified: 2026-10-16T08:35:59.939Z
---

User 10-15: "aside from the start room, I want the interiors to be a little bit more reliant on the windows, candles, and
fires for light without overdoing it with bloom", "summer to feel warm on sunny days", "a tiny bit more like cabbage/amon"
without straying from Picta. Designed by a 3-designer / 2-judge / synthesizer / 10-verifier workflow (result JSON in the
10-15 session scratchpad `workflow_result.json`); built 2026-10-16 with MO2 and the game closed. Backup of everything touched:
`_backups\2026-10-15 - Picta lighting tune (pre)` (override mod, Root twin, Seasonal patch mod, Helios exit mod, _tools\picta-bridge).

**Mechanics that were NOT known before (all verified in Bottled source / DLL / API this pass):**
- Effects 11 location weather: `_locationweather.ini` sections are worldspace FormIDs masked to 24 bits; INTERIORS have no
  worldspace -> section `[0]`; lines `<location id masked>=<fake weather id>`; runtime = `player->GetParentCell()->GetLocation()`
  (cell XLCN, else encounter-zone location); location 0 or no mapping = real weather; both current and previous weather are
  replaced. Gate = base ini `[WEATHER] EnableLocationWeather=true`. The section is read through the Windows profile API
  (32 KB buffer): BARE lines only, NO inline comments (my first generator wrote `id=AA004 ;name` = 39 KB = the whole section
  silently dropped). 961 entries = 12.5 KB. `verify_lighting_tune.py` reads it back through the same API.
- A routed weather ini may be SPARSE: every omitted key AND every omitted period inherits the live base ini (SettingManager
  per-period definedMask), every omitted fx row inherits the root fx ini. So the interior templates are minimal files (56 keys).
  Copying Picta's 01_House template would have shipped SKY Gradient 50 (live 200), Clouds 4 (live 50), a black middle band,
  interior fog back on. Picta's own interior routing never worked in any version (headers commented out in 1.0.1 and 1.1.2).
- `[BLOOM]` and `[LENS]` in a routed file are dead while the base `IgnoreWeatherSystemInterior=true` (base 0.15 governs all
  interiors). Do not flip those flags (they also hand unrouted weathers per-weather bloom). Interior bloom shaping = ENBBLOOM.FX
  Interior rows + `Bloom Mixing.|- Interior - Intensity`.
- `[FIRE]` under Bottled reads `Intensity*/Curve*` (canonical) AND the legacy `FireIntensity*/FireCurve*`; canonical wins and an
  editor save strips the legacy names. The 08-23 "FireCurve only" memory was the AIO era.
- `[PARTICLE] Intensity` reaches additive effect shaders (candle glow billboards, the additive window beam, smoke, mist), NOT the
  lit Lux window shafts (LIGHTING permutation) and not fire. `[WINDOWLIGHT]`, `[COMPLEXFIRELIGHTS]`, `[COMPLEXPARTICLELIGHTS]`,
  `[OBJECTGLOW]` are not implemented by Bottled's E11 at all. Window brightness indoors is therefore the weakest lever.
- Ambient hook (`Sky_SetDirectionalAmbientColors`) has no interior test = works indoors; `DirectLighting*` only scales the sun.
  The log2 EV pairing offsets the adaptation rebound; the guaranteed effect of ambient x k is the 1/k source-to-fill ratio, the
  absolute level is what the EV tunes (A/B: EC +-0.05 steps, never move ambient first).
- Injected records: an ESL may define records in a full master's FormID space (file index = master slot, here Picta esm = 7 ->
  runtime 355AFA01, E11 mask 5AFA01, index-free, no plugin slot). Built as a donor ESP (esp_tools verbatim copy of the LIVE
  WINNER = the Darkened record patch, not the esm) and `housecarl_forward` from the donor path; houseCARL then edits them
  normally. Order matters: forward FIRST, region ops after (houseCARL's dry run accepts a link to a not-yet-existing record).
- Seasonal Weathers Framework writes the same monthly number into Season_Common_X and Season_<season>_X and 0 into the
  other seasons (summer = GameMonth 5-7), so replacing one Common entry with four seasonal entries (same lane, same Chance)
  keeps the odds exactly. 39 regions split (plain + SN_ lanes); the 35 Helios interior regions, Bruma/Wyrmstooth static
  entries and the fair climate untouched (no summer variant there).

**Files / tools.** `_tools\picta-bridge\picta_authoria_overlay.py` (stage hooked at the end of `picta_darken_v3_full.py`),
`overlay\tune_values.json` (ALL numbers), `overlay\interior_locations.json` (houseCARL LCTN census; 19 of 961 from light
plugins = slot-dependent; regenerate after load-order changes), `verify_lighting_tune.py` (run after every rebuild).
Rebuild ritual: `picta_darken_v3_full.py --write`, `sync_root_twin.py --write`, `verify_lighting_tune.py`. The Helios exit
script now returns the SUMMER variant on leaving an interior in months 5-7 (source beside the pex, compiled by houseCARL).

**Open user decisions (ship-as-is defaults chosen):** night candle halos stay at the user's 0; teal interior tint 0.08/0.09
(hue unchanged); nudge reach = the four A/B masters only; summer shade stays Picta-blue; dungeon ambient desaturation 0.
**Known gaps:** Preset Studio HPH shares the override mod (gets interiors + nudge) but not the Seasonal patch or the exit mod
(no summer there); Lewis's 10-15 package and the 'No Fair' variant are now stale; Wanderer's Fair never gets a summer variant;
in-game E11 saves made inside a routed room land in the generated template and die on the next rebuild - copy them into
tune_values.json; a Bottled update that sets IgnorePresetParticles would kill every [PARTICLE] key (untick "Let Community
Shaders handle particles" once in game so the Effects11 block is written).

**How to apply:** first launch = read CommunityShaders.log for "Loaded location weather for 1 worldspaces"; test plan = start
room unchanged, Bannered Mare / Breezehome 12:00 and 22:00 against the start room, Whiterun plains noon, a June clear day on
the tundra (grass hue!). Related: [[e11-direct-lighting-dead-indoors]], [[e11-weather-ids-masked-locationweather]],
[[effects11-fire-uses-prefixed-ini-keys]], [[picta-seasonal-patch-20261013]], [[picta-start-room-reads-base-ini]].

**2026-10-23 WARM SUMMER PUSH (user: "I WANT the bright... doesnt feel warm enough in summer").** tune_values.json summer.e11:
direct x1.18 (was 1.06), desat 0.45 (0.6), DirectLightingColorFilterDay [1.0,0.95,0.87] (NEW; the record sunlight rgb is NOT
re-applied by the ini rebuild - record layer is separate, so warmth goes through E11), midtone tint amount 0.18 (0.10),
balance 1.03/1.0/0.96, sat +0.06 cap 1.2, contrast +0.03, KiSuite Shadow Tint [1.0,0.97,0.92,0.08] (NEW - summer shade
no longer pure Picta-blue). verify_lighting_tune.py allowed-set extended with the two new keys. Rebuilt + twin synced + VERIFY OK.
Backups tune_values.json.bak-20261023-warm-summer, verify_lighting_tune.py.bak-20261023. Untested in game.

**2026-10-24 CLOUDY LIFT + MOODY INTERIORS (user: "cloudy afternoon much too dark", interiors "could be much moodier", "nighttime clear is perfect").**
New `cloudy_lift` block in tune_values.json + `cloudy_edits()` stage in picta_authoria_overlay.py (after the nudge): AmbientLightingIntensityDay x1.25 on C01-C05 + D01-D06 masters only (E storms, clear, sunrise/sunset/night untouched). Interiors: ambient x0.85 day+night on house/inn/dungeon with NO EV compensation, cg_contrast +0.03; point/fire unchanged. verify_lighting_tune.py step 6 allows the cloudy keys. Rebuilt + twin synced + VERIFY OK. Backups: `_backups\2026-10-24 - cloudy lift + moody interiors (pre)`, *.bak-20261024 beside the scripts. Untested in game.
TRAP: `--write` rmtree's the override's enbseries; if ANY process (incl. my own Bash cwd) sits in that folder the delete half-fails, leaves it EMPTY, and sync_root_twin then falls back to the Data mod and copies 1.1.2 fx inis into the twin. Always cd out of mods\ before --write; recovery = rerun --write then sync --write.

**2026-10-30 ROLLBACK TEST (user: "yes, roll back", chasing a white/hazy sky since ~10-29):** 10-23 warm summer push + 10-24 cloudy lift +
moody interiors UNDONE. tune_values.json = the 10-23 pre-warm backup + cloudy_lift block with mult 1.0; rebuilt (picta_darken_v3_full --write,
sync_root_twin --write, verify OK); 17 files changed; lantern edit (user_edits) kept. Pre-state: `_backups\2026-10-30 - lighting rollback
1023-1024 (pre)` (mod + Root twin + tune_values.json.pre-rollback). TO RE-APPLY: copy tune_values.json.bak-20261024-cloudy-moody over
tune_values.json and rebuild. Affects PICTA + mix (shared mod). In-game result owed.
