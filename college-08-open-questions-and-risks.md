# college-08: open questions, risks, and what the plan does not know yet

Written 2026-11-13 in the planning session. The decisions already made are in college-00 (CD-1 to CD-17). This file holds what is still open. Session C0.1 carries these items into the game's `spec\OPEN_QUESTIONS` file in its format (ID, question, why it matters, status, answers-by, answer, tag, session), and every session sweeps them (AGENTS.part02.md 3.2.1).

Copied 2026-12-10 (session C0.1b) into `spec\OPEN_QUESTIONS.part05.md` as Q-1000 to Q-1041, in CQ order (CQ-1 is Q-1000, CQ-80 is Q-1041); from now on a session sweeps and answers them there, and this file keeps the risks and the longer text.

Statuses: owner-needed (only the owner can answer), open (a named session answers it), accepted-default (the plan goes on with a recorded default until a session's evidence confirms or breaks it).

## 1. The owner's one decision

- CQ-1 Real college players' names in the public repository. Status: owner-needed, asked before session C4.2. Why it matters: it is a public act with a legal side (college-03 section 5: real college players in a game is what the old NCAA video games were sued over, and the courts ruled for the players; a free text game is much less like those games, and no case about one is known). Choices, the recommended one first:
  1. Real names, as your rules 0.19, 0.32 and r13 say, with the four safeguards (the players in a separate data file, a made-up-rosters option, removal on request, facts only).
  2. Made-up players in the repository and the installer; each player's own copy of the game fetches the real rosters from the schools' pages when he asks.
  The plan is built so that either answer costs no rework: both need the roster script, the made-up-roster generator and the same file format.

## 2. Owner steps that are not decisions

- CQ-2 A free API key for CollegeFootballData (a sign-up with an e-mail address). Status: owner-needed, optional, asked once in C1.2. Without it: the schools' pages are the roster source anyway; schedules, stadiums and the play-by-play data for calibration would need other sources (the conferences' pages; C1.3b names them).
- CQ-3 Listening to each test build (gates G3 to G6) and the word for 1.0.0 (G7).

## 3. Open questions with the session that answers each

Rules:

- CQ-10 Does the NAIA play by the NCAA rulebook, and do the junior colleges? C1.1.
- CQ-11 The three items concluded from the book's silence (no limit on who covers a punt, no reporting as eligible, no illegal contact foul): the rule text or an official interpretation. C1.1.
- CQ-12 Model the hash marks or not (CR-47): does a kick's angle and the offense's choice of ball placement earn its cost in menus and speech? C2.2. Default: a small make-rate effect, no extra question to the player except on tries and in overtime where the book gives him the choice.
- CQ-13 Do the lower levels play without a replay booth (CR-69)? C2.2. Default: replay everywhere.
- CQ-14 What the NFL engine does today for the momentum exception, the fair-catch kick and blocked-kick advances, so the session knows whether each is new or a change. C1.1 reads the code.

Teams and data:

- CQ-20 Each conference's exact tie-breakers and title-game rule, per season. C1.2.
- CQ-21 The terms of the NCAA Directory API and of the school sites as a class; whether CollegeFootballData's operator allows a roster file checked against his data to be published. C1.2 (asks the operator by his public contact if the terms page does not say; a "no" only removes the cross-check from the published path).
- CQ-22 A source for coordinators and for what each team runs. C1.2 and C1.3b. Default: the schools' staff pages and season articles, settled by hand per team.
- CQ-23 Depth charts below the FBS. Default: the staff model orders them; the file says so. C4.3 confirms.
- CQ-24 The official team counts of the NAIA and the junior colleges; Chicago State's conference; the one-school difference in Division II. C1.2.
- CQ-25 Plain names for the bowls whose only name is a sponsor's. C1.2.
- CQ-26 Whether real past champions and records are wanted in 1.0 (default: after 1.0, C12.6).
- CQ-27 How hard names are respelled for the voices at this scale (30,000 players): the NFL game's respellings file by hand does not scale. C2.5. Default: a rule-based respeller for common patterns, the schools' printed pronunciation guides where they exist, and the customize file for the rest.

The model game:

- CQ-30 The unconfirmed list of college-04 section 9 (whether its FCS teams are real, its bowls, its polls by name, the offseason's order, the recruiting board's size, the offer cap, its tempo options and trick plays, contracts). C1.3a.

Plays:

- CQ-40 Which public play-by-play data exists for college football, for which levels and seasons, under what terms, and how big it is. C1.3b.
- CQ-41 The option pitch and the kick as timed moments: do they add fun by ear or only stress? C5.5 builds them off by default; the owner's ear decides (gate G4).
- CQ-42 How tempo is said so that it never slows the menus. C2.3.

Dynasty:

