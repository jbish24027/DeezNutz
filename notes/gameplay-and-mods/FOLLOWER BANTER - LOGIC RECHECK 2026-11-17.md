# Follower Banter - logic recheck (17 Nov 2026)

Read-only check. Nothing in the mod was changed. Sources: `build\audit_data.py`, `build\audit_voice.py`,
Papyrus logs 13 Nov 06:36, 07:44, 10:30 and 14 Nov 12:43 (the 14 Nov log has no banter lines; it was a 4-minute session).

## Good
- Voice: 65,030 planned lines + 160 ask lines, **0 missing audio**, 0 orphan files.
- All 8,712 talks decode cleanly; each has a scene and speakers; no talk is constant-FALSE.
- 12 Nov fixes seen working: "intro first: B10" played on its own (13 Nov 10:37); no NOT NOW line without a quiet rule.
- Polls are faster: 6-42 s, down from 23-74 s.

## Problems found
1. **The ask still waits behind the poll.** 13 Nov 10:39:08 the ask to Remi took 14.5 s, and the Lucien ask took 7.0 s.
   The poll ran 10:38:49-10:39:01. Only the time-limited loops stop for `AskWaiting`. The poll's fixed steps do not:
   SetBuiltinFlags, PollStats (2-4 s), the quiet cache (about 2 s) and RunFlagDefs/FireInner (1.5-23 s).
   A dialogue click is faster than that, so the player hears NOTHING NEW even when a talk exists.
2. **The "controller busy" message hides a second cause.** `Acquire()` also returns False while `Booting`, or when
   3 callers are already waiting. The 10:35:40 ask (0.49 s, before quiet cleared) was probably one of those, not a held lock.
3. **NOT NOW plays for non-danger quiet rules.** Any quiet hit sets FB_AskState 0, so the follower says a danger line
   ("Not now, blood. Get behind me."). On 13 Nov 06:48 the hit was rule #8,
   `running(4246F9:AlternatePerspective.esp)`, which is the start-scenario quest and not a danger.
   Rules 2-9 cover sneaking, sleeping, controls off, Kaidan's faction, OStim, the AP start and a vanilla quest.
   Only some of these are real danger.
4. **Poll cost that never changes:** stats 2-4 s and quiet about 2 s on every 60-s poll. Party refresh is 6-10 s when the party changes.
5. **OnItemAdded has no inventory filter.** Every item the player gets enters Papyrus. There is a 1-s throttle, then
   Fire(K_ITEM). It is minor, but it adds to load during start kits and looting.
6. **383 states are read by gates but never set.** That is 72 fewer than first reported; the checker was missing names the
   scripts build at run time, which is now fixed (backup `audit_data.py.bak-20261117`). The rest match the known open list
   (lt_*, bf_*, worn:*, ms_run:*, hit-based moments, counters). Those talks never play. They are harmless, but they are dead content.
   The biggest are `lt_running_bit` (26 gates), `bf_last_birth` (11) and `bf_kids` (10).

## Fixed 17 Nov (user OK'd "fix both"; installed 17:40, MO2 + game verified closed; in-game check owed)
- **1 + 2:** `build\patch_20261117.py` added `AskYield()`. The lock holder now lets go when an ask is waiting, then takes the lock back and restores its context.
  It is called between every fixed poll step and inside the PollStats, stat and RunFlagDefs loops. The ask also skips the 3-waiter limit.
  The busy trace now names the cause (`still booting` / `queue full` / `waited 20 s`), and the slow-poll trace adds `stepped aside for asks x`.
- **3:** NOT NOW only for quiet rule #0 (combat) and #2 (sneaking). Every other quiet rule answers NOTHING NEW,
  and the log shows `nothing new, calm quiet rule #N`.
- The only file changed is `FB_Controller.pex` (+ its Source .psc). Stage: `_tools\follower-banter\stage-20261117-askyield`.
  Backup: `_tools\follower-banter\_backups\2026-11-17 - before ask yield`.
- What to look for in the next log: the `ask <name>: ... (x s)` time should be about 1-3 s, not 7-14 s.

## Fix ideas still open (need OK)
- 1: let the ask read the poll's pre-picked answer without taking the lock, or add AskWaiting checks between the poll's fixed steps.
- 2: give separate trace text for booting / queue-full.
- 3: mark which quiet rules are danger, and give NOTHING NEW (or a calm "later" line) for the others.
- 5: add an inventory filter to the item event if only certain items matter.
