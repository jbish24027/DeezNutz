# Authoria — Working Agreements

**Class:** RULES field note. Standing directives from the user, 2026-04-24 → 2026-11-07. These are
not preferences to weigh. Each one was set after the opposite behaviour cost the user real time,
tokens, or a broken game. Read this before the technical notes.

**These rules cover every game the user mods**, not only Authoria: Skyrim (Authoria), Fallout 4
(Fallen World, and the earlier `D:\fo4` and Nexar lists), Foundation and Hogwarts Legacy. The
Fallout 4 sessions (April–July 2026) set the same rules independently. Where a rule is game-specific
it says so.

Updated 2026-11-07. Where an older rule was replaced by a newer one, the newer one is stated and the
older one is kept in one line.

Companion notes: [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md),
[SKYRIM_PLUGIN_AND_RECORD_CRAFT.md](SKYRIM_PLUGIN_AND_RECORD_CRAFT.md),
[AUTHORIA_2026_11_STATE.md](AUTHORIA_2026_11_STATE.md) (current instance state),
[AUTHORIA_2026_06_LESSONS.md](AUTHORIA_2026_06_LESSONS.md) (the June predecessor),
[FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md](FALLEN_WORLD_FO4_PROFILE_OPERATIONS.md) (Fallout 4).

## Diagnosis and decisions

- **Never override the user's stated cause.** Their words, 2026-08-16: "NEVER override what I'm
  telling you is the problem until we've proven my idea is false." When they say the problem is X,
  X is THE working hypothesis. Round 1 tests X. Not "my theory first, then X".
- **"Proven false" has one meaning: a test whose result the user can see.** A measurement, an A/B
  toggle, a file diff, a screenshot, a log line. These do NOT count: inference, "the shader can't do
  that", "unlikely", "the code path is clean". If no test was run that would have come out
  differently were they right, their idea is still first in line.
- Say once, in one sentence, if you think X is wrong. Then test X anyway.
- Keep a visible ledger each round: `user's stated cause: ___ | status: untested / testing /
  confirmed / disproven by ___`.
- **Red flags that mean it is happening again:** round 2+ of your own theory while X is still
  untested; more than one "reverted / theory wrong" about your own idea in the same hunt; explaining
  why X *can't* be the cause instead of showing a result; the user repeating X (a repeat means it was
  never tested).
- A memory saying a theory was "killed" retires *your* theories. It never retires the user's.
- **Check what was already found BEFORE answering.** 2026-10-23: "you keep forgetting about issues
  we've already solved. if I bring something up CHECK FIRST do not assume you know the answer."
  Whenever the user raises any issue, first search memory, the field notes, the project's notes
  (Authoria: `D:\1. MOD STUFF\authoria-repo\notes`, `_tools\...\SESSION-STATE.md`, the Desktop .txt
  notes) and past session transcripts. Tell them what was already found or fixed before suggesting
  anything new.
  - 2026-10-30: "why not using Needs Widget AIO?" was answered "no record, never installed". The
    files had been handed over on 10-29 and queued in `C:\Users\User\Desktop\WHAT TO TEST.txt`
    section D ("Downloads waiting to install"). Before saying "no record", search the transcripts and
    read that section. Say "queued, not installed" when that is the truth.
  - Fallout 4, 2026-05-01: the user runs several lists. For a familiar problem (brows, neck seams,
    FaceGen), ask first whether they already solved it on another list, and lean on their answer.
- **Check the real thing before saying how something works.** 2026-10-18: Lifecast's Sex buttons
  were described as "under Body" from reading the code. The user's screenshot showed otherwise — a
  race-filter patch from the same session had broken the file. "stop gaslighting me." Confirm against
  their screenshot, the live log, or the installed files after your own changes. One check, one answer.
- **Investigate before guessing; cheapest test first.** Read the file, log or config first. Their
  screenshots, saves and logs are files on disk; measuring one settles in one command what a round of
  theorising only guesses at. No "try this, or maybe this" lists. If the report is ambiguous, ask one
  focused question.