- CQ-50 The speed of a week with hundreds of games and the size and write time of the save, on the owner's PC. C0.3 measures the baseline, C2.5 sets the budget. Risk R-2.
- CQ-51 The size of the recruiting board and the number of offers; how the other schools recruit quickly but believably. C2.4b.
- CQ-52 How the 2027 changes (the age-based eligibility, the 24-team playoff, the 14-week season, the end of four conferences' title games) enter a dynasty that began in 2026: by the rules-year table, with the player's choice to freeze the rules of one year. C2.4a. Default: follow the real rules as they change.
- CQ-53 The names of the polls (default: "the media poll" and "the coaches poll"). C2.4e.
- CQ-54 Whether the real transfer portal's entries of the current winter are researched as a starting list (default: no). C2.4d.
- CQ-55 Play between coaches over the internet (default: not in 1.0). C2.4a.
- CQ-56 The lower levels' roster and scholarship rules (FCS, Division II, Division III, NAIA). C1.2.

Broadcast and sound:

- CQ-60 Where whole college radio broadcasts can be had for the study of rule 0.33. C1.4 (the Internet Archive first).
- CQ-61 The crew's new made-up names, checked against real people by a web search. C2.6.
- CQ-62 Whether the project makes a drumline or band-like bed with its tone generator, or ships only slots (default: slots only, rule 0.31). C2.6, then the owner's ear.

The folder and the tools:

- CQ-70 Does any test or tool read the NFL state files from the root, so that moving them to `nfl-baseline\` breaks something? C0.1 (a search before the move).
- CQ-71 Do the build and smoke tools work unchanged after the package is renamed? C0.2.
- CQ-72 How fixes made later in the NFL game reach the college game and the other way round. Default: the remote `nfl-upstream` is fetched and single fixes are carried over by hand with their tests; shared code is NOT moved into `games\shared\` during this project (it would put two games at risk at once); the session that carries a fix says so in both games' logs. C2.1 confirms.

## 4. Risks

- R-1 Size of the work. A second rulebook, 266 schools, 30,000 players and a Dynasty that is larger than the NFL Franchise. Kept in hand by: phases that each end in something the owner can hear (four test builds before 1.0); the Dynasty designed and simulated on paper before a line of it is built; nothing removed from the NFL base until its college replacement passes its tests.
- R-2 A league of hundreds is slow or its save is huge. Kept in hand by: the measurements of C0.3 and C2.5 before the Dynasty is designed; simulation depth by distance from the player (DY-52); the split save (DY-53); budgets that are tests.
- R-3 The Dynasty is too much to hear. The model game's recruiting is screens of tables. Kept in hand by: design for the ear first (DY-24), a spoken time budget that is a test, "do it for me" at every stage, and the owner's listening gate after the first whole season (G5) before recruiting is built.
- R-4 Real data is messy at this scale: three kinds of school page, positions given only as families, numbers shared by two players, names in many scripts, a school without a roster page. Kept in hand by: the rule that a failed pull never replaces a good file; the settlements file; the made-up roster as the fallback for one team without stopping the game; an audit report with each pull.
- R-5 The rules keep changing. 2026 alone changed offensive pass interference, the challenges, targeting's carry-over and added the fair-catch kick; 2027 changes eligibility, the playoff and the calendar. Kept in hand by: the rules-year table (college-02 section 12) and the yearly upkeep session.
- R-6 Publicity rights of real players (CQ-1). Kept in hand by: the owner's decision before any roster is published, and the four safeguards.
- R-7 A source's terms. ESPN's and Sports-Reference's terms forbid building a dataset from them; CollegeFootballData forbids republishing its data as a dataset. Kept in hand by: decision CD-9 (the schools' own pages are the published source; other sources only check), the terms recorded with each source, and no raw pull ever committed.
- R-8 A push to the wrong repository. The copy's remote was the NFL game's. Kept in hand by: C0.1 as the first session, the remote renamed with pushing disabled, the NFL tags deleted in this copy, and every session's prompt naming the repository.
- R-9 Two games drift apart or break each other. Kept in hand by: CQ-72's default, separate per-user folders, a new installer ID, separate test environments and build folders (C0.2).
- R-10 Trade marks. School names are used plainly to say which team is which; no logos, marks, uniforms or mascot art exist in an audio game; the model game's product names are not used for this game's features; the README and About carry the notices. The agent is not a lawyer.
- R-11 Removing Classic loses the golden transcript that guarded the engine. Kept in hand by: a new college golden transcript recorded when CP3 ends (C3.9), and the draw-fingerprint method of the NFL game for changes that must not move a seeded game.

## 5. What this planning session did not do

- It changed no code and ran no test.
- It created no repository and pushed nothing.
- It read EA's pages, the rulebooks and the data sources through research helpers; the two rulebooks were read from the official PDFs, most other pages through a tool that summarizes. That is why CP1 exists: every fact is confirmed from the raw source before it is built.
- It did not read the NFL game's 15 decision files or its 5 Franchise design files in full; the code survey was by structure and search. The design sessions read what they need.

## 6. Added in the review of 2026-12-10

### 6.1 Answered

- CQ-70 Does any test or tool read the NFL state files from the root? ANSWERED 2026-12-10: no. A search of `game\` (every .py, .ps1, .iss, .toml, .cfg, .ini, .txt and .spec file) for NEXT_PROMPT, PROJECT_STATE, SESSION_LOG and PLAYTEST_LIST found one line, a comment in `tests\test_sz7_likely_key.py`; the README does not name them. They were moved to `nfl-baseline\` in the review session and the suites were run after it (the numbers are in PROJECT_STATE.md).

### 6.2 New questions, each with the session that answers it

- CQ-15 The wide side and the short side (CR-77): does the engine keep the ball's hash as state, so that plays and defenses can be set to the field or the boundary? C2.2, with CQ-12. Default: the hash is kept for kicks, tries and overtime only.
- CQ-16 The enforcement spot of a live-ball unsportsmanlike foul by the runner before the goal line (CR-75): rule 10-2 read in full. C1.1.
- CQ-28 Who may not play in the 2026 postseason (reclassifying schools, bans), how many wins over FCS teams count for a bowl, and a source for each stadium's roof, surface and altitude (DY-64, CF-110). C1.2.
- CQ-43 What data exists on college coaches' fourth-down, two-point and clock decisions, to calibrate the computer coach (college-05 section 10.1). C1.3b.
- CQ-57 How long a whole game takes to hear today, and the target for a game and for a season of a dynasty by ear (CF-93, CF-94). C0.3 measures, C2.4a sets the target.
- CQ-58 What the NFL base already has of: two players at one keyboard, computer against computer, a box score, a check for a new version. C0.3 records it, so later sessions know what is new and what is a change (CF-91, CF-92, CF-97, CF-112).
- CQ-63 Which sound cues are on by default, and whether the field-position cue is a word or a tone (CF-101). C2.6 designs both; the owner's ear decides at gate G4. Default until then: all cues off.
- CQ-74 A few tests (in `test_conformance_gaps.py`, `test_pag_games.py`, `test_prompt_texts.py`, `test_fr_todo.py` and through `tests\specfiles.py`) read files from the gitignored `work\` folder and skip when they are missing (`work\lift\`, `work\s81\`, `work\pause_table_s43.txt`, `work\make_help_texts_s74a.py`, `work\make_game_plan_sx8e.py`). The review session kept those files, so the suites run as before here; a fresh clone of the repository skips those tests. C0.3 decides: move the files into the repository as test data, or let the tests leave with the Classic mode in C3.1. Default: they leave with Classic, except the two generator scripts, which C0.3 moves into `game\tools\`.
- CQ-80 A braille display (CF-104): should the game's text also go to a braille display through the screen reader, for deaf-blind players? Status: owner-needed, optional, blocks nothing. Asked once at gate G3 with the first test build. Default: not built.

### 6.3 New risks

- R-12 The base moves under the plan. The plan was written against NFL Football 4 version 1.0.0; the copy is now 1.1.0 (52 commits later), and the NFL game still gets fixes from its testers. Kept in hand by: the update at the head of college-01; the remote `nfl-upstream`, which can be fetched (without tags) to carry a later fix over by hand (CQ-72); and the rule that a count in the plan is measured again before a session relies on it.
- R-13 A game too long to hear. A dynasty season is twelve games and a whole game by ear may take most of an hour. Kept in hand by: the measurement in C0.3 (CQ-57), playing only part of a game (CF-93), the said length of a game (CF-94), and a target that is a test.
- R-14 The plan grows. The review added 41 items. Kept in hand by: every added item has a verdict and one session; OPTIONAL and LATER items never delay a test build; C1.6 freezes what version 1.0 holds.
- R-15 Numbers that collide. The plan gave the college game decisions from D-300 because the NFL game stood at D-228; four weeks later the NFL game is at D-253 and at Q-104. Kept in hand by: decision CD-12 as amended on 2026-12-10 (college decisions from D-1000, college questions from Q-1000).
- R-16 (added 2026-12-11) Real recordings in a public repository. The owner's rule r15 takes liberty with sound; a rights holder's takedown notice could reach the whole repository. Kept in hand by: the limits and the ledger of college-09 section 0.1, a fast removal (its section 8), clean sources first (its section 2). Phase CPS's own questions SQ-1 to SQ-6 and risks R-S1 to R-S7 are in college-09 sections 11 and 12.
