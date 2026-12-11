# COLLEGE_REQUIREMENTS, part 1 of 5: how to read it, the owner's rules, the standing rules

Written 2026-12-11 in session C1.5 (phase CP1, the requirements), by Claude Code on Opus 5.5 at effort high. Four Tier 2 helpers (Sonnet 5.5) read the plan and the research and returned their lists; they wrote nothing in the repository. The lead checked a sample of every list against the files, judged every disagreement and wrote this file alone, from `work\c15\` (gitignored). Audited on 2026-12-11 in session C1.6 by a fresh reviewer (Opus 5.5, effort high, four Tier 2 helpers that only read): every item checked against the research, the owner's rules and the standing rules; the findings and how each was settled are in `spec\COLLEGE_REQUIREMENTS_AUDIT.md` (D-1056 to D-1060).

Status: Version 1, frozen 2026-12-11 in session C1.6 (D-1060). From now on an item changes only through a decision in `spec\DECISIONS` that names it, and its line here is changed in the same commit.

## 1. What this file is

- One list of what College Football must do, so that every later session builds against it and C8.1 proves it: every rule item (CR), feature item (CF) and Dynasty item (DY) of the plan, with its verdict, the research that settles it, the session that builds it and the test that will prove it; then every standing rule in its college form, the gaps, and the open questions.
- What it merges: the plan files `college-02` (rules), `college-03` (teams and data), `college-04` (features), `college-05` (plays), `college-06` (Dynasty) with their "C1.x:" notes; the research of phase CP1; the owner's rules r1 to r14 (`college.md`); the standing rules 0.10 to 0.44 (`AGENTS.part01.md` to `part03.md`).
- Which wins, highest first: the owner's own words (`college.md`, and his answers recorded in `spec\OPEN_QUESTIONS`); the rule files; this file once frozen; the research files of CP1, which win over the plan's summaries (D-1031 rules, D-1033 teams and season, D-1043 features, D-1045 plays, D-1051 radio); the plan files.
- The plan files stay the register of IDs. A new item gets its ID there first, with a "C1.5:" note (as C1.1 did for CR-78 to CR-111 and C1.3a for CF-115 to CF-119), then its line here. C1.5 added CF-120 to CF-125 to `college-04` section 13 and DY-68 to DY-72 to `college-06` section 15 (the gaps of part 5 section 10, D-1053); C1.6 added CR-112 to `college-02` section 15 (D-1056).
- `game\tests\test_c15_requirements.py` fails when an ID of `college-02`, `college-04` or `college-06` is missing here or is here twice, when an item has no verdict, no session or (for IN 1.0 and OPTIONAL) no test, when an IN 1.0 or OPTIONAL item has no design session, when a session name is not one of college-07's, when a standing rule or an open question is missing, when the counts of part 5 do not match the lines, or when the status line is not the frozen version's.

The parts:
- Part 1: this section, how an item reads, the test builds, the owner's rules, the standing rules.
- Part 2: the rules, CR-01 to CR-111.
- Part 3: the features, CF-01 to CF-63.
- Part 4: the features, CF-64 to CF-125.
- Part 5: the Dynasty, DY-01 to DY-72; the gaps; the open questions; the counts.

## 2. How an item reads

Each item is one line:

`- <ID> <what it is>. Verdict: <verdict> (<its limit or reason>). Plan: <the plan's word>. Research: <where it is settled> (<the research's word>). Design: <session>. Build: <sessions>. First heard: <test build>. Test: <what a test must show>. Note: <what else matters>.`

A field with nothing to say is left out (Plan, Design, Note).

The verdicts:
- IN 1.0: built and tested before version 1.0.0. An item the plan calls AUDIO FORM (a sound or a sentence in place of a picture) is IN 1.0. Words in brackets after it limit it (a level, a part of the item that is later).
- OPTIONAL: built in 1.0 as a choice that is off by default, which the owner's ear at a listening gate may keep or drop. It never delays a test build: when its session runs short, it moves to the next session of its area with a D entry.
- LATER: after 1.0, in the phase named (CP12, or the yearly upkeep), with the reason. The data and the program are made so that it can be added without rework (D-1003). A LATER item may be brought into 1.0 only by a D entry made in the session of its area.
- NOT BUILT: never built, with the reason (only a picture, paid content, play over the internet in 1.0, a person's rights).

The other fields:
- Research: the file and section that settle the item, with the research's own word (confirmed, corrected, widened, new). The short names: RULES is `spec\COLLEGE_RULES_RESEARCH`, TEAMS `spec\COLLEGE_TEAMS_RESEARCH`, SEASON `spec\COLLEGE_SEASON_RULES_RESEARCH`, SOURCES `spec\COLLEGE_DATA_SOURCES.md`, CFB27 `spec\CFB27_FEATURE_RESEARCH`, PLAYS `spec\COLLEGE_PLAYS_RESEARCH`, RADIO `spec\RADIO_COLLEGE_FOOTBALL_STYLE.md`; p is the part, s the section; "plan only" means no research file settles it yet and its design session does.
- Plan: the plan file's own verdict word (BUILD, AUDIO FORM, LATER, OPTIONAL, NOT BUILT), where it has one.
- Design and Build: the sessions, as `college-07` names them (C6.3 is split into C6.3a and C6.3b; CP12 is the phase after 1.0; "upkeep" is the yearly upkeep). The first build session makes the item; a later one adds a piece of it. A NOT BUILT item has "Build: none" and its design session, if any, confirms that it stays out.
- First heard: the first test build that carries the item, taken from its first build session: 0.1.0 after C4.6 (CP3, CP4), 0.2.0 after C6.4 (CP5, CP6), 0.3.0 after C7.4 (C7.1 to C7.3), 0.5.0 after C7.13 (C7.5 to C7.12), 1.0.0 after C11.1 (CP8 to CP11), "after 1.0" for CP12. "done" means a session of CP0 or CP1 already built it; "never" is for NOT BUILT.
- Test: what a test must show, in a sentence. C8.1 checks that every IN 1.0 and OPTIONAL item has a test that can fail (a reviewer reads the test's body, not its name), as the NFL game's conformance map did (fixesforgames A71).

## 3. The test builds

A test build carries every IN 1.0 item whose build session came before it, and is not held back for an OPTIONAL or LATER item (risk R-14). The four test builds are pre-releases on GitHub (rule 0.37, r11):
- 0.1.0 after C4.6: one game between any two real FBS or FCS teams under college rules (CP3 the rules, CP4 the teams, players and coaches). Gate G3, the owner's first listening.
- 0.2.0 after C6.4: college plays, the college radio crew, home field, weather and school sound slots, Play Now made whole. Gate G4: the OPTIONAL timed moments (CF-73, CF-116) and the sound cues (CF-101) are kept or dropped by ear.
- 0.3.0 after C7.4: one whole Dynasty season, the postseason and awards. Gate G5. From this build on, a saved dynasty opens in every later build (CF-114).
- 0.5.0 after C7.13: the whole Dynasty. Gate G6.
- 1.0.0 after C11.1, at the owner's word (gate G7).

## 4. The owner's objective and rules r1 to r14 (`college.md`), and where each is met

- Objective: a screenless audio game of college football for blind players, as close to EA Sports College Football 27 as an audio game can be, with no graphics, pictures, photos or video; all text goes to the voice the player chose; a blank window only holds the game, like the NFL game. Met by the inherited window, speech layer and menus (kept as built); every item below speaks its results; what is only a picture is NOT BUILT, and the help and README say so (CF-06, CF-07, CF-22, CF-79 and the like).
- r1 Phases, and sessions in each phase: `college-07` (CP0 to CP12, 66 sessions to 1.0); each item's Session field names one.
- r2 A model and an effort after each session and phase: every `NEXT_PROMPT.md` (rule 0.44) names the next session's model and effort with a reason; `college-07` holds the starting recommendation.
- r3 As many features of the model game as possible: the CF items of parts 3 and 4. Not built are only the paid and card-collecting parts (CF-06, CF-22, CF-65), what is only something to see (CF-07, CF-79) and a braille display unless the owner asks for it (CF-104, Q-1041), each with its reason (D-1009); play over the internet and the player career come after 1.0 (CF-03, CF-04, CF-64).
- r4 Dynasty mode: the DY items of part 5 and the Dynasty's CF items (CF-02, CF-09 to CF-63, CF-90, CF-114, CF-115), designed in C2.4a to C2.4e and C2.5, built in phase CP7.
- r5 College rules in place of NFL rules: the CR items of part 2, built in phase CP3. One rule set (D-1004): the Classic mode and the N. F. L. rules mode leave the player's path in C3.1 (CR-112).
- r6 College plays in place of NFL plays: CF-64 to CF-77 and CF-120 to CF-124, with `college-05` and the PLAYS research (D-1045); designed in C2.3, built in phase CP5.
- r7 U.S. college teams in place of NFL teams: the FBS and FCS schools (266) in 1.0 with real rosters; Division II, Division III, the NAIA and the junior colleges after 1.0 in CP12 (D-1003). The database, the saves and the menus are built for every level from C4.1, so the later levels are data (C2.1, C4.1, CF-01 picks a school by level).
- r8 A new collegeFootball repository: done in C0.1b (2026-12-10).
- r9 All source code, sounds and documentation in it: done in C0.1b and C0.3 (the soak scripts too, D-1026); kept by every commit. Never committed: `original\`, `work\`, `extracted\`, built files, tokens, anything private.
- r10 Every change pushed to GitHub: rule 0.35, every session (the push and the check of the remote tip).
- r11 Installers under the Releases section: the four test builds as pre-releases (C4.6, C6.4, C7.4, C7.13; rule 0.37) and 1.0.0 as a full release at the owner's word (C11.1).
- r12 The repository is public: done in C0.1b and checked there.
- r13 Research of college rules, teams, players, coaches and the rest, all of it built into the game: phase CP1 (done but for C1.5 and C1.6), then CP3, CP4, CP5 and CP7; the real players' names in the public repository wait for the owner's decision at gate G1 (Q-1000, before C4.2).
- r14 Written in Python: the program stays the NFL game's Python 3.14 code; no other language; sound math without numpy unless the owner chooses it (rule 0.11).

## 5. The standing rules 0.10 to 0.44 in their college form

Each line: the rule, its college form, where it is built, and what checks it. "Kept as built" means the NFL game's code already does it and the college sessions must not break it; the suite's existing tests keep checking it.

- 0.10 Clean uninstall and clean exit: kept as built, with the college installer's own AppId and per-user folder (D-1021). Built: C10.1 (first used at C4.6). Check: `verify_installer.py`, `exe_smoke.py`, `who_holds_folder.py` before every test build.
- 0.11 Sound math without numpy: kept; no numpy unless the owner chooses it. Check: the suite runs with numpy blocked (C8.3, C9.1).
- 0.12 Customizable commentary: the college crew's pools are customizable like every pool (permanent IDs, the player's own text and sounds, off, healing). Built: C6.1. Check: the customization tests over every new pool.
- 0.13 The NFL extras belong to nfl4 only: does not stop this game (rule 0.43 (2)). The seven extras take college forms here: the timeouts and the clock (CR-11 to CR-23, CR-74), replay and the coach's challenge (CR-66 to CR-69), the quarterback's runs (kept), the onside kick (CR kicking items, C3.5), the playbooks as college styles (CF-66), the Franchise as the Dynasty (`college-06`), penalties with accept or decline from the college foul table (C3.6).
- 0.14 Numbered sound families and commercials: kept as built; the school sound slots (CF-80) and any new family follow the same naming; commercials only at the game's breaks, off by default. Built: C6.2. Check: the families' tests with an added numbered file.
- 0.15 The detailed debug log: kept; every new feature writes its line (the rules' decisions, the roster script's report, the Dynasty's stages, recruiting actions, the data updates). Built: in each item's session (college-07, "What every session does", item 4). Check: each session's tests read the log line.
- 0.16 and 0.5.1 The welcome and the window title: "Welcome to Josh Kennedy's college football, loosely inspired by Jim Kitchen's original games." and "College Football by Josh Kennedy, inspired by Jim Kitchen". Done in C0.2 (D-1021). Check: the start-up tests pin both.
- 0.17 Key help: every added key is in the special-keys list (F5) and the added functions (F9); F1 says where the help is. Built: in the session that adds the key (C3.8, C5.2, C6.3a, C6.3b, C7.11). Check: the key-list tests.
- 0.18 The game's author: "Thank you for playing college football by Josh Kennedy, inspired by Jim Kitchen." Done in C0.2. Check: the text scan that fails on the original author named as maker.
- 0.19 Real names, no typing: the real head coaches and coordinators (C4.4) and the real players at their real positions (C4.2, C4.3; their publication waits for gate G1, Q-1000); high school prospects always made up (D-1006); no name is ever typed (team choice by level, conference and school with letters, CF-01; creating a school never needs typing either: the game offers a name the player may keep, CF-78). Check: the roster test that compares every team with its file; no prompt requires typing.
- 0.20 Every real play and every play of the leading commercial game: college plays and the model game's playbook concepts (CF-66, CF-67, CF-120 to CF-124, the PLAYS research); the concepts with no allowed source stay out until one is found (Q-1044), and before 1.0 (C8.1) each of them is built, merged into a named concept, or recorded in a D entry as no distinct real play with its reason, so that no real play is missing at 1.0 (D-1059). Designed: C2.3. Built: C5.1, C5.3. Check: the catalog test lists every concept of the research's distinct list as built, merged or out with a reason.
- 0.21 No loop outlasts its event: kept; every new bed (the crowd that follows the game, weather, the school slots) has its end event and its safety stop. Built: C6.2. Check: the start-up path tests (Play Now, a single season, a dynasty) with no loop at the first prompt.
- 0.22 and 0.42 The T key: T calls a timeout at once while a game is played; college grants a timeout only while the ball is dead (CR-74), so a T pressed during a live play is kept and granted when the play ends, with no second run off. Whether a kept T is charged when the play itself stopped the clock is decided for this game by D-1054 (charged, as in the NFL game, until C3.2 or testers say otherwise). Built: C3.2. Check: the tests of 0.42 (6) in every quarter and every overtime period.
- 0.23 The start-up choice of saves: kept; it names the Dynasty's slots, the single season and Play Now's saved game, each in one sentence. Built: C7.1 (CF-114 for saves across builds). Check: the start-up choice tests with each kind saved.
- 0.24 Every key in three places (the spoken list, the help, the README's Keys section) from one master list (`game\src\cfb\game\key_list.py`). Built: in each session that adds a key; the README's section in C11.1. Check: `make_docs.py` and the key-list tests.
- 0.25 A plain description of every play: every new college play, front, call and option has one or two sentences of at most 35 words, with the glossary (CF-124). Built: C5.6. Check: the description tests (one for every choice, the length, the glossary words).
- 0.26 No sentence about a missing menu program: kept as built. Check: the existing exit tests.
- 0.27, 0.33 and 0.36 The radio crew: a college crew with new made-up names (Q-1034), and a second crew after it (CF-84, C6.1), modelled on the college style guide (done in C1.4, D-1051), neutral by default (D-1052), ten wordings or more for every kind of play result including the college kinds (the option pitch, targeting, an overtime try, the overtime two-point play), the colour analyst after the plays, the excited voice kept. Designed: C2.6. Built: C6.1. Check: the pool-size and no-repeat tests, the excited-voice draw test.
- 0.28 The four rules from a player's e-mail: kept; the big new menus (pre-snap and tempo, the Dynasty's) say once which keys open the rest and hold a "More" item with everything (CF-102); no sentence twice in a row in a whole seeded college game; a word that promises (favoured, recommended) is backed by the game's own numbers (CF-100, fixesforgames A93). Check: the repeat test on seeded college games (C3.9, C8.1).
- 0.29 and 0.39 The changelog: every change a player can notice gets its item with "How to test" in the same commit, under "Unreleased" until C4.6 names 0.1.0; the release notes carry the version's whole section. Check: `release_notes.py --check` and `test_changelog.py`.
- 0.30 Real depth charts and playing time: the college positions, the school's own depth chart or the staff model where none is published (Q-1013), starters chosen by the player from the current roster at every position, players for the key downs. Built: C4.3 (CF-46, CF-119). Check: the depth-chart tests on real teams.
- 0.31 No start-up music or celebration sounds unless added: kept; the school's fight song and band are slots that play only the player's or the developer's files (CF-80, CF-86, Q-1035). Check: the slot tests (silent when empty, the draws unchanged).
- 0.32 Real rosters researched in full: phase CP4 is this game's phase PR. The schools' own pages are the source (D-1041), the roster script `game\tools\update_rosters.py` (C4.2), the update in the game on request (C4.5, CF-113), older saves mended (CF-114). The second reliable source: CollegeFootballData with the owner's own key when he gives one (Q-1043); until then each school's own second publication of its roster (its game notes or media guide roster, or its depth chart release) where it has one, and a person's check of a sample of every conference on a page the scripts may not read, cited with the address; the script's report names every team with no second source (D-1058). Check: the test that compares every team with the file; the script's report.
- 0.34 Free agents, practice squad, depth order: college has no free agents and no practice squad. Their college forms are the transfer portal (DY-15, section 6 of `college-06`) and the scout team and the redshirt (DY-14, DY-02 for the men who keep the old clock, D-1034); the depth order moved man by man is kept as built (CF-46). Built: C7.5, C7.8. Check: the portal and depth-order tests.
- 0.35 Every commit pushed: to `origin` (joshknnd1982/collegeFootball) only, never `nfl-upstream`; the remote tip checked each time.
- 0.37 Test installers as pre-releases: at C4.6, C6.4, C7.4 and C7.13, after every scripted check.
- 0.38 Stand-in keys: kept as built; no new key takes the brackets, the semicolon or the apostrophe. Check: the key-list test.
- 0.40 Injured reserve, every position on its own, returners, one whistle: injured reserve's college form is "out for the season", with the medical hardship year only for the men who keep the old clock (DY-09, D-1034); the real college positions one by one in every menu (C2.5, C4.3); returners like every man; one whistle (kept as built). Check: the injury and menu tests.
- 0.41 Questions on GitHub: a question a player or tester can answer goes to the repository's issues in the session that finds it, with the label `question`, whether or not the game has testers yet; C1.6 asked Q-1045 and Q-1046 in issue 1 (https://github.com/joshknnd1982/collegeFootball/issues/1, D-1057). Every session reads the issues first. Check: the end-of-session sweep.
- 0.43 This game is made from nfl4 at the owner's word and stays apart from it (its own package, folder, installer ID, environments, decision and question numbers). Check: `git remote -v` at every session's start.
- 0.44 `NEXT_PROMPT.md` rewritten whole after every completed prompt, session and phase. Check: read back before the last message.
- Section 10 (sounds and licence): Jim Kitchen's sounds ship with the truthful note; the game's code is MIT; the README and About carry the trade-mark notice for EA Sports, the NCAA, the conferences and the schools (`college-04`, "How to read this file"). Built: C11.1. Check: `test_p11_readme.py`.