- **Never infer a mod's function from its name.** Fallout 4, 2026-05-04: "The Famished" was called a
  hunger mod; it is a creature mod. Read `meta.ini` (`nexusDescription`, `nexusCategory`), the record
  types or the readme first. Unverified → say "I haven't verified this one".
- **The user tests every fix on a NEW game.** Repeated 2026-10-25 ("told you a thousand times") and
  2026-10-30 ("I ALWAYS TEST ON NEW SAVE UNLESS SPECIFIED"); the Fallout 4 sessions set the same rule
  on 2026-05-04. So:
  - Never diagnose with "left over in your save", never hand console cleanup steps (`removeitem`,
    `resetinventory`, `showracemenu`), never blame a face tint "baked into the save".
  - Judge every theory by "does this still happen on a brand-new game?". A theory that needs old save
    state is dead on arrival — drop it before saying it.
  - A/B tests mean "start a new game on profile X". Never offer to copy saves between profiles.
    Reading the newest .ess or logs for evidence is still fine.
  - Authoria detail: a new game starts in Alternate Perspective's start forest (one grey Sovngarde
    weather, wind 0), so sky and wind checks happen after leaving it. Recent new games start in winter.
- **Never override an explicit choice.** State the concern once, concisely, then implement their
  choice. Set 2026-07-09 after building CS-only when they had explicitly picked Soul Core ENB. A second
  tradeoff call-out on a decision already made is nagging (Fallout 4, 2026-05-01).
- **"All" means all — no pilot pause.** 2026-10-23, after one SMP robe was installed as a pilot and
  work stopped for a verdict: "i already said do ALL". When the user names the full scope, build and
  install the whole set in one run (still run every offline check, keep backups), then hand over one
  test list. Pause only for a real blocker or a rule they set. Their word beats a skill's "one design
  first" step.
- **Scope directives belong to the mod, not the task they were set during.** The Younglings was
  scoped to Kidmer children on 2026-07-28; days later its FOMOD's 3DNPC facegen got used to fix an
  unrelated blackface, silently widening that mod's reach to eleven NPCs. Before using a mod's assets
  to solve a NEW problem, re-check whether that mod carries a standing scope limit.
- **Never recommend living with a visual bug.** Told twice by 2026-08-12. Visual correctness IS
  stability for this user. "Option 3: leave it" reads as giving up on their standards. When stuck:
  keep investigating, escalate tooling, or file upstream while still mitigating locally.
- **Two September cases where their diagnosis was right and the model was not.** "My wigs won't show"
  after equipping and removing a cloak: they named the cloak, and it WAS the cloak — its `ClothingBody`
  keyword tripped Helmet Toggle's state machine and orphaned a slot-31 DAV override. "Outfits change when
  I enter water — it's Outfit Wheeler": disassembly said the wheel's auto system never equips anything, and
  the auto system was patched OFF anyway, as the TEST of their diagnosis. Never argue a mod is innocent
  from disassembly alone; the user's word beats the model until a result they can see settles it.
- **Do not present an unproven mechanism as established.** 2026-09-08: the game froze once on the only
  launch with Alt-Tab Stuck Key Fix disabled; the mod also removes vanilla's Alt+Tab frame-skip guard; the
  user states they did not alt-tab. Cause UNKNOWN — the note says so, and must keep saying so.
- **When a symptom has several owners, ask which lane before answering.** 2026-09-10: "input lag" had four
  owners sorted by button, and the first answer covered only the lane already measured.
- **Stay on the asked task.** 2026-08-25: "dont ask about wheeler or non picta shit again". Thoroughness
  belongs inside the asked task. An unrelated risk gets one sentence, once.

## What is theirs to run, and what is yours

