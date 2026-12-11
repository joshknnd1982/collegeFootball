# COLLEGE_ARCHITECTURE: how the NFL program becomes College Football

Written 2026-12-11 in session C2.1 (phase CP2, the design), by Claude Code on Opus 5.5 at effort high. Four helpers that only read (Explore agents; the saves and texts, the counts of 32, 8 and 4, the computer's side, the Classic and N. F. L. rules modes) mapped the code at commit d537ee2; the lead checked each claim used here in the files. No program code was changed. Decisions D-1061 to D-1071 in `spec\DECISIONS.part17.md` record what this file settles. A fresh reviewer checked it before the session ended (section 12).

Status: design for CP3 and CP4. A later session that finds a fact here wrong fixes the code by the facts, corrects this file and names it in its decision.

## 1. What this file settles, and what it leaves

Settled here (Design: C2.1 in `spec\COLLEGE_REQUIREMENTS`): CR-112 (one rule set), CF-01 (Play Now and no count in code), CF-91 (listen to a game), CF-92 (two players at one keyboard), CF-96 (a favourite school), CF-102 (one list component). And for every item first built in CP3 and CP4: the modules it lands in, the order of the work, the tests that guard each step.

Left to other design sessions: the college answers of each rule and the hooks to add (C2.2, `spec\COLLEGE_RULES_DESIGN.md`); the data files' formats, the player IDs, the position list, ratings and the speed budget (C2.5, `spec\COLLEGE_DATA_DESIGN.md`); the plays (C2.3); the Dynasty, including its module names, save and calendar (C2.4a to C2.4e); the crew and sounds (C2.6). Where this file names a module for one of those, the design session may rename it by a D entry.

The words below: "the program" is `game\src\cfb`; "the suite" is the whole of `game\tests` in both environments (`cfb-64`, `cfb-32`); "green" means every test passes and the skips are the named ones. Paths are from `game\src\cfb` unless they start with `game\`, `spec\` or `assets\` (`game\assets`).

## 2. The program today: the facts the design stands on

### 2.1 The rule objects

- `ClassicRules` (`game\rules.py`) holds the hooks H1 to H25 with the original game's answers; the module constants beside it (GO_ON, KICKOFF_2026, MENU_REFRESH and the rest, rules.py:177-217) are shared by the engine (pag.py:49-51) and the NFL rules (nfl_rules.py:110-111).
- `NflRules(ClassicRules)` (`extras\nfl_rules.py`, 1,188 lines) overrides every hook and never calls `super()`; the inheritance only matters because `is_nfl(rules)` is `isinstance(rules, NflRules)` (nfl_rules.py:1187-1188). `NflRules.for_game` rebuilds itself as `type(self)(12 positional arguments)` (nfl_rules.py:205-209), so a subclass must keep that constructor.
- `ClassicRadioRules` (`extras\classic_radio.py`) is Classic with the radio crew.
- `rules_from_settings` (nfl_rules.py:1163-1179) builds ClassicRadioRules unless the setting `rules` is "nfl". The program builds it in app.py:130 and hands it to `Game` (app.py:152-154). `Game(rules=None)` falls back to the bare `CLASSIC` object (flow.py:35, 89) and so does `PlayEngine` (pag.py:82).
- 20 calls of `is_nfl` and `has_broadcast` (19 and 1) in 14 program files decide what a mode offers (the table in section 5.3); `own_mode` reads the setting's word, not the rules object (app.py:115, flow.py:86); broadcast.py:391 tests `rules.name != "Classic"`.
- The NFL book's numbers are `extras\rules_2026.py`, imported as `R` by 10 modules (clock, fouls_2026, kick_flow, nfl_rules, overtime, penalties, penalty_flow, review, state, timeouts); 41 distinct names are read.

Two other meanings of "classic" are NOT the rules mode and stay: the season kind "classic" (a season that is not a franchise, `nx_season_kind`, settings.py:69) and the playbook "classic" (the original's plays inside the NFL rules, playbook_data.py:365, NXM-27).

### 2.2 The teams

- 8 divisions of 4 places: `DIVISIONS = 8`, `PLACES = 4`, `TEAM_COUNT` (game\league.py:14-16); `rename` refuses any other size (league.py:49-50). `TEAMS = 32` is defined again in extras\franchise\data.py:77 and copied in depth_chart.py:24, quarterbacks.py:29, real_names.py:57 and roster_file.py:23; `D.TEAMS` is read 223 times in 32 files. About 650 places in all (about 500 in the program, 150 in tools and soaks).
- Three identities of a team: the pair (division, place); a number 1 to 32; a string "T01" to "T32". Four converters: schedule.team_number and team_pair; franchise league.team_ref and team_index (a bare 4, franchise\league.py:40-46); playbook_flow.team_index (a bare 4); an inline one in franchise\store.py:496.
- The AFC and NFC split lives in playoffs.py:26-27, tiebreak.py:52 and 312, fixtures.py:145-150. ChooseTeam (prompts.py:252-313) walks the 8 by 4 grid with literal wraps. The customize lists name teams `T(\d{1,2})` and divisions `D(\d)`, so they stop at 99 teams and 9 divisions.
- Not a team count: the score table of 32 (playoffs, season_engine, data.py SCORE_TABLE_SIZE); 4 quarters, 4 downs; PLACE_COUNT 34 (roster places, roster_model.py:54, subs.py:37); ROSTER_MAX 53.
- The engine itself knows only sides 1 and 2: `s.teams = {1: g.own_team(), 2: g.opponent_team()}` (pag.py:395), and the names come from the season's division and place (tn1 to tn4).

### 2.3 Saves and files (player folder `%APPDATA%\Kitchensinc Revival\College Football`, data\paths.py:15-25)

- The original's season files (footbal1.dat to footbal6.dat, football.gtp) have no marker and encode the 8 by 4 league.
- A saved game (football.sav, football2.sav, football3.sav, autosave.sav; shelf.py:34-40) is the original's values, then the sections `NX-EXTRAS`, `NX-INFO`, `NX-RESUME` (savedgame.py:35-39, format 1). No section names the game. `NX-EXTRAS` exists only when the NFL rules made an extras record (gamestate.py:162-166), so a Classic save is the original's file byte for byte. `NX-INFO` records `"rules": rules.name` and `"kind"` (save_summary.py:43-46) and nothing reads `rules` back. The extras record carries `rules_year` and refuses any year but `R.YEAR` (state.py:35, 227: NXM-25).
- `settings.txt` says "College Football settings, format 1"; a header of another game is skipped as a note and its values are read anyway. The customize lists say "College Football <kind>, format 1"; another game's header resets the file with a `.damagedN` copy.
- The franchise's `league.sav` says `"game": "College Football franchise"` and `"format": 21` (franchise\data.py:9, 56); league.py:333-337 tests "newer" before the marker, so any JSON with a format above 21 is called newer; about 13 inline migration steps (league.py:325-465, store.py:157-170). 14 test files pin `FORMAT == 21`.

### 2.4 Texts

- The added texts: `spec\strings_nx.tsv` (2,818 rows: id, feature, kind, speaker, text, note) is checked by `work\make_strings_nx.py` and turned into `extras\nx_texts.py` by `work\make_nx_texts.py`. Both scripts are in the gitignored `work\` folder, and the generator still writes to the old path `game/src/nfl4/extras/nx_texts.py` (its line 18). Code reads `X.text("NXF-34", n=...)` at about 1,000 places; test_issue19_elevate.py compares the module with the table.
- The original's texts: `spec\strings_all.tsv` (3,155 rows) is compared with program_texts, season_texts, prompt_texts and phrases by `game\tests\specfiles.py`. `game\tools\make_help_texts_s74a.py` makes help_texts.py and needs `work\lift`.
- Hand-written texts: texts.py, extra_texts.py, save_texts.py, radio_calls.CALLS, the store's notices.
- The master key list `game\key_list.py` makes the spoken special keys, the help's key lines and `game\README_keys.md`; its rows carry a mode ("all", "classic", "nfl").

### 2.5 The computer's side

- 41 comparisons of `wisoff` or `defense` with 1 or 2 in 16 files, and about 44 other tests of a side.
- The rules' `auto_sides` (nfl_rules.py:171) is a real seam: the sides whose time outs, penalty choices and onside kicks the computer decides (12 places in 6 files). The program uses (2,); the test rig `RecordingRules` uses (1, 2) (nflrig.py:66-73), so the suite rarely walks a person's path in those places.
- About 45 places in about 14 extras files take side 1 to be the person; about 8 kinds of state belong to the person (play settings, again, favourites, kick defense, substitutions, Choices, key players, the playbook setting, the coach's name); about 12 texts say "you" or "your", and 22 prompts ask the coach's name. The T key always grants side 1's time out (nfl_rules.py:865-884).
- The engine pairs one person's menu with one computer choice on every play (pag.py:582, 728-786), and the plays' model plays a person's call against the computer's defense call.
- In all, about 80 to 95 places in about 22 files. It is not one seam (D-1069).

### 2.6 Tests

- 306 files, 4,487 test functions. A grep of each file's markers (a heuristic, not a reading): 40 files (about 545 tests) stand only on Classic, 109 (about 1,563) only on the NFL rules, 97 (about 1,665) on both, 60 (about 714) on neither.
- The rigs: `gamerig.Rig` builds `Game` with no rules (so Classic) and forces `settings.game.rules = "classic"` (gamerig.py:226); pagrig, seasonrig, programrig and savesrig stand on it; `test_functions.rig_for` forces Classic too and 11 files import it. nflrig and tkeyrig put an NflRules object on that Classic rig; frrig and drrig set the NFL rules through the setting.
- The step tests of pag_* and season_* script every draw of the original; the NFL rules add draws, so they cannot simply change rules.
- Helpers imported from Classic test files by others: test_pag_scrimmage (first_handoff, quiet_snap_count, first_dropback) by five files; test_pag_games (lively_policy, spy_game) by nine; test_functions.rig_for by 11; test_season_games, test_season_week, test_pag_breaks and test_rc_radio_calls.classic_game by one or two each.
- The Classic golden transcript `game\tests\data\golden_classic_s73b.txt` (14,188 lines) and test_pag_golden.py (seed 2034, the lively player); bc3 and bc4 require ClassicRadioRules to make the same draws; the draw fingerprint `game\tools\soaks\draw_fingerprint.py` plays 3 Classic and 3 NFL games against `baseline\draw_fingerprint_c03.json`.
- Tests that read the gitignored `work\` at the top of the repository and skip without it (Q-1040): test_pag_games (pause_table_s43), test_conformance_gaps (s81), test_league and test_playoffs (lift), test_prompt_texts (lift), test_c14_college_radio_guide (radio).

## 3. The shape at the end of CP4

One rule set, `CollegeRules`, built by the program for every game; the engine and its hooks as they are; the teams read from a league of real schools; Play Now as the only way to play (the 0.1.0 test build: one game between any two FBS or FCS schools); the original 32-team season and the NFL Franchise kept out of the player's path until the Dynasty replaces them in C7.1.

### 3.1 The modules (new or renamed, by the session that makes them)

| Module | What it holds | Made in |
|---|---|---|
| extras\college_rules.py | `CollegeRules`, which is `NflRules` renamed, then given college answers area by area | C3.1, then C3.2 to C3.7 |
| extras\rules_college.py | the college book's fixed numbers, each with its rule's citation (the plan's name kept) | C3.1 (frame), C3.2 to C3.7 |
| extras\rules_years.py | the rules-year table's reader (section 6) | C3.1 |
| assets\data\rules_years.txt | the values that change by season | C3.1 (C2.2's keys), C4.5 (in the manifest), C7.x (season keys) |
| extras\fouls_college.py | the foul table, made from `spec\college_fouls.tsv` (the plan's name) | C3.6 |
| schools\ (a new package: ids.py, database.py, matchup.py) | the school IDs, the league data and its answers, the Matchup | C4.1 |
| game\long_list.py | `LongList`, the list component of CF-102 | C4.1 |
| game\team_choice.py | the team choice: levels, conferences, schools | C4.1 |
| game\play_now.py | Play Now: builds a Matchup and starts the game | C4.1, C6.3a |
| extras\listen.py | listen to a game (CF-91) | C6.3b |
| game\tools\make_nx_texts.py, check_strings_nx.py | the text table's generator and checker, moved from `work\` | C3.1 |
| game\tools\update_teams.py | the schools from the NCAA Directory | C4.1 |
| game\tests\data\golden_college.txt and test_college_golden.py | the college golden transcript (section 9) | C3.1, frozen in C3.9 |

The schools package has no speech and no menus, so the Dynasty, the tools and the tests use it without a program around it. The menus stay in `game\`, the rules in `extras\`, as today. `rules_2026.py` loses each name when its college value lands in `rules_college.py`, and is deleted when it is empty (by C3.7; C3.9 checks). `overtime.py`, `clock.py`, `timeouts.py`, `review.py`, `penalties.py` and `penalty_flow.py` keep their names and get college contents in their sessions; `fouls_2026.py` is deleted when `fouls_college.py` replaces it (C3.6); the NFL's 2026 kickoff (`pag_kicks26`, Kick26Steps, KICKOFF_2026) leaves in C3.5.

Test rigs keep their file names (nflrig, frrig, drrig) until the session that rewrites their area: no player hears a test's name, and renaming 160 files at once hides real changes in the diff.

## 4. The team database and IDs (CF-01, CF-102; the base of C4.1 to C4.5 and C7.1)

### 4.1 IDs

- A school's ID is a short ASCII name: lowercase letters, digits and hyphens, 3 to 40 characters, made once from the school's usual name (for example `north-plains-state`, a made-up school). It never changes and is never given to another school: a school that renames itself or changes level keeps its ID, and only its name fields change.
- Conferences have IDs of the same form; independents are a conference entry of their level (`independent-fbs`), so every school is in one conference in every season.
- Levels are a short fixed list in the data (`fbs`, `fcs` in 1.0; `d2`, `d3`, `naia`, `juco` in CP12), never a number in code.
- The NCAA's own organization number is a separate field. The scripts link sources by it, never by look-alike names (rule 0.34's lesson).
- Player IDs are C2.5's.
- Why names and not numbers: a save, a log line or a customize file is readable; a data update that adds or removes a school moves no other school; the player's own names and sounds for a school are keyed by an ID that survives every update.
- In memory, a loaded league gives every school a dense index (0 to n-1) for arrays and the fast simulation. The index is never written to a file or a save.

### 4.2 What the league data answers

`schools\database.py` loads the shipped data files (C2.5 sets their format; the player's own customize copies override names and sounds, rule 0.19) and answers: the levels; the conferences of a level in a season; the members of a conference in a season (membership is by season, since schools move); a school's record (names said and short, city, stadium, colours as words, level, conference, NCAA number); the counts. Rivalries, trophies, stadiums' home-field values and bowls come in C4.5 from the same package. Every caller asks; no caller counts.

### 4.3 No count in code (CF-01)

- The rule: no number written in the code decides how many teams, conferences, divisions, places in a conference, games, weeks or play-off places there are. Each comes from the league data or the rules-year table.
- The test (C4.1): it scans the program for the names of section 2.2 (DIVISIONS, PLACES, TEAM_COUNT, TEAMS, REGULAR_WEEKS, MAX_REGULAR_WEEKS, the converters) and for `range(32)`, `range(8)`, `range(4)`, `% 4`, `// 4`, `1..32` loops in modules that handle teams. An allow-list `game\tests\data\count_allow.txt` names each other kept literal with its reason (the score table, the quarters, the downs, roster places until C4.3).
- The order of the 650 places:
  1. Play Now's path in C4.1: the engine's two teams, the team choice, the team names, real_names' team_index, playbook_flow.team_index, the radio's team words, the customize lists of names.
  2. The roster places in C4.3 (PLACE_COUNT, ROSTER_MAX, the TEAMS copies in depth_chart, quarterbacks, real_names, roster_file).
  3. The fenced modules in C7.1 (section 4.5).
  4. The tools and soaks with the code they measure.

### 4.4 The Matchup: what a game is given

`schools\matchup.py` holds a frozen record:
- the two schools (side 1 and side 2, by ID);
- which side is at home, or a neutral site;
- the season, which is also the rules year;
- the weather, the quarter length and the difficulty (C6.3a);
- who plays each side, a person or the computer (section 8);
- the seed.

Play Now (C4.1, C6.3a), listen mode (C6.3b) and the Dynasty's week (C7.1) each build one. `Game.play_game(matchup=...)` hands it to the engine: `own_team()` and `opponent_team()`, the real names, the coaches, the playbooks and the crew's team words read the Matchup and the league, never the 32-team season's tn1 to tn4. The engine keeps its sides 1 and 2. Side 1 is the person's side in Play Now; home and away are a separate field, so a person may be the visitor.

### 4.5 The fence: what leaves the player's path in C4.1 and waits for C7.1

The original's 32-team season and the NFL Franchise are not converted to the league data in C4.1: C7.1's Dynasty replaces them (DY-68, DY-69), and converting code that is about to be replaced is waste (D-1065).

So C4.1 takes them out of the player's path:
- the start-up menu's season and franchise choices;
- the season question;
- the F9 Franchise item;
- the top menu's season items.

`game\tests\data\dormant_until_c71.txt` lists their modules (season_mode's ClassicSeason, schedule, standings, playoffs, tiebreak, season_engine, the season files of data\files, game\league.py, extras\franchise\). Their tests keep running on the old 32-team fixture, so the suite stays green and their parts stay usable for C7.1. CF-01's count test skips only the listed modules. C7.1 empties the list: each module is reused on the league data or deleted, and a test fails while the list is not empty after C7.1.

The 0.1.0 test build is Play Now only, as college-07's C4.6 says.

### 4.6 The team choice and the favourite school (CF-01, CF-96)

- The team choice (`game\team_choice.py`, C4.1). It first offers the favourite school when one is set, then "all schools by name", then the levels. A level lists its conferences, with the independents as an entry; a conference lists its schools. Every list is a LongList.
- The team ratings are said with each school (CF-99, from C2.5). Home, away or neutral and the game's settings come in C6.3a.
- The favourite (C6.3a). It is a school ID in `settings.txt` (`favourite_school = <id>`, empty by default). It is asked once, at the first Play Now after C6.3a, with "no favourite" as an answer and never required. A favourite whose ID leaves the data is dropped with one sentence.
- Quick game in three Enter presses: Enter on Play Now in the top menu; Enter on "Quick game: <favourite> against <its main rival>" (the rival from C4.5's rivalries, else a school of its conference); Enter on the summary sentence, which starts the game.
- The favourite's score is read first wherever scores are read (the Dynasty's scoreboard, C7.x).

### 4.7 The list component (CF-102, C4.1)

`LongList` is built on the present `ListPicker` (spoken_menu.py:125), which already has Up and Down, Page Up and Page Down, Home and End (with the stand-in keys of rule 0.38), Enter, Escape and the typed search.

It adds:
- The opening sentence: the title, the count, and the order and filter in use ("266 schools, by name").
- Letters that jump to the first item with that start (the present type-ahead, one second).
- Tab, which opens a short menu of the sort orders and filters the list offers (each list supplies its own: schools by name, conference, level or rating; prospects by position, stars, state). Tab is used today only in yes or no questions.
- A key that says the place ("item 12 of 266"), chosen in C4.1 from the keys the master list leaves free, never T.
- No page size: Page Up and Page Down move ten items.
- The hint sentence that names the keys, said in the first three runs (rule 0.28 (2)).

Its keys get their row in key_list.py, the help and the README (rule 0.24).

## 5. CR-112: the Classic switch and the N. F. L. rules choice leave the player's path

### 5.1 The choice of design

`CollegeRules` is `NflRules` renamed (D-1062), not a copy beside it.

Why:
- A copy would turn off the 20 gates that test `isinstance(rules, NflRules)`: the real names, ties, the referee's role, the customize files and the franchise items.
- `for_game` rebuilds with `type(self)`.
- A rename leaves one class to change, so no NFL answer survives unseen behind a college override.

`ClassicRules` stays, as the hooks' defaults and as the engine's test baseline: about 545 step tests script the original's draws through it. CR-112 keeps the engine and its hooks. No player reaches ClassicRules after C3.1.

A test stays when it checks the engine (steps, draws, sounds, files) and would hold under any rules object. A test leaves when it checks a Classic feature that a player could reach: the switch, the original's whole transcript, the Classic help, the Classic music, ClassicRadioRules.

### 5.2 The order in C3.1 (each step its own commit, the suite green in both environments after each)

1. Tools first. `work\make_strings_nx.py` and `work\make_nx_texts.py` move into `game\tools\` (as check_strings_nx.py and make_nx_texts.py) with the output path corrected. A test runs the generator into a temporary folder and requires the committed `nx_texts.py` byte for byte. Nothing the player hears changes.
2. Helpers out of the Classic test files. Every helper other files import from test_pag_scrimmage, test_pag_games, test_functions, test_season_games, test_season_week, test_pag_breaks and test_rc_radio_calls moves into a rig module (`game\tests\enginehelp.py`); the importers change their import. No test is removed.
3. The rigs say their rules. `Game` and `PlayEngine` lose the default `rules=None`/`CLASSIC`: the program passes its rules, and every rig passes `rules=CLASSIC` (or its NFL object) by name. A program path that forgot its rules then fails at once instead of playing Classic in silence.
4. The rename, by a script run once (kept in the session's scratch folder; its result is the commit):
   - `extras\nfl_rules.py` becomes `extras\college_rules.py` by git mv;
   - `NflRules` becomes `CollegeRules`, and `is_nfl` becomes `college_rules_in_use` in the program and the tests;
   - the rule objects' NAME is unchanged in this step.
   It is a pure rename: the draw fingerprint's three NFL games and their tests are unchanged.
5. The college golden is recorded for the first time (section 9). The draw fingerprint drops its three Classic games; its baseline keeps the NFL three under their new name.
6. The player's path, with the tests of what leaves (one commit, since the switch's tests fail without its code):
   - `rules_from_settings` always builds `CollegeRules`, NAME "College rules".
   - The Rules menu's item 1 and its texts (NXM-08, NXM-09) leave, and so do the NXM-22 suffixes (rules_menu.py:56-110, 242-246; depth_flow.py:28 and 50; quarterbacks.py:121 and 139) and NXJ-Q20; their rows in the table are marked NOT SAID. F9's Rules item keeps its other items.
   - `settings.txt`'s `rules` line is read and ignored with one log line, as `nx_commentator` is (settingsfile.py:352-356), and is no longer written.
   - `own_mode` always answers the game's own mode: the music and celebration slots of rule 0.31.
   - `apply_rules_setting` leaves.
   - The customize files of the extras are always read (app.py:133, flow.py:173).
   - saved.py's question NXM-24 leaves. A saved game from the N. F. L. rules or from Classic opens under college rules after one sentence (a new row; CR-112). An extras record that cannot be read still says NXM-25.
   - `classic_radio.py` leaves.
   - key_list loses its "classic" rows, and the help filter by mode goes; README_keys.md is made again.
   - The About texts that offer Classic (extra_texts.py:67-69, 324) change.
   - The Classic golden test, `golden_classic_s73b.txt`, the ClassicRadioRules equality tests of bc3 and bc4, and the switch and question tests leave: test_nx_settings :41 :188, test_nx_qb :167 :215, test_nx_playbook_settings :72, test_nx_review_extras :53, test_sx9_switches :184, test_nx_save :202 :208, test_nx_pending_save :154, test_bc3_radio_crew :315-320, test_rc_radio_calls :329, test_issue15_batted_pass :48.
   - The tests that compare with the original's extracted files in `work\` (pause_table_s43, s81, lift) leave with the comparisons they make (Q-1040).
   - The rig line that forces `rules = "classic"` (gamerig.py:226, test_functions.py:56) leaves once nothing reads the setting.
   - CR-112's own test is added: no spoken menu, setting, key or help text offers Classic or the N. F. L. rules (a scan of the texts the program can say); an old save marked with either opens after one sentence; a seeded game from the program's path runs CollegeRules.

### 5.3 The mode gates and the session that removes each

After C3.1 no player reaches the gates' Classic side, but tests on ClassicRules still do. Each gate goes in the session that rewrites its area:

| Where | What it decides | Leaves in |
|---|---|---|
| app.py:115, flow.py:86 (own_mode) | the music and celebration slots | C3.1 |
| app.py:133 and 137, flow.py:173 | the extras' customize files | C3.1 |
| depth_flow.py:28, 50; quarterbacks.py:121, 139 | NXM-22 and NXJ-Q20 | C3.1 |
| saved.py:70 | the question NXM-24 | C3.1 |
| season_engine.py:219 | ties | C3.3 (no ties anywhere) |
| hotkeys.py:254-257; broadcast.py:391 | the referee's voice role | C3.8 |
| pag.py:439, 445 | real names in the game | C4.3 |
| prompts.py:175 | the real coach offered | C4.4 |
| functions.py:141; startup_menu.py:75, 84, 397; season_mode.py:72; program.py:210 | the franchise and season items | C4.1 (off the path), C7.1 (gone) |
| franchise\menus.py:51; franchise\mode.py:183, 314; franchise\weekly.py:373 | the franchise's own checks | C7.1 |

Each session that removes a gate rewrites the tests that took its Classic side on CollegeRules, or deletes them when they test only the Classic side. C3.9's audit lists every use of ClassicRules that is left and says why it stays.

### 5.4 The other CP3 sessions, in the same pattern

Each of C3.2 to C3.7, for its area:
1. The college answers in `CollegeRules` and their numbers in `rules_college.py` (each name leaves `rules_2026.py` as it lands).
2. The area's NFL tests become CR tests: the item's own test of `spec\COLLEGE_REQUIREMENTS`, each named by its CR ID.
3. The gates of its area lose their Classic side (section 5.3).
4. The college golden and the fingerprint are recorded again on purpose (section 9).
5. The area's NFL-only module goes: overtime's NFL periods in C3.3; the 2026 kickoff in C3.5; fouls_2026 in C3.6; the NFL's replay and challenges in C3.7.

The clock's two-minute warning and the NFL time-out rules go in C3.2 (C2.2 says what replaces them).

C3.8 changes the words: the help F5 to F7, the key list, the referee, and the rows of the text table for the rules, and turns on the no-NFL-word test for those areas. The help no longer depends on `work\lift`: C3.8 writes it as rows of the table or as a committed source, so a fresh clone can make every shipped text (D-1067).

C3.9 audits, records the audited golden and freezes it.

## 6. The rules-year table (D-1064)

- Fixed numbers of the book go in `extras\rules_college.py` as constants with their citations, as `rules_2026.py` does now; its `BOOK` names the edition (2026).
- Values that change from one season to the next go in `assets\data\rules_years.txt`. It is a tab-separated text file with a header line naming the game and its format; each row has a key, the first season it holds, the value and its source (a rule number, a research ID or a decision).
- `extras\rules_years.py` reads it: `RulesYear.for_season(season)` gives a frozen record of every key's value in that season, the row with the latest first season at or before it.
  - A season after the newest row gets the newest values: the rules stay at the newest known year until the table is updated (D-1010: a dynasty follows the real changes the table knows, or a player's frozen year).
  - A season before the first row is a data error found by the table's test.
  - An unknown key, or a key with no row, fails the test.
- C2.2 lists the playing-rule keys; C2.4a to C2.4e list the season keys (the play-off's size and byes, the automatic bids, the championship games, the signing and portal windows, eligibility).
- `CollegeRules.for_game` takes the Matchup's season and keeps `self.year = RulesYear.for_season(season)`; the flows read `rules.year.<key>` for those values and `R.<NAME>` for the fixed ones.
- The table is a data file in the update manifest of CF-113 (C4.5), so a new season's numbers reach players without a program build. A change of logic still needs a build, and the yearly upkeep says which it is.
- A saved game records its season; the values are rebuilt from the table when it is opened, never saved. The extras record's exact-year check (state.py:227) becomes "a season the table can answer", so a saved game from last year opens.

## 7. Saves, markers and files (D-1066)

1. Saved games (C3.1, C4.1).
   - C3.1: `NX-INFO` adds `"game": "College Football"` and the season; its `rules` field is the rules object's NAME, "College rules".
   - C3.1: a saved game whose info says Classic or N. F. L. rules (or has no extras section) opens under college rules after one sentence (CR-112).
   - C4.1: the saved-game format becomes 2 and records the two school IDs and the Matchup. A saved game without school IDs (it names the old 32-team grid) is refused in one sentence. Its file is never changed or deleted (rule 0.23).
   - The `NX-INFO` `rules` field is read from now on, to say which save is which in the start-up choice.
2. Settings (C3.1).
   - Retired keys are read and ignored with one log line: `rules` now; others as their areas leave.
   - A settings file whose header names another game is not read: defaults are used, the file is kept as `settings.othergame1.txt` and one sentence is said. This mends today's trap of reading another game's values.
3. Customize lists (C4.1). Team names and sounds are keyed by school ID; the T and D lists leave with the 32-team grid (fenced, section 4.5). The `.damagedN` rule stays.
4. The Dynasty (C7.1, DY-69). Its own marker ("College Football dynasty") at its own format 1. Its loader checks the marker before the format (today's order is the other way round). A franchise save of the NFL kind (including one marked "College Football franchise", the copy's old marker) is refused in one sentence and its bytes are left unchanged. CF-114 (saves across the college game's own builds) is designed in C2.4a.
5. The original season files (footbal1.dat to footbal6.dat, football.gtp) are read only by the fenced season (section 4.5). C7.1 decides whether the Dynasty ignores them or offers to remove them.

## 8. The computer's side, listening and two at one keyboard (CF-91, CF-92; D-1069, D-1070)

### 8.1 The seam

The Matchup says who plays each side: `control = {1: PERSON or COMPUTER, 2: PERSON or COMPUTER}`.
- The rules' `auto_sides` is computed from it (the computer's sides), so there is one source of truth.
- The engine's play step asks `control[side]` who calls: a person gets the menus, the computer gets its chooser for that side.
- The tests of each control use the program's control, never the rig's default `auto_sides = (1, 2)`, which hides the person's paths.

### 8.2 C6.3b, listen to a game (CF-91): both sides the computer

- The engine's computer choosers (today the computer chooses only on side 2 in pag: `_defense_choice`, `_offense_choice`) take the side as an argument.
- The extras that choose for the computer on side 2 only also choose for side 1:
  - the pin punt (kick_flow.py:302) and the receiving call (kick_flow.py:277);
  - the resting starters (subs_flow.py:344-360);
  - the own-half field goal (pag_kicks.py:70).
- No person coaches. T, C, U and the other coach's keys say in one sentence that nobody coaches a game being listened to.
- Listen mode's own keys go through the master key list (rule 0.24), never T (0.22). C6.3b chooses them:
  - pause and go on;
  - a faster or slower pace, by the pauses' lengths;
  - skip to the next score or the next quarter. A skip simulates silently with the same draws and then says the score.
- The crew's words are neutral (Q-1045's default).
- The Dynasty part, listening to any game of the week, comes in C7.1 with the weekly menu (D-1070 adds C7.1 to CF-91's Build).

### 8.3 C7.11, two people (DY-55 and CF-92): both sides a person

The work, once, for the Dynasty's two-coach game (DY-55, already IN 1.0 for C7.11) and for Play Now (CF-92):
- the about 45 places that take side 1 as the person, keyed by the side being coached;
- the person's state (section 2.5) kept per side;
- the "you" texts naming the coach whose turn it is;
- both calls of a play taken from people, the defense's first, with the plays' model playing a person's defense call;
- whose time out a T is when two people coach (C2.4a settles it: the coach whose menu is open; while the ball is live, a kept T belongs to the coach who pressed it during his own call).

The hard part is not the code: one keyboard and one sound output mean the second coach hears the first coach's call. Q-1047 asks players on GitHub how they want a call kept secret. The default, until they answer: before each call the game asks the other coach to take off his headphones or step away, says when he may listen again, and confirms a call with "called" and no play name.

CF-92 then costs only a Play Now choice ("two players"). It moves from C6.3a to C7.11 (D-1069): verdict IN 1.0 kept, first heard 0.5.0.

## 9. The college golden transcript and the fingerprint (D-1068)

- `game\tests\data\golden_college.txt` and `game\tests\test_college_golden.py` replace the Classic golden in C3.1. The game:
  - one whole seeded game from the program's own rules object (CollegeRules with every switch at a new player's default);
  - the lively player of test_pag_games (moved to the rig module in C3.1, step 2);
  - recorded as today: say, stop, sound, pause, draw and key events.
- Its two teams are two made-up fixture schools named in the rig, not data files, so a roster, team or schedule update never moves it. From C4.1 the rig hands them in as a fixture Matchup.
- From C3.1 to C3.8 each session that changes play records it again on purpose (`CFB_RECORD_GOLDEN=1`), reads the diff and names the change in its commit. C3.9 records the audited one; from then on a new recording needs a D entry, as the NFL game's golden did.
- The draw fingerprint (`game\tools\soaks\draw_fingerprint.py`) plays three seeded college games from C3.1. Its baseline is recorded again on purpose by every session that changes draws, with the reason in the commit; C3.9 records the audited baseline.
- The golden pins one game and the fingerprint pins the draws of three. Neither proves a rule right; the CR tests do that.

## 10. The text table (D-1067)

- One master table stays: `spec\strings_nx.tsv`, checked and made into `extras\nx_texts.py` by the two tools moved in C3.1. A text the program says is a row or a hand-written module checked by a test; no shipped text depends on a gitignored file.
- A row whose job stays keeps its ID and gets college words in the session of its area. A row that is no longer said is marked NOT SAID and kept as a record. A new concept gets a new row in a group letter not yet used; the table's header lists the groups.
- The original's strings (`spec\strings_all.tsv`) get a status column in the session that first changes one of them (C3.8 for the rules, C4.1 for the team words): KEPT, CHANGED (the new words are a row of the college table) or NOT SAID. specfiles.py then compares only the KEPT rows with the code.
- The no-NFL-word test (`test_college_no_nfl_words.py`) is turned on area by area: rules (C3.8), teams and rosters (C4.6), the broadcast (C6.x), the Dynasty (C7.1, DY-68).

## 11. The build order for CP3 and CP4

The plan's order stays; each session adds the architecture's steps below. "Suite green" after each step; commits pushed (rule 0.35).

- C3.1: section 5.2, steps 1 to 6. Also `rules_college.py` (BOOK and the citation frame), `rules_years.py` with C2.2's first keys, the saved year check of section 6, the settings fixes of section 7.2, and the saved-game sentence of section 7.1. CR-112 is built.
- C3.2: the clock (CR-11 to CR-23, CR-73, CR-74, CR-76): its R names move to `rules_college.py` or the table; the two-minute warning goes; Q-1046 is read and its default built.
- C3.3: overtime (CR-01 to CR-10); the ties gate (season_engine.py:219) and every tie in results, records, saves and the crew's words go.
- C3.4: catches, the runner down, fumbles, scoring and the try (CR-24 to CR-35).
- C3.5: the kicking game (CR-36 to CR-48); the 2026 kickoff modules leave.
- C3.6: penalties (CR-49 to CR-55, CR-58 to CR-65, CR-75); `fouls_college.py` from `spec\college_fouls.tsv`; fouls_2026 leaves.
- C3.7: targeting, replay and challenges (CR-56, CR-57, CR-64, CR-66 to CR-69). `rules_2026.py` is empty and deleted.
- C3.8: the words (CR-70 to CR-72, the rules half of CF-103). The referee gates go; the help is independent of `work\lift`; the no-NFL-word test is on for the rules.
- C3.9: the audit; the golden and the fingerprint frozen; the list of ClassicRules' remaining uses.
- C4.1:
  1. The schools package with a fixture league whose conferences have 3, 7, 11 and 17 members, plus independents, so no size is assumed.
  2. update_teams.py and the real FBS and FCS files.
  3. LongList (CF-102).
  4. The team choice with the ratings said (CF-99).
  5. Play Now's first form on the Matchup (CF-01).
  6. The fence (section 4.5) and CF-01's count test.
  7. Saved-game format 2.
  8. The customize lists keyed by school ID.
  9. Made-up rosters at real positions, so the game plays before real rosters arrive.
- C4.2: the roster script (as planned; D-1058's second source).
- C4.3: the roster in the game. Roster places from C2.5's position list (PLACE_COUNT, ROSTER_MAX and the TEAMS copies leave); the real-names gate goes.
- C4.4: coaches and the FCS; the real-coach gate goes.
- C4.5: the season's data; the manifest (CF-113) with `rules_years.txt` in it; the version check (CF-112).
- C4.6: the no-NFL-word test on for teams and rosters; the 0.1.0 test build.

## 12. The review

A fresh reviewer (Tier 3, effort high, read-only, given the code and the requirements but not this file's reasoning) checked this file against the code and the requirements on 2026-12-11. Its findings and how each was settled are in D-1061.
