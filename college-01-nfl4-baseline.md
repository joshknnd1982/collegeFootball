# college-01: the NFL game we start from (the baseline)

Written 2026-11-13 in the planning session. Source: a read-only survey of `C:\Users\joshk\OneDrive\dev\games\collegefootball\nfl4` (a copy of NFL Football 4 version 1.0.0, commit 8c4cec0 of 2026-11-12). Nothing in that folder was changed. Every count here was read from the files on that day (tag: MEASURED); a session that relies on a count checks it again first.

Read this file before any session that moves, renames, removes or replaces code. It says what exists, what a college game can keep, and what must go.

UPDATED 2026-12-10 (the review session): the copy was renewed by the owner to NFL Football 4 version 1.1.0, then cleaned and moved up one level. Section 0 below holds the facts of that day. Where section 0 and sections 1 to 9 differ (a path, a count, a version), section 0 is right; sections 1 to 9 keep the survey of 2026-11-13 as it was written.

## 0. Update of 2026-12-10: the base is version 1.1.0, cleaned and moved up

### 0.1 What the base is now

- The game now lives in `C:\Users\joshk\OneDrive\dev\games\collegefootball` itself. The folder `nfl4\` is emptied (decision CD-1): read every path of sections 1 to 9 without the leading `nfl4\`. One empty shell, `nfl4\game`, stayed behind because a running program held that folder open; it holds no file and session C0.1b deletes it. So `game\`, `spec\`, `release\` and the others are direct subfolders, next to the plan files.
- Base: NFL Football 4 version 1.1.0, commit a763ba5 of 2026-12-08, the same commit as the head of the NFL game's own folder. It is 52 commits and 132 changed files past version 1.0.0 (7,113 lines added, 1,229 removed).
- Version in the code: 1.1.0 (`game\src\nfl4\__init__.py`). `game\pyproject.toml` still says 0.1.0 (stale; C0.2 sets it with the rename).

### 0.2 The counts, measured again (MEASURED 2026-12-10)

- `game\src`: 232 Python files, 70,557 lines (62,061 not blank). It was 68,406 lines.
- `game\tests`: 303 test files, 4,466 test functions. The full suite: 7,205 passed, 11 skipped, on 64-bit, before the cleanup; the numbers after it are in `PROJECT_STATE.md`.
- `game\tools`: 37 scripts. `game\src\nfl4\extras\franchise`: 59 modules (it was 53).
- Assets: `sounds` 26 files (2.7 MB), `sounds_nx` 19 files (1.2 MB), `data` 7 files. `rosters.txt` has 2,590 player lines.
- The master key list (`README_keys.md`): 45 entries.
- `spec\`: 90 files. `DECISIONS` is in 16 parts and ends at D-253. `OPEN_QUESTIONS` is in 5 parts and ends at Q-104. This is why decision CD-12 now starts the college decisions at D-1000 and the college questions at Q-1000 (college-00).
- Rule files in the folder: `AGENTS.md` with three parts (part 3 holds rules 0.41 and 0.42), `fixesforgames` in 18 parts.
- Tracked files in the repository: 824.

### 0.3 What versions 1.0.1 to 1.1.0 added, and its college form

- Substitutions during a game (`extras\subs.py`, `extras\subs_flow.py`, the U key): the player takes a man out or puts one in between plays. KEEP. It is part of the base of feature CF-46 (college-04); the college form has no roster limit of 53 and uses the college positions.
- The setting "Clock updates" (the running clock said on F4, or on its own): KEEP as it is.
- Depth chart: "back to the real team's order" as one item. KEEP.
- A practice-squad man raised for one game: NFL only. REMOVE with the practice squad (college has none).
- T pressed during a live play is kept and the time out is called when the play ends (rule 0.42). KEEP. The college rule agrees (CR-74 in college-02: a time out is granted only while the ball is dead).
- Mending of a saved league after a roster update in the middle of a week. KEEP the method; the college data has transfers and a larger roster.
- Rule 0.41 (questions for players asked on GitHub issues): every college session reads the issues of the college repository first, once it exists.
- Many tests named `test_issue*`: each pins the fix of one GitHub issue of the NFL game. They move with the code they test; one that pins an NFL-only thing goes when that thing goes.

### 0.4 What was removed on 2026-12-10, and where it still is

Nothing below was a tracked file, and nothing was deleted for good.

- The built NFL installers, portable zips, checksum files and build manifests in `release\`: 57 files, 233 MB, sent to the Windows Recycle Bin. The same files are in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4\release`, except three old builds (setup 0.16.25, setup 1.0.0, portable 1.0.0) that are assets of the NFL repository's releases v0.16.25 and v1.0.0 on GitHub. `release\` keeps `BUILD_INFO.md`, `installer.iss` and `installer_info.txt`.
- `work\` was 10,596 files and 1,197 MB of NFL session scratch. The whole old folder went to the Recycle Bin as one item, after a slim copy was made. An identical copy of every file is in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4\work` (compared by path and size on this day, before anything was removed).
- `work\` now holds 1,416 files (about 24 MB): the 389 scripts that lay loose in it (every soak, calibration and generator script); the scripts of the session subfolders (916), without the copies of the game's source that reviews had made; `lift\`, `s81\` and `radio\` whole; `pause_table_s43.txt`; and `rulebooks\` with the NCAA and NFL rule books as PDF. Tests read `lift\`, `s81\`, `pause_table_s43.txt`, `make_help_texts_s74a.py` and `make_game_plan_sx8e.py` and skip when they are missing (CQ-74 in college-08). `work\` is still gitignored.
- The empty folders `32\`, `64\`, `clone\` and `.claude\`, and every `__pycache__` and `.pytest_cache` folder under `game\`: deleted.
- `original\`, `extracted\` and `observations\` were not touched (rule 0.4).

### 0.5 The NFL game's state files

`NEXT_PROMPT.txt`, `PROJECT_STATE` (11 parts), `SESSION_LOG` (3 parts) and `PLAYTEST_LIST` (3 parts) of the NFL game moved to `nfl-baseline\` with `git mv`, with a short `README.md` there. No test, tool or build reads them (CQ-70, checked by search and by the suite). The root's `NEXT_PROMPT.txt`, `PROJECT_STATE.md` and `SESSION_LOG.md` are the college game's. "How to run things" (tests, build, installer) is still the paragraph of that name in `nfl-baseline\NEXT_PROMPT.txt`, with `game\` now directly under the college folder.

### 0.6 The Git state

- The repository's top is now `C:\Users\joshk\OneDrive\dev\games\collegefootball`. Branch `master`, the NFL game's whole history up to a763ba5, then the commits of this session (named in `PROJECT_STATE.md`).
- The danger of section 1 is closed: the remote that pointed at the NFL game is renamed `nfl-upstream`, its push address is the text `DISABLED_never_push_to_the_NFL_game`, it fetches no tags, and `master` follows no remote branch. A push fails. There is no `origin` yet.
- The 34 version tags of the NFL game (v0.16.1 to v1.1.0) were deleted from this copy only; they are on the NFL repository and in the NFL game's folder. The college game's first tag will be its own.
- Still to do, in session C0.1b: create the public repository `joshknnd1982/collegeFootball`, add it as `origin` and push. That is a public step and waits for the owner's word. The NFL game's history goes with it (decision CD-2: it is public already, and a fix can then be carried from one game to the other).
- DONE 2026-12-10 in C0.1b: the public repository `https://github.com/joshknnd1982/collegeFootball` is `origin`; master was pushed with the whole history (the NFL game's commits to a763ba5, which its own repository already shows, then the college commits); the remote tip was checked equal to the local commit. `nfl-upstream` keeps its disabled push address. NFL Football 4's changelog moved into `nfl-baseline\` (D-1017).