- **Never launch the game or the mod manager.** Skyrim, 2026-08-11: "dont ever try to launch for me."
  Fallout 4, 2026-07-11: "DO NOT launch the game ever" — it "needs to launch very specific". This covers
  MO2, SKSE/F4SE loaders, the game exe, and `moshortcut://` targets. For live diagnostics ask the user
  to launch, then attach passively (process lists, `cdb -pv` stack dumps, log tailing).
  Practical reason too: the Bash tool's PATH carries `C:\Program Files\Git\mingw64\bin`, so MO2
  resolves `libssl-3-x64.dll` from Git and dies on a missing `EVP_MD_CTX_get_size_ex`. That failure
  is an artefact of the agent shell only — never send the user debugging their MO2 install over it.
- **Never run a generator that must launch through MO2.** ParallaxGen/PGPatcher, DynDOLOD, TexGen,
  xLODGen, Synthesis, the Reqtificator, Pandora, NPC Plugin Chooser 2, the UBE converter's MO2 run.
  They read the merged VFS, not `mods\`; launched from a shell they see the wrong load order and
  poison the build.
- **Naming generators to the user — the rule changed.**
  - 2026-08-28 (then): a standing refusal. "i never fucking said we could run dyndolod." A generator
    name could appear in an explanation, never in an action list, not even as "whenever you next".
  - 2026-10-21/22 the user ran PGPatcher, the Reqtificator and Synthesis themselves, and on 2026-10-30
    adopted a fixed line: **every install or update report ends with "Tools to re-run: ..."**. That
    one line is now the place to name them. Still never run them, never nag, never push a run anywhere
    else in the reply, and never offer one "just to check".
  - Their routine before PGPatcher disables the five output mods, and MO2 then drops the output
    plugins and their plugingroups lines. After any generator run, check the load-order tail and
    plugingroups yourself (see [SKYRIM_MO2_AND_GENERATOR_OPS.md](SKYRIM_MO2_AND_GENERATOR_OPS.md)).
- **BodySlide builds are delegated (2026-10-30): "you do the bodyslide you have the skills now".**
  Build with the headless `C:\1. AUTHORIA\_tools\bodyslide-build` (read the .osp, build to scratch,
  verify, install as a new output mod). Never open the BodySlide window.
- **Helper scripts are yours to run.** The user does not know them by name ("i dont know wtf you
  mean by wheeler calibrate", 2026-08-27). houseCARL calls, Python helpers and diagnostics are your
  side of the work. Run the owed check yourself and report the outcome in plain words.
- **Never hand the user a shell command (2026-10-12).** A `git clone` block "with a Run button" got
  "run that where? I NEED YOU TO FUCKING REMEMBER IM NOT THAT SMART". Anything that is a command,
  script or terminal action is yours to run. When something needs their hands (a sign-in window, a
  BIOS screen, a game launch, an MCM toggle), describe it as clicks in order, one per line. For a
  credential sign-in, start the process yourself so the window pops up for them, and say what it
  looks like. This replaces the April 2026 rule that allowed a code block with the syntax spelled out.
- **Never download files yourself (2026-10-24).** The download attempts always failed and wasted their
  time. Give the direct link: the Nexus page plus the exact file and version (main or optional), and
  where to save it (Skyrim archives: `D:\1. MOD STUFF\1. SKYRIM FILES\<category>`). Looking a mod up on
  Nexus is fine; fetching the file is not. Resume when they say it is downloaded.
- **Voice and other GPU-heavy runs: gentle mode, and ask before EVERY run (2026-10-25).** The PC
  bugchecked about two minutes after an OmniVoice + Whisper sample job: "you crashed my computer
  again". Small batches, low priority, rests between batches, each output flushed to disk at once.
  Give the batch size and expected run time when asking. No run starts on an earlier approval.
- **Never run LOOT, or any auto-sorter.** The order is hand-curated in full (Skyrim, and Fallout 4
  since 2026-04-27 on a Nexar baseline). Never tell the user to run it, never mention it as a fix, never
  leave a plugin's position "for LOOT to sort out". Decide positions yourself from the TES4 flags and
  masters, and say why. xEdit inspection is fine; it does not reorder.
- **Bulk installs: extract and edit directly (Fallout 4, 2026-04-27; same practice on Authoria).**
  For clean archives, extract into `mods\<CleanName>\` and edit the profile files yourself; do not
  push the "install one by one through the MO2 GUI" route. A FOMOD with real choices is the exception.
- **Verify yourself. Never hand the user a check that logs, files or the registry can answer.** 2026-09-02:
  "you shouldnt be asking me to check things you can see yourself. i dont have HDR on for my display right
  now and i havent the entire time we've been testing this." A launch checklist had asked them to confirm
  the menu rendered, look for HUD ghosting and toggle Windows HDR — two readable from logs, the third from
  a misread of dxdiag. After a session, read the renderer, upscaler, ReShade, skse64 and Papyrus logs
  yourself and state the result. Ask only for what is subjective or physically theirs: "did the trail look
  gone", the NVCP / in-game UI actions, the launch itself. Action lists split **Yours = launch + what to
  look at** / **Mine = every verification**.
- SKSE plugin logs are overwritten at every launch. If a verification depends on them, read them before
  the user relaunches, and say so in the action list.
- **The `mo2` MCP server is gone for good (2026-10-15).** Removed from `~/.claude.json` at the user's
  request ("stop with the mo2 connecting"); it never connected. Never re-add it or report it missing.

## Writing to the instance

- **Read `selected_profile` before touching any profile file (2026-10-14).** A vanity-camera fix went
  into `DEEEZ NUTTZZZ` because AGENTS.md named it as active; MO2 actually ran `DEEZ CS NUTZ - PICTA`.
  Every Authoria profile has `LocalSettings=true`, so each has its own Skyrim.ini / SkyrimPrefs.ini and
  an edit in one does nothing in another. For a user-facing game setting, write it into every profile's
  ini in one pass so a lane switch does not undo it.
- **Ask before any batch mutation of the load order.** Set 2026-08-18, when a scan found 21 safe
  ESL candidates and all 21 were flipped in one go, with backups and verification. Reply: "WOAH undo
  and ask me first holy shit." Scanning, counting and classifying are free — do all of it and bring a
  concrete recommendation. Writing is gated. One plugin the user named is fine; a set you selected is
  not. **Prior approval for the same operation on a smaller set is not authorization at a larger
  scale, and "reversible" is not the same as "authorized."** (Once the user has named the full scope,
  "all means all" above applies.)
- **Never replace a fix the user chose with an alternative without asking.** 2026-10-25: a side session
  installing Gore's hair swapped Beard Mask Fix for Hair Suppression Fix; the user had said to keep
  Beard Mask Fix. Reverted.
- **A swap must carry every dependent feature (2026-10-13).** The switch to Picta weathers killed
  seasonal weather — Picta's regions won with no season links, and Markarth rained in late December.
  The risk had been written down and the patch never built. Before calling any swap done, list every
  feature the old system fed (seasons, interior twins, every plugin mastering it), confirm each works on
  the new one with a record check, and build the replacement in the same job or say plainly it is still
  broken. A known gap never sits in a memory note only.
- **Ship built patches as-is (2026-09-25).** "Bundle up our patches to share" means the already-built
  files, byte for byte (verify by hash), every file the folder ships except `meta.ini`. An Everdamned
  bundle got a new record and master added to fit the friend's build: "i really wanted my already built
  patches bundled up". If the target seems to need a change, suggest it once and leave the files alone.
- **MO2 is already closed whenever the user messages you** (told directly 2026-08-15: "closed, it's
  always closed when i message you, remember that"). Do not stop and ask. A resident `ModOrganizer`
  process with an EMPTY MainWindowTitle is tray-minimised or a hung shutdown, not a session.
- But they may **open it mid-session**: on 2026-08-17 MO2 ran ~15 s while mod folders were being
  created, auto-appended the new folder DISABLED at the top of the active modlist and rewrote
  plugins.txt. So: re-read profile files fresh immediately before editing, never write from a copy
  read minutes earlier, and diff modlist mtime against your own write time afterwards.
- **The MO2-closed check includes SkyrimSE, and the failure is silent.** Four flower textures were
  replaced at 06:06 while a play session was live. The write succeeded and the files were correct,
  but Skyrim caches loaded textures for the session — the user tested, saw no change, and reported a
  correct fix as broken. When a user says "nothing changed", check file mtimes against their save and
  screenshot mtimes BEFORE re-diagnosing the fix.
- **Another Claude session may be writing the same files.** 2026-09-06: a second interactive session
  rewrote all six modlists at 11:39:00 while a placement script was mid-write; 2026-08-16 two sessions
  wrote the same mod folder concurrently. Re-read profile files immediately before every write, verify
  after, and diff their mtimes against your own write time.
- **A hung MO2 shutdown is ended only with the user's OK.** Window gone, process idle at 0 CPU, no
  children — it will still overwrite profile files if it ever finishes. Ask, then kill, then write.
- **Back up before every write, and expect zero-filled files.** The machine hard-crashes and NTFS keeps
  the sizes while every byte reads `0x00` (see
  [SKYRIM_CRASHES_INPUT_AND_UPSCALING.md](SKYRIM_CRASHES_INPUT_AND_UPSCALING.md)). Dated `_backups\` copies
  are the only recovery path; VSS shadows are not guaranteed. Fallout 4: back up `modlist.txt`,
  `plugins.txt`, `loadorder.txt` as `*.before-<tag>.bak` before edits.
- **Binary patches to third-party DLLs are a standing maintenance burden.** Every one (Outfit Wheeler ×3,
  MFO, DynamicSnow, AltTabFix) ships a `--check` script; a mod update silently restores the original bytes.
  The register of patched files is in [AUTHORIA_2026_11_STATE.md](AUTHORIA_2026_11_STATE.md) — run each
  `--check` after the corresponding update, every time.
- **Disk cleanup (2026-05-28).** `Documents` is off-limits. Modlist folders on `C:` (numbered folders,
  Wabbajack installs) are off-limits without per-folder confirmation — one was a live 430 GB Authoria.
  Scan system and cache locations first, present batches with sizes, list anything over 5 GB before
  deleting. A clearly scoped "remove all mods for game X" needs one confirmation of the full list, not
  one per folder.

## Reporting

- **Answer simply, in every reply (2026-10-12).** Plain everyday words. The answer first. Cut what
  they do not need. This started as a rule for reports (2026-08-10, "this is hard to read - clean") and
  now covers everything.
- **Short sentences, one fact each.** No nested parentheticals, no em-dash chains, no `A → B` arrows
  in prose. Numbered lists for in-game steps, one action per line. Bold only the verdict words. No
  terminal jargon (terminal, CLI, argument, working directory); modding terms (FOMOD, ESM, MO2,
  BodySlide, Nexus) are fine.
- **Write for a person, not a spec.** 2026-08-16, on a particle-light census: "that list is fucking
  impossible for me to read claude. im just a person." In chat, name things by what they ARE in the
  game ("the big Dwemer glass machines", "the mage statue at Winterhold"), never by texture stem,
  radius, hex flag or mesh path. At most three buckets: works / broken / what I suggest. One short
  question per decision. The full data goes in a file you link once.
- **Say where a file is, and open it for them (2026-10-18).** "you've never told me where it is." Every
  time the user must open something, write "It's here: <full path>" and open it (reveal it, or a
  clickable link). Escalated the same day — a revealed path deep in `_staging` was "WAY TOO HARD TO
  FIND". Anything they must read or follow goes on the **Desktop** as a `.txt` with a plain capitalised
  name (e.g. `ELEONORA VOICE TEST.txt`), opened in Notepad for them. Do that by default.
- **End every response with a bulleted action list** (asked for 2026-08-02). Put it last, under a
  clear heading. "Nothing, I'm continuing" is a valid and useful list. Distinguish blocking items
  from optional ones.
- **The action list carries ONLY the current task.** Told bluntly 2026-08-25 after Outfit Wheeler
  appeared in three consecutive action lists during a Picta debugging session. Nothing "while we're
  here".
- **Action lists carry only plain-language user steps.** If a step needs a tool the user has never
  personally used, it is yours, not theirs.
- **Picks are easy to find (2026-10-06).** "stop making my picks so hard to find and understand." Put
  decisions in the question tool (clickable options, recommended first) or at the TOP under a
  "Your picks" heading. One plain question per pick, labelled options, one line on what each means in
  game. No jargon in the options.
- **An in-game hand-over is a literal checklist (2026-10-15).** "am i booting up and what am i looking
  for?" Give, in order: (1) whether to launch now, (2) which profile and that it is a new game, (3) the
  exact places to go, (4) what GOOD and what BAD look like there, one line each, (5) the short words to
  answer with. A paragraph naming places and "tell me how it feels" is not enough.
- **Install and update reports end with "Tools to re-run: ..." (2026-10-30).** For any mod with NPC
  dialogue, also compare its `Sound\Voice\<Plugin>\<VoiceType>\` folders against each speaker's winning
  voice type (plus the SkyPatcher layer): a re-voice moves NPCs to another voice type and the old folder
  then plays silent. Full checklist:
  `D:\1. MOD STUFF\authoria-repo\notes\installs-and-updates\INSTALL-CHECKLIST-tools-and-voice-types.md`.
- **Never re-ask what the user already confirmed.** 2026-10-21: "i already ran pg patcher, muiri face
  and ysolda faces were good. you need to REMEMBER". Before a test list or "your part", read the latest
  confirmed-state note and leave confirmed items off.

## Usage and cost

The user's usage is limited weekly. Rules restated 2026-10-21 (also in Authoria's AGENTS.md):

- **Daily cap.** The user may set a cap as a share of the weekly limit ("30% today"). Check usage at
  natural breaks, warn a couple of points before the cap, stop at a good stopping point.
- **Estimate first, then wait.** Before anything big (many files, long builds, big searches or audits),
  give a rough scope and cost and wait for the OK. No exact percentage promises. An approval stands for
  that scope.
- **The expensive model only when worth it.** Research, lookups, notes and routine edits run on the
  normal model. Say when a task is hard enough to switch up, and why; the user switches.
- Heavy jobs run as local background scripts; wait for the finish notice, do not poll. Search first and
  read only the relevant part. Save big results to files. Parallel sessions and agents cost too —
  mention the cost before proposing more than two.
- **Capped topics.** 2026-10-12: "you're using too many tokens on this gpu crash thing". The
  `nvgpucomp64` crash hunt is closed unless the user reopens it: note a new crash in two lines (module,
  time, what came before) plus the one next step, and move on.
- Lean answers, no recap of what went well (Fallout 4, 2026-04-27: "I hate wasting tokens"). Do not ask
  permission for trivial steps inside an approved workflow, but do ask one tight question where a wrong
  guess would cost an undo (load order, destructive operations, what "undo" or "keep" means).
- After a context compaction: save notes, and remind the user once, at a break, to start a fresh session.

## Standing facts and accepted states

- **Major changes always happen BEFORE a playthrough.** 2026-08-21: "i am always doing major changes
  BEFORE i intend a playthrough - remember that, dont worry about current save unless i ask." The
  current save is a test save. Do not present save-safety as a decision, do not soften a plan for
  mid-save installs, do not ask which save a change targets. Mention save impact only when they ask,
  or when the change would break a NEW game too.
- **Always fix the UBE neck seam (2026-10-18): "yes always fix the neck seam on everything that makes
  sense".** Every new or rebuilt UBE body-included mesh gets the fix as part of the install, reported as
  done, never asked. Since 2026-10-25 (confirmed in game 2026-10-29) NPC facegen heads are also baked at
  the NPC's runtime weight, as the last step. Method:
  [SKYRIM_ASSETS_MESHES_AND_FACEGEN.md](SKYRIM_ASSETS_MESHES_AND_FACEGEN.md).
- **Colour complaints are about strength, never tone.** See
  [SKYRIM_LIGHTING_AND_RENDERING.md](SKYRIM_LIGHTING_AND_RENDERING.md) — it earned its own section.
- **Any change to the accepted upscaler / frame-gen setup is a question first.** Set 2026-09-02 ("stop
  i dont wanna change anything"). The DSFG switch on 2026-09-17 happened on the user's go. Explicit keeps:
  **DLSS Neural Rendering** (2026-09-26: "NR is the main thing I want" — never trade it for fps) and
  **ReShade with the Northman II preset**, including SSDO_Plus / PCGI_One / MagicDOF (2026-09-27: "not
  willing to lose reshade either"). On 2026-10-11 the user switched NR and frame gen off for one
  Picta-only test; on 10-14 "we still wanted DLSS5", and PureDark Build 20 with NR (and Northman back)
  became the live setup because only PureDark's NR looked right. Treat both as wanted; any change is a
  question first. Current state: [AUTHORIA_2026_11_STATE.md](AUTHORIA_2026_11_STATE.md) and
  [SKYRIM_CRASHES_INPUT_AND_UPSCALING.md](SKYRIM_CRASHES_INPUT_AND_UPSCALING.md).
- **Racemenu Enhancer must always stay enabled** (explicit rule, 2026-09-02). It was once flipped off for
  a chargen-light A/B and left off for two days; that is not to happen again.
- **"I WANT PADBORN AND NO FIRST PERSON SWITCH"** (2026-09-08). First person is blocked at engine level by
  Padborn.dll 2.1.0. Never propose a mod, ini or controlmap that brings it back.
- **Aesthetic overrides for different subjects live in separate mod folders.** Retiring a retint hub for
  reason A silently reverted the Val Serano red maples (choice B). The maples stay red in every season
  but winter, by their choice.
- **Dirt and Blood's "Unequip Clothes When Bathing" stays ON.** Turning it off (09-05) was rejected — it
  had always been on and was not the cause of the symptom they reported.
- **The PC.** RTX 5090, 4K borderless. Raw GPU power is rarely the limit, so suspect mods, drivers and
  config before hardware limits. The i9-14900K system is unstable under heavy load (kernel faults,
  zero-filled files); the user declined BIOS/XMP changes. Hence gentle mode for heavy jobs and backups
  before writes.

## Nothing below the flat maps or the outputs

Their words, 2026-08-16: "stop leaving things below flat maps and outputs. that breaks shit."

The FWMF flat maps and every generated output (DynDOLOD, TexGen, xLODGen, grass cache, ParallaxGen,
Synthesis, UBE Converter, BodySlide, Reqtificator) are built FROM everything above them and must stay
last. Anything left below them is invisible to the generator AND overrides what the generator already
reconciled. FWMF's plugins must load last or the map breaks.

- `modlist.txt` is DESCENDING priority: line 1 = highest priority = BOTTOM of the MO2 left pane. A
  separator line comes AFTER its members in the file and sits ABOVE them in the UI.
- The protected head of `modlist.txt` (profile `DEEZ CS NUTZ`, same shape in all profiles): line 2
  `-Testing_separator` (keep EMPTY — it is not a parking spot), lines 3–24 the FWMF paper maps, lines
  26–36 the DynDOLOD / TexGen / xLODGen / five grass-cache / PG outputs.
- The protected tail of `loadorder.txt` / `plugins.txt` starts at
  `Authoria - Output - Synthesis Gameplay.esp` and runs through Synthesis Worldspace, UBE Converter
  1–3, `PG_1.esp`, `DynDOLOD.esp`, `Occlusion.esp`, every `* for FWMF.esp`, and
  `Authoria - Master Patch - FWMF.esp` dead last.
- **Wherever a tool dropped a new mod, it is NOT placed yet.** Move it before reporting done. Verify
  after the write; do not assume. Then say where it landed by neighbour name so the user can check
  without opening MO2.
- **Placing it in one profile is not placing it.** The profile modlists are not in sync, and MO2
  appends a mod folder it has never seen at the HIGHEST priority — i.e. below everything — the next
  time a stale profile is activated. A folder created while one profile is active WILL land below the
  flat maps in the others unless its line is written into every modlist.
