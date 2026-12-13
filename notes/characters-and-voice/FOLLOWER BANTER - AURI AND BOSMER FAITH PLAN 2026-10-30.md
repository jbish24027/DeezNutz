# Follower Banter: Auri + Bosmer faith (PLAN, 30 Oct 2026)

**Status: whole script written 30 Oct (501 talks, 7 files); awaiting user marks, then voice tests. Starts after the current banter mod is confirmed working in game.**

## What the user wants

- Auri joins the banter with the whole cast, building on the banter she already has.
- When the player is a **Bosmer (UBE Wood Elf must count)**, Auri notices and comments on it.
- Her comments change with the **Bosmer path chosen in Devotion**.

## What I found (verified 30 Oct)

### 1. BLOCKER: Devotion does not recognise UBE races
- Devotion checks the vanilla race list, then its custom list `PDV_RaceMap.json`. That list only holds two HalfKhajiit races. **No UBE races.**
- UBE Wood Elf = `05A1AC:UBE_AllRace.esp` (`00UBE_WoodElfRace`). Its vampire version = `05A1AD`.
- What would happen today: Devotion waits a few checks, then **locks the character in as Imperial**. Its own code says that lock is "effectively unrecoverable". So the Bosmer choice would never appear.
- Fix: a small patch mod that replaces `PDV_RaceMap.json` with the two HalfKhajiit lines **plus every UBE race** (all ten races + vampire versions, so any future character works). Bosmer index = 4.
- **This must be in place before creating the character.** Devotion itself also needs a new game.
- **BUILT 30 Oct:** mod `Authoria - Patch - Devotion UBE Race Map` (18 entries: 2 HalfKhajiit + 8 UBE races + vampires). UBE races have no RaceCompatibility ActorProxy keywords, so the map is the only route. ENABLED 30 Oct in all 9 profiles, directly above Devotion.
- Side note: `Devotion - PatchHub` (Authoria All-In-One quest-mod patch) is OFF in PICTA x Astralite, PICTA, PICTA EXPERIMENT, DEEZ CS NUTZ, PBR and HPH; ON in DEEEZ NUTTZZZ + both Requiem Reforged profiles. It has no race data.

### 2. Auri's own Bosmer lines also miss UBE
- `018Auri.esp` has 3 lines that check the vanilla Wood Elf race: "Really, sister?", "Really, brother?" and "You are a disgrace to Y'ffre, Salad-eater!".
- For a UBE Bosmer these will never play. Fix: add the UBE Wood Elf races as an "OR" in the same patch plugin (override only, no new records).