## 1. What the copy is

- Folder: `C:\Users\joshk\OneDrive\dev\games\collegefootball\nfl4`. About 9,900 files.
- It is a Git repository of its own. Its `origin` is `https://github.com/joshknnd1982/nfl-football-4-audio-game.git`, branch `master`, working tree clean.
- DANGER: until session C0.1 changes that, a commit and push from this copy would go to the NFL game's public repository. No college work is committed before C0.1 has moved `origin` (college-07, session C0.1).
- The NFL game itself lives on, untouched, in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4`. The college game never writes there.
- Language: Python 3.14 (rule r14: the college game stays in Python). Import package `nfl4` in `game\src\nfl4`. Run from source: `python -m nfl4` from `game\src`.
- Version in the code: 1.0.0 (`game\src\nfl4\__init__.py`, VERSION and TITLE). `pyproject.toml` still says 0.1.0 (stale).

## 2. Folders of the copy

- `game\`: the program. `src\nfl4` is 68,406 lines of Python. `tests\` has 288 test files, 4,317 test functions, more than 6,000 collected tests. `tools\` has the build, check and data scripts. `assets\sounds` has the 26 original wavs (2.8 MB), `assets\sounds_nx` 18 made sounds (1.3 MB), `assets\data` the rosters, coaches, surnames and the schedule.
- `spec\`: 4.2 MB of specification, research, design and decisions for the NFL game (list in section 7).
- `rosters\` and `calendars\`: the published copies of the roster files and the 2026 NFL schedule that the NFL game downloads on the player's request.
- `release\`: `installer.iss`, build records, and the built installers and zip (the built files are gitignored).
- `work\`: 1.1 GB of session scratch, gitignored: about 385 scripts, among them every soak and calibration script. They are not in the repository; they exist only in this local copy and in the NFL game's folder.
- `original\`, `extracted\`, `observations\`: Jim Kitchen's original program and what was read out of it. Gitignored.
- `clone\`, `32\`, `64\`: empty leftovers. Delete in C0.1.
- Root documents: the rule files (AGENTS and its parts, CLAUDE.md, the three playbooks, fixesforgames in 17 parts), CHANGELOG.md, README.md, LICENSE, SOUNDS_NOTICE.txt, and the NFL game's own state files (NEXT_PROMPT.txt, PROJECT_STATE in 10 parts, SESSION_LOG in 3, PLAYTEST_LIST in 3).

## 3. The program, package by package

Sizes are lines of Python.

### 3.1 `game\src\nfl4\game\`: the engine and the season

- The game of football itself: `pag.py` 919 (the game as steps), `pag_scrimmage.py` 335, `pag_kicks.py` 397 (the original's kicks), `pag_kicks26.py` 408 (the NFL's 2026 kickoff), `pag_results.py` 348, `pag_breaks.py` 366, `pag_catalog.py` 206, `pag_keepers.py` 71, `gamestate.py` 185, `outcome.py` 58, `playtables.py` 117 (the original's outcome tables).
- The rules seam: `rules.py` 441. It defines the hooks H1 to H15 and the class `ClassicRules`, which answers every hook the way Jim Kitchen's game behaved. The NFL mode is a second class that answers the same hooks (3.2). This seam is where the college rules go in.
- Clocks: `periodclock.py` 91, `gameclock.py` 132.
- League and season: `league.py` 73 (32 teams, 8 divisions; `TEAM_COUNT=32`, `DIVISIONS=8`, `PLACES=4`), `schedule.py` 163 (the original's random 16 weeks), `season.py` 137, `season_mode.py` 127, `season_engine.py` 757 (play-offs and the Super Bowl), `playoffs.py` 336, `standings.py` 164, `tiebreak.py` 337 (the NFL's tie-breakers), `season_texts.py` 50.
- The program around the game: `program.py` 530, `flow.py` 463, `startup_menu.py` 453, `functions.py` 547 (the F9 menu), `spoken_menu.py` 239, `hotkeys.py` 383, `keys.py` 335, `key_list.py` 218 (the master key list, 45 rows), `prompts.py` 444, `setup.py` 173, `names.py` 112, the save menus and summaries, `resume.py` 125, `commercials.py` 115.
- Speech and sound of the game: `speakers.py` 228, `sounds.py` 517, `phrases.py` 233, `scorespeech.py` 37, `banter_markup.py` 354, `line_player.py` 85.
- Helpers: `rnd.py` 116 (the one random source), `vbnum.py` 51 (Visual Basic's number rules, needed only for the exact original mode).

### 3.2 `game\src\nfl4\extras\`: the NFL rules, the plays, the broadcast

- The rules: `nfl_rules.py` 1,107 (class `NflRules`, the hooks), `rules_2026.py` 118 (the rulebook's numbers), `clock.py` 320, `timeouts.py` 162, `overtime.py` 211, `onside.py` 246, `kick_flow.py` 399, `qb_runs.py` 180, `penalties.py` 514, `penalty_flow.py` 813, `fouls_2026.py` 140 (fouls P01 to P33), `penalty_list.py` 120, `review.py` 663 (challenges and the replay official), `rules_menu.py` 283 (the Classic or NFL switch), `tuning.py` 1,077 (every calibrated number).
- The spoken texts: `nx_texts.py` 8,346 lines, GENERATED from `spec\strings_nx.tsv` (about 6,168 texts and 86 remark pools). Never edit it by hand: edit the tsv and run the generators.
- Plays: `extras\plays\catalog.py` 648 (167 offense concepts, 92 defense calls, the special teams entries), `model.py` 823 (the outcome models: pass, run, quarterback run, option, run-pass option, hail mary), `model_data.py` 190 (numbers calibrated to NFL play-by-play data), `calling.py` 381 (the computer's play calling and the two-point chart), `play_menus.py` 318, `descriptions.py` 110, `favourites.py`, `guide.py`, `personnel.py`.
- Playbooks: `playbooks.py`, `playbook_data.py`, `playbook_flow.py`, `playbook_list.py`. Seven styles: Pro Style, West Coast, Air Raid, Power Run, Zone Run, Option, Pressure.
- The radio broadcast: `broadcast.py` 806, `radio_calls.py` 833, `crew.py` 109 (Walt Kessler, Gus Delgado, Nora Banks, "the Gridiron Radio Network"), `crew_menu.py`, `commentators.py`, `remarks.py` 410, `remarks_retired.py`, `classic_radio.py`, `stadium.py` 304.
- Rosters and depth charts: `roster_model.py` 353 (Madden's 22 positions and their families), `roster_file.py` 242, `roster_nfl.py` 601 and `roster_live.py` 290 (the NFL sources), `real_names.py` 581, `nfl_surnames.py`, `quarterbacks.py` 309, `lineup.py` 538, `depth_chart.py` 385, `depth_flow.py` 233, `usage.py` 86.

### 3.3 `game\src\nfl4\extras\franchise\`: the Franchise

53 modules, about 17,000 lines. The league that lasts from season to season.

- The frame: `league.py` 867 (the saved league record), `store.py` 585 and `files.py` (league.sav, JSON, format 21, written safely with a backup, three franchise slots), `mode.py`, `weekly.py`, `menus.py`, `offseason.py` (the stages), `data.py` (`TEAMS=32`, `ROSTER_MAX=53`, 34 engine places, `DRAFT_ROUNDS=7`).
- People: `real_roster.py` 858, `people.py` 574 (morale, holdouts, trade demands), `staff.py` 629 (coaches, job ratings, coordinators), aging and retirement, progression and ratings, camp focus, `injuries.py` 689.
- The NFL's economy: `contracts.py`, `tags.py`, `comp.py`, `market.py`, `signings.py`, `undrafted.py`, `resign.py`, `trades.py` 599, `draft.py` 606, `practice.py`, `squad_moves.py`, `reserve.py` (injured reserve).
- The calendar: `fixtures.py` (18 weeks, 17 games, 6 division games), `calendar_flow.py` (get the latest calendar).
- History: `honors.py`, `history.py`, records, the Hall of Fame, the weekly to-do list and news.

### 3.4 The parts that have nothing to do with a league

- `audio\` (about 1,500 lines): the sound engine, mixer, pitch and pan, the tone generator, the sound families.
- `speech\` (about 2,400 lines): NVDA, JAWS and SAPI 5, five speakers on one queue, the excited voice.
- `ui\window.py` 289: the blank window that receives the keys.
- `data\` (about 6,000 lines): the debug log, the problem report, the settings file, the customization files and their healing, the web download, the paths, the clean exit, and `data\files\` (the original's binary season files and the saved games: three slots plus an automatic save).

## 4. The data files

- `rosters.txt` (2,688 lines): 32 teams, 2,590 player lines. A line is `T01P01 = QB 9 Joe Burrow; age 29; seasons 6`. Lists by prefix (practice squad, injured reserve and so on). Returner lines. Positions: QB HB FB WR TE LT LG C RG RT LEDG REDG DT SAM MIKE WILL CB FS SS K P LS.
- `free_agents.txt` (808 men), `coaches.txt` (one head coach a team), `respellings.txt` (how the voices say hard names), `nfl_surnames.txt` (9,514), `surnames.txt` (the original's 1,708).
- `schedule_2026.txt`: 272 lines like `W01G01 = T08 T28 2026-09-09`.
- Teams are known by an ID (T01 to T32) and a nickname only ("Bengals"); there is no city, stadium or conference record.
- The roster script `game\tools\update_rosters.py` (1,025 lines) reads the NFL teams' own pages, the nflverse data, Sleeper's feed and snap counts. None of these sources has college players.

## 5. Tests, build, release

- Tests: from `game\`, with the environments `%USERPROFILE%\.kitchensinc-venvs\nfl4-64` and `nfl4-32`. The full suite takes about 9 minutes in 64-bit and 13 in 32-bit. The exact commands and their traps are in the copy's `nfl4\NEXT_PROMPT.txt` under "How to run things"; C0.2 carries that paragraph into the college game's own files with the new names.
- The golden transcript `game\tests\data\golden_classic_s73b.txt` (14,188 lines) pins one whole Classic game word for word.
- Soaks and calibrations (20-season franchises, 10,000-game measurements) are scripts in `work\`, not tests.
- Build: `game\tools\build.ps1` (PyInstaller, 64 and 32 bit), `release\installer.iss` (Inno Setup; its AppId GUID is the NFL game's), `make_portable.py`, `release_notes.py`, `exe_smoke.py`, `verify_installer.py`, `bundled_dll_check.py`.
- The player's folder: `%APPDATA%\Kitchensinc Revival\NFL Football 4`.

## 6. How much says "NFL"

Counted by a search for the words NFL, N. F. L., Super Bowl, Madden, AFC, NFC and their spoken forms (MEASURED 2026-11-13):

- `game\src`: 900 places in 172 files.
- `game\tests`: 614 places in 196 files.
- `game\tools`: 67 places in 17 files.
- data files: 28 places in 11 files.
- `spec\`: 1,891 places in 82 files.
- About 360 references to the package name `nfl4` and about 118 names that begin `nfl_` or `Nfl`.
- About 764 places in `src` hold a league number (32 teams, 53 men, 17 games, 18 weeks): most in `nx_texts.py`, `tuning.py`, and the Franchise's `league.py`, `real_roster.py`, `real_names.py`, `staff.py`, `draft.py`, `history.py`.

The files with the most: `extras\tuning.py`, `extras\nx_texts.py`, `game\season_engine.py`, `game\pag.py`, `data\customize.py`, `game\playoffs.py`, `game\extra_texts.py`, `extras\real_names.py`, `game\league.py`, `game\key_list.py`, `extras\rules_menu.py`, `game\flow.py`, `extras\franchise\rosters_flow.py`, `game\season_texts.py`, `extras\broadcast.py`.

## 7. The spec folder of the copy

Kept as the record of where the code came from. College sessions read from it only what they need.

- The original game: GAME_SPEC (5 parts), STRINGS (3), PROCEDURE_INDEX (2), GAP_REGISTER (2), FEATURE_MAP, WAV_EVENT_MAP, SOUND_DESIGN, INVENTORY, CONFORMANCE_MATRIX (3), SURNAMES.tsv, strings_all.tsv.
- The NFL rules and features: NFL_EXTRA_FEATURES (4 parts), NFL_EXTRAS_DESIGN (3), NFL_RULES_RESEARCH (11), NFL_RULES_AUDIT_2026.
- Plays: NFL_PLAYS_RESEARCH (2), NFL_PLAYS_DESIGN, MADDEN_PLAYBOOK_RESEARCH.
- The Franchise: NFL_FRANCHISE_DESIGN (5), MADDEN_FRANCHISE_RESEARCH.
- Rosters and names: NFL_NAMES_RESEARCH, NFL_ROSTERS_53_RESEARCH, NFL_ROSTERS_LIVE_RESEARCH, FREE_AGENTS_AUDIT_2026-10-27, NFL_SCHEDULE_RESEARCH.
- The broadcast: NFL_BROADCAST_DESIGN, RADIO_NFL_STYLE, COMMENTATOR_NAMES.
- The records: DECISIONS (15 parts, D-001 to D-228), OPEN_QUESTIONS (5 parts, 77 items, all closed), CUSTOMIZABLE_CONTENT, STRINGS_NX (8) and `strings_nx.tsv` (the source of every spoken text).

## 8. Keep, replace, rework

### 8.1 Keep as it is (only the package name changes)

- All of `audio\`, `speech\`, `ui\`.
- `data\`: the debug log, system report, problem report, healing, clean exit, voice guard, web download, settings, custom lists, the save shelf.
- `game\`: `rnd`, `keys`, `spoken_menu`, `speakers`, `line_player`, `banter_markup`, `commercials`, the start-up menu, the save menus, `resume`, `gamestate`, `outcome`, `periodclock`, `menus`, `phrases`, `scorespeech`.
- The engine core (`pag`, `pag_scrimmage`, `pag_results`, `pag_breaks`) and the hook design of `rules.py`.
- `extras\plays\model.py` and the shape of the catalog; the broadcast machinery (`broadcast`, `radio_calls`, `crew`, `remarks`), `stadium`, `state`, the mechanics of `penalties`, `clock`, `timeouts`, `depth_chart`, `lineup`, `usage`.
- The build, installer, smoke, latency and release tools.

### 8.2 Replace (the NFL's own things)

- `game\league.py`'s 32 teams and 8 divisions; `game\schedule.py`; `game\playoffs.py`, `season_engine.py`, `season_texts.py` (the AFC and NFC bracket, the Super Bowl); `game\tiebreak.py`.
- `extras\rules_2026.py`, `fouls_2026.py`, `overtime.py`, `onside.py`, `kick_flow.py`, `pag_kicks26.py`: the NFL rulebook, the NFL's overtime and its 2026 kickoff.
- The Franchise's NFL economy: contracts, the salary cap, tags, compensatory picks, the free agent market, trades, the practice squad, squad moves, injured reserve, the draft, undrafted men, re-signing. A college game has recruiting, years of eligibility, redshirts, the transfer portal, a roster limit and name-image-likeness money instead (college-06).
- The data pipeline: `roster_nfl.py`, `roster_live.py`, `real_names.py`, `nfl_surnames.py`, `tools\update_rosters.py`, `update_surnames.py`, the settlement files, `fixtures.py`, `calendar_flow.py`.
- The data: `rosters\`, `calendars\`, `assets\data\*`.

### 8.3 Rework (good code with NFL numbers or words inside)

- `extras\nfl_rules.py` (the hook answers), `extras\tuning.py` (the targets), `spec\strings_nx.tsv` and the generated `nx_texts.py` (the words).
- `game\extra_texts.py`, `help_texts.py`, `key_list.py`, `program.py`, `program_texts.py`, `season.py`, `season_mode.py`, `standings.py`, `setup.py`, `prompts.py`, `flow.py`.
- `data\customize.py` (lists sized for 32 teams and 8 divisions), `data\paths.py` (the folder name).
- `extras\rules_menu.py`, `review.py`, `penalty_flow.py`.
- `extras\plays\catalog.py`, `model_data.py`, `playbook_data.py` (the concepts are football's; the numbers and the mix are the NFL's; college needs far more option football, run-pass options and tempo).
- The Franchise's frame: `league.py`, `store.py`, `data.py`, `mode.py`, `weekly.py`, `news.py`, `honors.py`, `history.py`, `staff.py`, `people.py`, `aging.py`, `injuries.py`, `ratings.py`, `strength.py`. The frame is reusable; it is tied to 32 teams, 53 men and the NFL's stages.
- `extras\roster_model.py` (the position families stay; the mix per team is the NFL's).
- About 196 test files that say NFL somewhere.
- `release\installer.iss` and `game\tools\build.ps1` (names, the AppId GUID, folders).

## 9. What this means for the plan

1. The college rules are a new class on the existing hooks (H1 to H15), beside `NflRules`, not a rewrite of the engine. Where a college rule needs a hook the engine lacks, the hook is added first, with the old behaviour as its default.
2. The biggest structural change is the size of the league: 32 teams with fixed IDs T01 to T32 become a team database of hundreds of schools with conferences, and a week has dozens to hundreds of games. Every place that holds 32, 8 or 4 must read the league's data instead (college-07, phase CP2).
3. The second biggest is the Franchise's economy: about half of its 53 modules are the NFL's economy and are replaced by the Dynasty's (college-06). The frame, the save file, the staff, injuries, history and the weekly flow are kept.
4. The Classic mode (the exact Jim Kitchen NFL game) does not belong in a college game: its teams, plays and rules are the NFL's. The plan removes the switch and Classic's own tests in the college game (decision in college-00); the engine under it stays.
5. The scripts in `work\` that soak and calibrate are the model for the college soaks; the ones the college game needs are copied into `game\tools\` or a tracked `tools\soaks\` folder in C0.3, so they are in the repository this time (rule r9).