### 3. Where Devotion keeps the Bosmer path
- Four paths (number stored by Devotion):
  - **0 Old Contract**: strict Green Pact, Y'ffre alone. Highest reward, hardest fall.
  - **1 Living Story**: community memory and stories; belonging first. (Devotion's default.)
  - **2 Exchange**: debt, return and fair revenge under Z'en.
  - **3 Bandit Road**: Baan Dar; trickery, reversal, survival at a price.
- Stored by Devotion's `BosmerPath` state tracker (a global, or a saved value). The banter controller can read it with no hard dependency.
- **The path can change later** (Devotion's "Reckoning", and "nothing is sealed"). So Auri can react when you switch paths, not just once.
- Devotion also tags Green Pact meat with keywords (`PDV_KW_GreenPact_Meat`). Possible hook for Auri reacting to what you eat.

### 4. Auri is not in the banter cast yet
- Auri banter that exists now: Song of the Green's own lines, Inigo banter, Kaidan banter, Vigilant commentary, Remiel's HLIO Auri scenes.
- Needed: Auri as a new speaker (voice cloned from her Enhanced Voice Remastered lines with OmniVoice, same as the others). Voice runs follow GENTLE MODE (small batches, ask before every run).

## User decisions (30 Oct, don't re-ask)

- **Player = Luna, played as either a Bosmer OR a Breton.** Talks branch on her race. Personality unchanged (nerdy, dry, scholarly mage, warm underneath; oblivious to Kaidan's crush at first).
- **Size: BIG, ~500 talks.**
- **Auri's view: she PREFERS Living Story but is curious about every path and always warm.** She never shames Luna; she asks questions, compares, gently teases, and is quietly delighted when Luna leans toward Living Story.
- **Extras chosen:** path-change reactions, piety reactions, Luna answers back (about 1 in 3 talks, Eleonora OmniVoice clone).
- **Not chosen:** food reactions.

## What Devotion gives us to react to

| Luna's race | Paths (number Devotion stores) |
|---|---|
| Bosmer | 0 Old Contract (strict Green Pact, Y'ffre) · 1 Living Story (memory, stories, belonging) · 2 Exchange (Z'en, debt and payback) · 3 Bandit Road (Baan Dar, trickery) |
| Breton | 0 Knight's Road · 1 Hidden Art · 2 Green Way (has a "druidic" fork) |

- **Piety levels** (what the player sees): Distant -> Observant -> Faithful -> Devoted.
- Exact read method (globals vs saved values) to be pinned at build time; all of it is readable from the banter controller without a hard master.

- **User note 30 Oct:** Luna picks her Devotion path at the very start of a game, so Auri never sees the choice. Fixed: Luna TELLS Auri through a new Auri-only dialogue option "About my faith..." that plays the path's first talk (fallback: Auri raises it herself after 2 game days). 11 talks rewritten (AU3, AU14, AU18, AU24, AU26, AU66, AU93, AU120, AU147, AU173, AU190); old copies in `_tools\follower-banter\_backups\auri-20261030`. Path-CHANGE talks (batch 4) can still be witnessed, since changes happen mid-game.

## Content plan (~500 talks)

| Part | What it is | Size |
|---|---|---|
| A. Recognition | Auri realises what Luna is. Bosmer: kinship, "sister", which tree/clan. Breton: curiosity about Breton faith, Reachfolk and the Green Way | ~25 |
| B. Bosmer path talks | All 4 paths. Living Story = her favourite (story swaps, songs, memory). Others = honest curiosity, debate, gentle teasing (Bandit Road) | ~120 (Living Story ~40, others ~27 each) |
| C. Breton path talks | All 3 paths. Green Way gets the most (closest to Auri's world); Knight's Road and Hidden Art = curious questions | ~60 |
| D. Path-change reactions | Auri notices a switch, for every from -> to pair that matters | ~25 |
| E. Piety reactions | Auri notices Luna growing more devoted, or drifting to Distant; warm in both directions | ~30 |
| F. Auri with the cast | Auri with each of the 11 banter followers + group talks. Builds on (never repeats) her existing Kaidan, Inigo, Remiel, Vigilant banter | ~170 |
| G. Faith with the cast | Other followers react to Luna's faith / Auri's influence (Kaidan admiring, Inigo philosophical, Serana sceptical, etc.) | ~50 |
| H. Any-race fallback | Light Auri lines if Luna is neither (safety net) | ~20 |
| **Total** | | **~500** |

Luna speaks in about one third of these.

## Research findings (30 Oct)

Files: Auri sheet `C:. AUTHORIA\_toolsollower-banter
esearchiblesuri.md` (all 1,361 of her lines read) ·
Devotion read points `...
esearch\content\devotion_read_points.md`.

**Auri's faith, from her own lines:**
- **She believes she is damned.** She started a forest fire to save her little sister Raine, broke the Green Pact, and thinks she will "fade into the darkness" when she dies, her name forgotten and her song silent. She would do it again. She can never go home.
- **She still prays to Y'ffre** and can "hear her song" (Vigilant patch). Calls Y'ffre "she", tells the creation story her mother taught her.
- **Song and memory are everything to her** ("our history is recorded in songs, rather than books"). Her worst fear is being forgotten. This is why Living Story fits her so well.
- Faith rules she lives by: eat a fallen enemy within three days; enemies only, loved ones are buried; no plants even outside Valenwood; Wild Hunt and shapeshifting forbidden; Hircine and Y'ffre are "two sides of one coin".
- She never mentions Z'en, Baan Dar or Jephre, so Exchange and Bandit Road talks are new ground (she can be honestly curious).
- Not good at magic herself, but has no problem with Luna being a mage.

**Hooks already in her mod:**
- Bosmer player: a whole conversation (born in Valenwood? miss home? keep the Pact?) plus "Really, sister?". These check the vanilla Wood Elf race only (UBE fix still owed).
- Breton player: "Bretons have elven blood... your ears do look a little pointy", and **"Is it true there are Breton Witches who worship Y'ffre?"** - a perfect lead-in to Luna on the Green Way.

**Gating:** everything is readable. Race = Devotion's origin global (already covers UBE thanks to the race-map fix). Bosmer path + piety = globals. Breton path = a saved value, needs one small new gate type in the banter controller.

**To check:** the Xelzaz sheet says Auri is "vegan", but her own lines say she eats meat only. Probably reversed; read the Xelzaz-Auri scenes before writers use it. No existing banter script uses it.

## Proposed story spine (for the user to approve)

Auri's damnation gives this addition a real heart:
- **Living Story path:** Luna keeps the community's memory alive. Slowly Auri realises Luna could keep *her* song alive, so she would not be forgotten. Big emotional payoff at Devoted.
- **Old Contract:** Auri admires Luna's strictness but it stings; Luna is what she can never be again. Bittersweet.
- **Exchange / Bandit Road:** Auri is curious and a bit scandalised in a fun way; she asks lots of questions.
- **Breton Green Way:** Auri's "Breton witches who worship Y'ffre" wish comes true in Luna. Wonder and kinship.
- **Knight's Road / Hidden Art:** Curious outsider talks.
- **Piety falling to Distant:** Auri worries, warmly, from someone who knows what losing faith costs.

## Build order

1. ~~UBE race map patch for Devotion~~ **DONE 30 Oct.** Still to do: Auri race-condition patch (her 3 vanilla-Wood-Elf lines also accept UBE Wood Elf).
2. Research pass: Auri's character sheet (her mod's dialogue, Y'ffre/Living Story lore she already voices), what her existing banter covers, Devotion's exact path/piety read points.
3. Script the talks in batches for the user's marks. **Batch 1 WRITTEN 30 Oct:** recognition (Bosmer + Breton) + the whole Living Story path, 65 talks AU1-AU65, `Notes and Files\FOLLOWER BANTER SCRIPTS4 AURI AND THE FAITH.txt`, trigger sheet `_toolsollower-banter	riggers4 AURI AND THE FAITH.md`. Spine approved. QA 0 flags, no dup lines. Awaiting user marks. **Batch 2 WRITTEN 30 Oct:** Old Contract, Exchange, Bandit Road, 81 talks AU66-AU146, `64b AURI AND THE FAITH 2.txt` + trigger sheet `triggers4b ...md` (QA 0 flags, no dups). **Batch 3 WRITTEN 30 Oct:** Breton Green Way (incl. fraying + druidic fork 0714EC), Knight's Road, Hidden Art (incl. witchcraft exposure), 60 talks AU147-AU206, `64c AURI AND THE FAITH 3.txt` + `triggers4c ...md` (QA 0 flags, no dups). **Batch 4 WRITTEN 30 Oct:** path changes + piety, 55 talks AU207-AU261, `64d AURI AND THE FAITH 4.txt` + `triggers4d ...md` (adds the INTRO_* build rule: a change talk is the new path's intro). **Batch 5 WRITTEN 30 Oct:** Auri with the cast, 170 talks AU262-AU431 in `64e`/`64f AURI WITH THE CAST 1/2.txt` + `triggers4e-f AURI WITH THE CAST.md` (Luna in 1). **Batch 6 WRITTEN 30 Oct (last):** faith with the cast + fallback, 70 talks AU432-AU501 + 22 Auri menu lines, `64g AURI AND THE FAITH 5.txt` + `triggers4g ...md`. **SCRIPT COMPLETE: 501 talks in 7 files (64, 64b-64g).** Next: user marks, then step 4 (Auri voice tests, GENTLE MODE). Next batches: Breton paths DONE;, path change, piety, Auri with the cast.
4. Auri voice tests, then the full voice run (GENTLE MODE).
5. Append to the banter plan (**append only**), new gates: race (vanilla + UBE), Devotion path, path change, piety band. Rebuild.
6. User tests in game.

## Required extras (AGENTS.md)
- **Eleonora:** Luna's lines in these talks use her OmniVoice clone, same as the rest of the banter mod.
- **Requiem / HIMBO / UBE conversion / Seasons:** not applicable (dialogue only, no gear, NPCs or world changes).

## Still to decide later
- Should Auri also comment on the *other* races' paths if Luna changes race in a future playthrough? (Covered loosely by Part H for now.)


## Voice test plan (31 Oct, waiting for the user's OK; nothing run yet)

**Source:** `mods\Song of the Green (Auri Follower) - Enhanced Voice Remastered\Sound\Voice\*\018AuriVoice` (about 1,900 cleaned lines, .fuz + .wav; it overrides the original mod's 1,308). Same pipeline as the other 11 voices: `_tools\follower-banter\voice-refs\scripts\` (pick_refs.py, gen_tests.py, chosen_refs.json), copied for Auri, not changed for the others.

**Lines to voice later:** Auri 1,120 (1,102 in talks + 18 menu lines); Luna 515 (Eleonora, settings already settled); the other followers 980 (their settings already settled). About 2,615 lines in all.

**Step 1 - pick Auri's reference clips (small, GENTLE MODE).** Decode ~45 random EVR clips of 4-10 s, Whisper-transcribe them one at a time at low priority, keep 3 clean ones (no music, no laughing, no combat grunts). ~5 minutes. Also copy 3 real clips of her saying names, so we know how SHE says them: "Y'ffre's blessings." (342A3), "Y'ffre guide your steps, friend." (201EE6), the Y'ffre creation line (D8DDB).

**Step 2 - test takes (small, GENTLE MODE).** 5 test lines x 3 takes (one per reference clip) = 15 takes, with auto-QA rerolls. ~5 minutes with rests. Lines cover her range: cheerful, a cannibal joke, the solemn "my name will be forgotten" register, a tender line, and a name-heavy line (Y'ffre, Z'en, Baan Dar, Thistlefoot, Raine). If "Y'ffre" comes out wrong, a second mini-test tries 2-3 respellings. Output `Notes and Files\BANTER VOICE TESTS\Auri\` with "0 - real voice N" clips + takes + READ ME, same as before.

**Step 3 - user listens and picks** (clip, speed, seed), saved to `chosen_refs.json` `_settings.Auri`.

**Step 4 - full run, later, its own OK:** ~2,615 lines in batches of ~100 with rests, low priority, resumable (STOP file). At ~0.85 s/line that is ~40 minutes of generation, ~1.5-2 hours with gentle rests. Only after the user's script marks, so no line is voiced twice.

Tricky names in the scripts (count): Y'ffre 47, Mephala 21, Baan Dar 20, Z'en 19, Thistlefoot 13, Arkay 9, fa-ka 12, Sheor 6, Kynareth 5, Raine 6.
