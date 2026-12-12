# college-07: the phases and their sessions, each with a model and an effort (rules r1, r2)

Written 2026-11-13 in the planning session. This is the order of the work. Each session's own Next Session block (AGENTS.part02.md 3.3) confirms or changes the next session's model and effort from what the session learned; this file is the starting recommendation.

## 0. How to read and use this file

- Phases are CP0 to CP12 ("C" for college, so they are never mixed up with the playbook's P0 to P17). Sessions are C<phase>.<number>.
- One session at a time, one writer in the folder. A session that turns out too big is split and says so; two small ones may be merged and say so (AGENTS.part02.md section 3).
- Models are named by tier (AGENTS.part02.md 3.4). Claude Code today: Tier 1 Haiku 5.5, Tier 2 Sonnet 5.5, Tier 3 Opus 5.5, Tier 4 Fable 5.2. Codex: its section of `C:\Users\joshk\OneDrive\dev\games\tools\MODEL_GUIDE.md`. Efforts: low, medium, high, then the levels above high for the hardest steps only.
- The rule of thumb behind every choice below (from the project's own observed results in MODEL_GUIDE.md): Tier 2 finishes routine building to a written design, data scripts, tests, texts, builds and tagged web research; Tier 3 is for designs, rules with many interlocking cases, changes that reach across the whole program, calibrations and fresh reviews. Tier 4 is not planned for any session: move up to it only when a Tier 3 session fails the same check twice (3.4.3).
- A "fresh review" is a subagent or a new session that did not write the work, told to run its own probes, mutations or simulations. The NFL game's records show these find the real faults; they are part of the session, not an extra.
- "Research helpers" are subagents on Tier 2 with a precise brief and one topic each; the lead merges and judges.

### What every session does, without being told again

1. Starts only when `git status` is clean and no other session writes in the folder; reads `NEXT_PROMPT.md` (it was `NEXT_PROMPT.txt` until C0.2), then `PROJECT_STATE.md`, then the college files and spec files its line below names.
2. Uses the automation order of rule 0.8; asks the owner only what nobody else can answer, one question at a time, the recommended answer first.
3. Tags every researched fact SRC-OFFICIAL, SRC-SECONDARY or UNVERIFIED with its address and date (rule 0.3, r13).
4. Gives every change its test, its debug log line (0.15), its keys in the master key list (0.24), its descriptions (0.25), and a CHANGELOG.md item with "How to test" when a player can notice it (0.29, 0.39).
5. Runs the tests in 64-bit and 32-bit before it says anything works, and says what was and was not run.
6. Commits after each working step and pushes every commit to `https://github.com/joshknnd1982/collegeFootball` (r10, rule 0.35). Never to the NFL game's repository.
7. Adds its lessons to the master `fixesforgames` in `C:\Users\joshk\OneDrive\dev` and runs `games\tools\sync_playbooks.py` (0.9).
8. Sweeps every open question (3.2.1).
9. Ends with `PROJECT_STATE.md`, `SESSION_LOG.md` (model, effort, result) and a whole new `NEXT_PROMPT.md` that names the next session, its model and its effort with one sentence of reason each (r2); the file is also rewritten whole after every completed prompt within a session (rule 0.44, D-1020).

### Owner gates

The owner is needed only at these points; everything else runs without him.

- G1, before C4.2: the one decision about real player names (college-03 section 5).
- G2, optional, in C1.2: a free API key for CollegeFootballData (a sign-up only he can do).
- G3 to G6: listening to the test builds after C4.6, C6.4, C7.4 and C7.13 (the PLAYTEST_LIST says what to listen for).
- G7: the word "release 1.0.0" (C11.1).
- GS1 (added 2026-12-11, recommended, may be folded into G4): after CS.4, the owner hears the real crowd, band and field sounds by number and keeps or rejects each (college-09 section 7). Optional owner steps of phase CPS: a free Freesound account, the testers' call for recordings, letters to band offices (college-09 section 11).

## CP0 Set-up: the folder, the repository, the name

- C0.1 The game folder and the public repository (r8, r9, r10, r12).
  Does: checks the copy is clean; moves everything inside `collegefootball\nfl4\` up one level so that `C:\Users\joshk\OneDrive\dev\games\collegefootball` is the game folder and the Git root (the two `work\` folders are merged; `clone\`, `32\`, `64\` are deleted; the tests' `__pycache__` folders are deleted after the move); renames the remote `origin` to `nfl-upstream` and disables pushing to it; deletes the NFL version tags in this copy so they can never be pushed; creates the PUBLIC repository `joshknnd1982/collegeFootball` with `gh repo create` and adds it as `origin`; moves the NFL game's state files (NEXT_PROMPT.txt, PROJECT_STATE parts, SESSION_LOG parts, PLAYTEST_LIST parts) into `nfl-baseline\` after a search shows no test or tool reads them from the root; starts a new README (what the game is, "in development", the attribution, the trademark and names notices, the truthful sounds note), a new CHANGELOG.md with "Unreleased" and a new PLAYTEST_LIST.md, and continues the PROJECT_STATE.md and SESSION_LOG.md the planning session started; checks the .gitignore and that nothing private is tracked; commits the college plan files; pushes; checks the repository is public and the remote tip equals the local commit; makes `games\tools\sync_playbooks.py` reach this folder (today it only walks `games\kitchensinc`); adds one line to MODEL_GUIDE.md's observed results (Tier 4 is Fable 5.2 now); adds the short rule of decision CD-16 to the master rule files in `C:\Users\joshk\OneDrive\dev` (a new `AGENTS.part03.md`, named in `AGENTS.md` and `CLAUDE.md` and carried by the sync script), so rule 0.13 never stops a college session; copies the decisions CD-1 to CD-17 and the open questions of college-08 into the game's spec files.
  Done when: `git remote -v` shows collegeFootball as origin and nfl-upstream with no push address; the repository page answers as public; the suites still pass from the new place.
  Model: Tier 2, effort high. The steps are mechanical, but one of them is public (the repository the owner's rules order) and two touch files every game shares (the master rule files and the sync script), so a slip costs more than usual.
  STATUS 2026-12-10: the local half is DONE by the review session (facts in college-01 section 0). Done: the copy checked clean; everything moved up, `nfl4\` emptied (an empty shell `nfl4\game`, held by a running program, is left for C0.1b to delete), the two `work\` folders merged; `clone\`, `32\`, `64\`, `.claude\` and the cache folders deleted; the remote renamed `nfl-upstream`, pushing disabled, tags not fetched, the 34 NFL tags deleted in this copy; the NFL state files moved to `nfl-baseline\` with a README; the .gitignore checked; the plan files committed locally; both suites run from the new place (64-bit and 32-bit: 7,205 passed, 11 skipped). Beyond the entry above, the built NFL installers and most of `work\` went to the Recycle Bin.
  LEFT, as session C0.1b (the next session): create the PUBLIC repository `joshknnd1982/collegeFootball`, add it as `origin`, push, check it; the new README, CHANGELOG.md and PLAYTEST_LIST.md, in the SAME commit as the tests that pin today's README and CHANGELOG (`game\tests\test_p11_readme.py`, `test_changelog.py` and the release-notes checks), so the suite never goes red; teach `games\tools\sync_playbooks.py` this folder; the line in MODEL_GUIDE.md; the rule of decision CD-16 in the master rule files, as the next free number (0.43 today, in the `AGENTS.part03.md` that now exists); the session's lessons into the master `fixesforgames`; copy the decisions CD-1 to CD-17 into the spec's DECISIONS from D-1000 and the open CQ items into OPEN_QUESTIONS from Q-1000 (CD-12). The public step needs the owner's word once ("create the repository"); the rest needs nobody.
  STATUS 2026-12-10, C0.1b DONE: the repository `joshknnd1982/collegeFootball` created public, `origin`, pushed and checked; the new README, CHANGELOG.md (Unreleased; the NFL changelog moved to `nfl-baseline\`) and PLAYTEST_LIST.md with their tests (both suites 7,207 passed, 11 skipped: the 7,205 plus two new tests); `sync_playbooks.py` reaches this folder (`DIRECT_GAMES`) and has `--skip nfl4`; rule 0.43 in `AGENTS.part03.md` and a line in `AGENTS.md`; the MODEL_GUIDE line; lessons B-T162 to B-T169; CD-1 to CD-17 as D-1000 to D-1016 (with D-1017 to D-1019 of C0.1b) and the 42 CQ items as Q-1000 to Q-1041. Left: the empty shell `nfl4\game`, still held by an unknown program (B-T165).
- C0.2 The game's own name.
  Does: by script, renames the import package `nfl4` to `cfb` (about 360 references), the program to "College Football", the exe and installer names, a NEW installer AppId GUID, the per-user folder to `%APPDATA%\Kitchensinc Revival\College Football`, the build folders and the two test environments (`cfb-64`, `cfb-32`), the window title "College Football by Josh Kennedy, inspired by Jim Kitchen", the welcome "Welcome to Josh Kennedy's college football, loosely inspired by Jim Kitchen's original games.", the exit sentence, the log file names, the save markers; sets the version to 0.1.0; fixes the tests that pin those words; carries the NFL file's "How to run things" paragraph into PROJECT_STATE.md with the new names.
  Done when: both suites pass; the built game starts, says the new welcome and writes only to its own folder (exe_smoke); the installed NFL Football 4 and its saves are untouched (a check of its folder's dates).
  Model: Tier 2, effort high. Wide but mechanical; the tests catch slips.
  STATUS 2026-12-10, C0.2 DONE: the program is College Football 0.1.0, package `cfb`, with its own exe, installer AppId, per-user folder, build folders and environments (D-1021); both suites pass (64-bit 7,207 passed, 11 skipped; 32-bit the same but for one timing test that passed alone); both bits built, `exe_smoke.py` all PASS with the new welcome, only the new folder written; the real NFL Football 4 folder unchanged by the session. Also: the owner's rule 0.44 (`NEXT_PROMPT.md`), the test guard of D-1025, the "How to run things" section at the top of `PROJECT_STATE.md`. Not run: an installer (C4.6).
- C0.3 The baseline, measured.
  Does: records the suites' counts and times; copies the soak, calibration and fingerprint scripts the college game will need from `work\` into a tracked `game\tools\soaks\` with a README (r9: they were never in a repository); writes the script that lists every NFL-specific place into `spec\COLLEGE_NFL_INVENTORY.tsv` (file, line, kind: word, number, rule, data) and a test that will later fail on any NFL word left in a spoken text (switched on per area as each area is converted); measures what one simulated game, one saved league and one week cost in time today, as the baseline for C2.5.
  Model: Tier 2, effort medium.

## CP1 Research (r13): rules, teams, players, coaches, features, plays, broadcast

Each session writes its own spec file, in parts under 55 KB, every fact tagged. Pages are saved raw into `work\` and read as text there, never trusted from a tool's summary (the NFL game's lesson B-P171).

- C1.1 The rulebook. Reads the 2026 NCAA book as text, whole, and the 2026 rule changes; confirms or corrects every CR item of college-02; builds `spec\college_fouls.tsv` (every foul with yards, spot, down effect, automatic first down, ejection); settles the INFERRED items, the NFL-side unknowns and whether the NAIA and the junior colleges use the book. Writes `spec\COLLEGE_RULES_RESEARCH.md`.
  Model: Tier 3, effort high, with Tier 2 research helpers by rule number (rules 1 to 3, 4 to 6, 7 to 8, 9 to 10, 12). A wrong rule here flows into every rules session.
  STATUS 2026-12-10, C1.1 DONE (Opus 5.5, effort high, five Tier 2 helpers): `spec\COLLEGE_RULES_RESEARCH.part01.md` to `part08.md` (the book read whole; part 1 is the summary), every CR item judged (42 confirmed, 33 confirmed with details, CR-17 corrected, CR-77 a design item; two sentences found wrong, CR-41 and CR-59, corrected in college-02), new items CR-78 to CR-111 (college-02 section 14), `spec\college_fouls.tsv` (134 fouls, checked against Appendix G), Q-1003, Q-1004, Q-1007 and Q-1009 answered, CR-07 settled by the NCAA's release of 2025, the book's silences given defaults (D-1032, Q-1042). Not done: the CCCAA's rules (UNVERIFIED, C12.4). No program code changed.
- C1.2 Teams and the season's rules. Confirms college-03 from the sources themselves: the team list of every level by the NCAA Directory and the NAIA's and junior colleges' own pages; conferences, divisions, title-game rules and tie-breakers from each conference's page; stadiums; the terms of every data source; the roster limit, eligibility, redshirt, medical hardship, portal, signing, bowl and playoff rules from official pages; bowls and tie-ins, rivalries and trophies, awards. Asks the owner once for a CollegeFootballData key (G2, optional). Writes `spec\COLLEGE_TEAMS_RESEARCH.md`, `COLLEGE_DATA_SOURCES.md`, `COLLEGE_SEASON_RULES_RESEARCH.md`.
  Model: Tier 2, effort high, with Tier 2 helpers by topic.
  STATUS 2026-12-10, C1.2 DONE (Opus 5.5, effort high, eight Tier 2 helpers): `spec\COLLEGE_TEAMS_RESEARCH.part01.md` and `part02.md`, `spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md` and `part02.md`, `spec\COLLEGE_DATA_SOURCES.md`, and the tables `spec\college_venues_2026.tsv`, `college_rivalries_2026.tsv`, `college_bowls_2026.tsv`; every FBS and FCS conference confirmed on its own page, the NAIA (96), NJCAA (59) and California (65) lists read on their own sites, the 2026 title games and tie-breakers, the Division I players' rules of 2026-27 (age-based eligibility, the January window, 105 with no aid limit), bowl eligibility, the playoffs of every level, the bowls' plain names, the sources' terms (NCAA pages, ESPN and Ourlads read by no script); decisions D-1033 to D-1041; Q-1010, Q-1011, Q-1014, Q-1015, Q-1018 and Q-1030 answered; college-00, 02, 03 and 06 corrected with "C1.2:" notes. Not done: the SEC's and six FCS leagues' written tie-breakers, the NCAA's APR database, the California associations' rules, the terms of the NCAA Directory and PrestoSports (403). Q-1001 asked once; the owner: skip for now (C1.3b asks again only if no other free play-by-play source exists). No program code changed.
- C1.3a The model game's features. Reads EA's own pages for College Football 27 in full and settles the unconfirmed list of college-04 section 9. Writes `spec\CFB27_FEATURE_RESEARCH.md`: every feature as a concept with its verdict.
  Model: Tier 2, effort high.
  STATUS 2026-12-11, C1.3a DONE (Opus 5.5, effort high, no helpers): `spec\CFB27_FEATURE_RESEARCH.part01.md` and `part02.md`: 17 EA pages read in full by a person in the browser (the College Football 27 deep dives, FAQ, launch, accessibility page, team ratings and stadium list, the four title updates of July to October 2026, EA's recruiting help, the two College Football 26 deep dives) and one fan guide; no copy of any EA page kept, because EA's robots file reserves its rights against scraping and text and data mining (D-1042); college-04 section 9 answered (Q-1019); a verdict for every CF item (no verdict moved; CF-34 and CF-42 corrected; many widened), new items CF-115 to CF-119 (D-1043); when a commitment is final (D-1044); Q-1025 partly answered; the sweep fixed six questions C1.2 had answered but left marked open. Not done: the secondary pages of college-04 section 10 other than the recruiting guide were not read again (their claims stay UNVERIFIED where no EA page confirms them). No program code changed.
- C1.3b College plays. The research of college-05 sections 3 to 6: every family with its real variants, the model game's playbook families as concepts, what public play-by-play data exists for calibration and its terms. Writes `spec\COLLEGE_PLAYS_RESEARCH.md`.
  Model: Tier 3, effort high, with Tier 2 helpers (option football, spread and passing systems, defenses, special teams and tricks). The judgment of which concepts are distinct needs the stronger lead.
  STATUS 2026-12-11, C1.3b DONE (Opus 5.5, effort high, four Tier 2 helpers): `spec\COLLEGE_PLAYS_RESEARCH.part01.md` to `part03.md`. It covers the option, run-pass options, tempo, the passing systems, defense, special teams and tricks, each checked in the 2026 books; the model game's eleven offensive styles and its defensive families as concepts; and which concepts are distinct (32 NEW, 39 VARIANT, 14 merges and splits, 5 never built). Q-1020: free play-by-play copies carry their sources' bars, so the clean route is the owner's own CollegeFootballData key, asked again as Q-1043. Q-1023: the published FBS fourth-down and two-point rates, and no open data on clock decisions. Decisions D-1045 to D-1050. 160 copies from sites whose terms bar copying were deleted, and the fetch tool now needs a terms verdict per host. College-05 and CF-67 got "C1.3b:" notes. Not done: national averages (every site that has them bars scripts; C5.4 with a key, or a person's reading); kicking numbers by distance; the UNVERIFIED concepts of Q-1044 (C2.3).
- C1.4 The radio study (rule 0.33). Finds whole college football radio broadcasts (the Internet Archive first), transcribes them with Whisper in its own environment, studies pace and recurring moves (rivalry talk, the band, the student section, poll talk, scores from other games), writes `spec\RADIO_COLLEGE_FOOTBALL_STYLE.md` from the shared template, then removes Whisper, the audio and the helper scripts from the PC. The audio and transcripts stay in gitignored `work\radio\`.
  Model: Tier 2, effort medium (the NFL study is the worked model).
  STATUS 2026-12-11, C1.4 DONE (Opus 5.5, no helpers): `spec\RADIO_COLLEGE_FOOTBALL_STYLE.md` and its test `game\tests\test_c14_college_radio_guide.py`. Five whole broadcasts from the Internet Archive (a school network of 2010, an HBCU network of 2005, classic calls of 1974 and 1946, a Division III station of 2019; none with a license label; no named rivalry game and no big-network call after 2015 there), transcribed with faster-whisper on the GPU and counted with the NFL guide's two calls by one script. The college pace and sentence band match the NFL calls; the college moves and their rates are in the guide. Whisper, the audio, the models and the study scripts were deleted afterwards; the transcripts and the counts stay in the gitignored `work\radio`. Decisions D-1051 and D-1052; Q-1033 answered; Q-1045 new (the crew's kind, for C2.6).
- C1.5 The requirements. Merges college-02 to college-06, the four research files and the standing rules 0.10 to 0.40 into `spec\COLLEGE_REQUIREMENTS.md`: every CR, CF and DY item with its verdict, what is in 1.0, what is later, what is not built and why. Lists the gaps and the open questions.
  Model: Tier 3, effort high.
  STATUS 2026-12-11, C1.5 DONE (Opus 5.5, effort high, four Tier 2 helpers that only read): `spec\COLLEGE_REQUIREMENTS.part01.md` to `part05.md` (DRAFT for C1.6): every CR, CF and DY item with its verdict (IN 1.0, OPTIONAL, LATER, NOT BUILT), the research that settles it, its design and build sessions, the test build that first carries it and the test that will prove it; the owner's rules r1 to r14 and the standing rules 0.10 to 0.44 in their college form; the gaps; the questions Q-1000 to Q-1046; the counts. The plan's requirements with no ID became CF-120 to CF-125 (college-04 section 13) and DY-68 to DY-72 (college-06 section 15). Decisions D-1053 to D-1055; Q-1046 new. `game\tests\test_c15_requirements.py` checks the count. No program code changed.
- C1.6 The audit and the freeze. A fresh reviewer (another session or a subagent that did not write C1.5) checks the requirements against the research and the owner's rules r1 to r14 and the standing rules; the findings are settled; the file is frozen with a version. Later changes go into DECISIONS.
  STATUS 2026-12-11, C1.6 DONE (Opus 5.5, effort high, four Tier 2 helpers that only read): the audit `spec\COLLEGE_REQUIREMENTS_AUDIT.md`, 77 findings, every one settled (37 items given a design session, tests that would have pinned a wrong rule corrected against the research, CF-84 brought into 1.0, the gap CR-112 added); the requirements frozen as version 1 and the test requiring it (D-1060); Q-1045 and Q-1046 asked on GitHub, issue 1 (D-1057); decisions D-1056 to D-1060. Phase CP1 is done; next C2.1.
  Model: Tier 3, effort high, the reviewer fresh.

## CP2 Design

- C2.1 Architecture. How a program built for 32 fixed teams and two rule sets becomes one for hundreds of schools and college rules: the team database and IDs; where every 32, 8 and 4 is read from data; removing the Classic switch and the NFL mode from the player's path (which modules, which tests, in what order, with the suite green at each step); the module names; the text table; the save markers; the rules-year table; the college golden transcript that pins a whole seeded college game once CP3 ends. Writes `spec\COLLEGE_ARCHITECTURE.md` and the build order.
  Model: Tier 3, effort high.
  STATUS 2026-12-11, C2.1 DONE (Opus 5.5, effort high, four helpers and a fresh reviewer that only read): `spec\COLLEGE_ARCHITECTURE.md` (the facts of the code, the module names, school IDs and the league data, the fence of the 32-team season and the NFL Franchise until C7.1, the seven-step order of C3.1 for CR-112, the rules-year table, the save markers, the computer's side, the pinned draws, the text table, the build order of CP3 and CP4); the reviewer's 14 findings settled; decisions D-1061 to D-1071; CF-92 not one seam and built with DY-55 in C7.11 (D-1069); requirement lines changed by D entry: CR-01, CR-112, CF-01, CF-91, CF-92, CF-96; Q-1047 and Q-1048 asked on GitHub, issue 2. Next C2.2.
- C2.2 Rules design. The `CollegeRules` class on the hooks, the hooks to add, the overtime flow, the clock, the kicking game, the foul table's enforcement, targeting with review, ejection and suspension, replay, the hash-mark decision (CR-47), which rules the lower levels play without. Writes `spec\COLLEGE_RULES_DESIGN.md`.
  Model: Tier 3, effort high.
- C2.5 Data model and speed (before the Dynasty design, which leans on it). The files of college-03 section 8; the game's own player IDs; the college position list; ratings made from public facts only; the staff model that orders a depth chart; loading by team; the split save; the fast simulation of other games and its budget, measured on the owner's PC. Writes `spec\COLLEGE_DATA_DESIGN.md`.
  Model: Tier 3, effort high.
- C2.3 Plays design (college-05 section 9): the catalog's additions, the option and run-pass-option models, tempo, the pre-snap menus and their keys, the playbook styles, scheme fit, the calibration plan, the optional timed moments. Writes `spec\COLLEGE_PLAYS_DESIGN.md`.
  Model: Tier 3, effort high.
- C2.4a to C2.4e The Dynasty design, five sessions (college-06 section 13): the frame; recruiting; the players through the years; the portal, money, director, coach and carousel; standings, polls, selection, bowls, playoff, awards and history. Each ends with a fresh reviewer who writes his own many-season simulation of the rules. Writes `spec\COLLEGE_DYNASTY_DESIGN.md` in parts.
  Model: Tier 3, effort high, for each author and each reviewer. Raise the effort one level for C2.4b or C2.4e if the first simulation fails its proof twice.
- C2.6 Broadcast and sound design: the college radio crew (new made-up names, checked by a web search against real people), the formats and pools, the weekly show, the school sound slots (CF-80), the home-field crowd model (CF-61), weather beds, the referee's college words, the volume groups. Writes `spec\COLLEGE_BROADCAST_DESIGN.md`.
  Model: Tier 2, effort high.

CP3 needs only C2.1 and C2.2, so the rules build may start while the later design sessions are still to come. The Dynasty build (CP7) needs C2.4a to C2.4e and C2.5.

## CP3 The college rules (r5)

Each session builds the named CR items of college-02 with tests made of hand-derived draws, keeps the suite green, and updates the conformance table (CR ID to test).

- C3.1 The switch. Adds `CollegeRules` (first as a copy of the NFL answers) and `rules_college.py`; makes it the only rule set a player can choose; removes the Classic switch, its menu, its golden transcript and its own tests in the order C2.1 set; the engine and its hooks stay (CR-112, added in C1.6).
  Model: Tier 3, effort high. It reaches across the program.
- C3.2 The clock: CR-11 to CR-23. Then a 10,000-game measurement of plays a game against the college target.
  Model: Tier 3, effort high (the NFL clock session needed the strong tier and a fresh review found a major fault).
- C3.3 Overtime: CR-01 to CR-10, and the end of ties everywhere a result is read (standings, records, saves, the crew's words).
  Model: Tier 3, effort high.
- C3.4 Catches, the runner down, fumbles, scoring and the try: CR-24 to CR-35.
  Model: Tier 2, effort high.
- C3.5 The kicking game: CR-36 to CR-48. The NFL's 2026 kickoff is removed; the college kickoff, the fair catch for the 25, the onside kick, the punt rules, the missed field goal spot, the fair-catch kick, the hash marks as C2.2 decided.
  Model: Tier 3, effort high.
- C3.6 Penalties: CR-49 to CR-55 and CR-58 to CR-65, with `fouls_college.py` generated from `spec\college_fouls.tsv` and accept or decline for each.
  Model: Tier 3, effort high (the NFL penalties session: many interlocking cases).
- C3.7 Targeting, ejections and suspensions, replay and challenges: CR-56, CR-57, CR-64, CR-66 to CR-69.
  Model: Tier 3, effort high.
- C3.8 The words: the help (F5, F6, F7), the rules guide, the referee's announcements, the key list, CR-70 to CR-72; the "no NFL word" test is switched on for the rules' texts.
  Model: Tier 2, effort medium.
- C3.9 The rules audit. Fresh reviewers, one per rule area, each with the rulebook's text and the code, as the NFL game's 2026 audit did; every finding checked in the book, fixed and tested; a 10,000-game measurement; the college golden transcript recorded.
  Model: Tier 3, effort high for the lead and the reviewers.

## CP4 Teams, players, coaches (r7, r13)

- C4.1 The league as data. Builds C2.1's and C2.5's team database: `update_teams.py` from the NCAA Directory; the FBS and FCS teams with conferences, cities, stadiums; the team choice menu (level, conference, school, letters to jump); every place that held 32, 8 or 4 reads the data; made-up rosters at real positions so the game plays before real rosters arrive.
  Model: Tier 3, effort high. Structural.
- G1 here: the owner's decision on real player names.
- C4.2 The roster script. `game\tools\update_rosters.py` for college: the readers for the three kinds of school page, robots.txt and pauses, the game's own player IDs, the settlements and removals files, the comparison with the second source, the report of every change, never a good file replaced by a failed pull; the full pull of the FBS; a hand check of a sample in the browser.
  Model: Tier 3, effort high (the NFL roster session was this tier and found that page summaries miss starters).
- C4.3 The roster in the game. The college positions, 105 men, class years and redshirt flags, a file a team loaded when needed, the depth chart from the school or from the staff model, ratings from public facts, respellings for the voices, the roster and depth chart menus, the test that compares every team with its file.
  Model: Tier 3, effort high.
- C4.4 Coaches and the FCS. Head coaches and coordinators from the schools' staff pages; each team's offensive and defensive style; the FCS pull; the audit report in the spec.
  Model: Tier 2, effort high.
- C4.5 The season's data. The 2026 schedule, stadiums and home-field values, rivalries and trophies, bowls, awards as data files; the game's "get the latest rosters, teams and schedule" from the collegeFootball repository on the player's request.
  Model: Tier 2, effort medium.
- C4.6 Test build 0.1.0: one game between any two real FBS or FCS teams under college rules. The build in both bitnesses, every scripted check, the installer, the GitHub pre-release (r11, rule 0.37), the PLAYTEST_LIST for the owner. Gate G3.
  Model: Tier 2, effort medium.

## CP5 College plays (r6)

- C5.1 The catalog and the models: the option family, run-pass options, the spread and passing systems, tricks, the defenses of college-05 section 3, each with its outcome model and tests.
  Model: Tier 3, effort high.
- C5.2 Tempo and the pre-snap menus, the saved presets, the two dials; the key table checked against the master list.
  Model: Tier 3, effort high.
- C5.3 Playbook styles, each team's styles, the computer's calling profiles by style, scheme fit.
  Model: Tier 2, effort high.
- C5.4 The calibration to college play-by-play data, the mismatch curve between unequal teams, kicking; a fresh reviewer who measures the distributions.
  Model: Tier 3, effort high.
- C5.5 The optional timed moments (the option pitch, the kick), off by default, for a listening test.
  Model: Tier 2, effort high.
- C5.6 Descriptions for every new choice, the glossary, the plays guide, the key documents.
  Model: Tier 2, effort medium.

## CP6 Game day: the broadcast, the sound, Play Now

- C6.1 The college radio crew: the lines written new from the style guide, at least ten wordings for every kind of play result including the new kinds (a pitch, a targeting call, an overtime try), the color analyst's and the reporter's pools, the excited voice levels (rule 0.36), customizable as every pool is.
  Model: Tier 2, effort high.
- C6.2 Home field, the crowd that follows the game, weather with its sound beds and its effect on plays, the school sound slots, the volume groups.
  Model: Tier 2, effort high (Tier 3 if the mixer itself must change).
- C6.3 Play Now made whole: the settings of CF-75 to CF-77, open practice, the spoken tutorial, neutral fields, rivalry games named.
  Model: Tier 2, effort high.
- C6.4 Test build 0.2.0 and the owner's listening. Gate G4.
  Model: Tier 2, effort medium.

## CPS Real college football sound (r15; added 2026-12-11; the detailed plan is college-09)

The owner asked on 2026-12-11 for realistic crowd sounds, realistic college band music and realistic sound effects, preferably from YouTube and other public American football sounds, and gave rule r15 (always free, for blind players, liberty with sound, American college football sources only). `college-09-real-college-sound.md` is the whole plan: the limits that stay, the sources in order, the sound list, the recipe with ffmpeg and yt-dlp, the game side, the school map, the tests, decisions SD-1 to SD-9, questions SQ-1 to SQ-6 and risks R-S1 to R-S7. The sessions, where each fits, and their starting model and effort:

- CS.1 Sources and the sound list (research and records, no program code): before C2.6. Model: Tier 3, effort high.
- CS.2 Crowds, CS.3 Bands (generic), CS.4 Field sounds (sound files only, no program code): after C2.6; they may run while CP3 or CP4 is under way, one writer at a time. Model: Tier 2, effort high (CS.4 medium). Then gate GS1.
- CS.5 The engine for real sound: after C2.6, before C6.2. Model: Tier 3, effort high if the mixer must change, else Tier 2, effort high.
- CS.6 The school map (every FBS, then every FCS school's band and tradition sounds): after C4.1, before C6.4; may split into CS.6a and CS.6b. Model: Tier 2, effort high.
- CS.7 The check (a fresh Tier 3 reviewer that only reads) and the listening, folded into G4: before C6.4. Model: Tier 2, effort medium; reviewer Tier 3, effort high.

## CP7 Dynasty (r4)

Built from the frozen design of C2.4a to C2.4e. Each session keeps a many-season soak running against a control from its first hour (the NFL game's lesson: the soaks, not the unit tests, find the real faults).

- C7.1 The frame: the dynasty's save and slots, the calendar's stages, conferences and standings as data, the real first-season schedule, the fast simulation of the other games, the weekly flow and menu.
  Model: Tier 3, effort high.
- C7.2 The end of the regular season: tie-breakers, title games, the polls and the committee's rankings.
  Model: Tier 3, effort high.
- C7.3 The postseason: bowl selection, the playoff in its three formats, the FCS play-off, the short "win the playoff" mode; awards, the Heisman watch and ceremony, All-Americans; the history and record book; the trophy list.
  Model: Tier 3, effort high.
- C7.4 Test build 0.3.0: one whole season of a dynasty. Gate G5.
  Model: Tier 2, effort medium.
- C7.5 The players through the years: eligibility in both models, redshirts with the game count, progression, leaving and the draft model, the roster limit and cuts, walk-ons, position changes, practice plans, wear, suspensions.
  Model: Tier 3, effort high.
- C7.6 Recruiting, part one: the class generator, the board, the hours, the actions, the stages, visits, the signing days, built for the ear.
  Model: Tier 3, effort high.
- C7.7 Recruiting, part two: the other schools' fast model, money offers, automatic recruiting, pipelines, the calibration soak of class ranks and talent spread.
  Model: Tier 3, effort high.
- C7.8 Keeping the roster and the transfer portal.
  Model: Tier 3, effort high.
- C7.9 The coach, his levels and abilities, the athletic director's goals, the budget, support staff, facilities, coordinators, the carousel.
  Model: Tier 3, effort high.
- C7.10 The schedule generator for later seasons, custom conferences, create a school.
  Model: Tier 3, effort high for the generator; Tier 2, effort high if the session is split and the rest stands alone.
- C7.11 Several coaches on one PC; the Dynasty's settings; every menu, key, description, the help and the Dynasty guide.
  Model: Tier 2, effort high.
- C7.12 The long runs: 20 and 50 seasons, the whole program played by script, every invariant of DY-54, the spoken time budget, a fresh reviewer with his own mutations. Every run's numbers are dumped so a changed judge re-judges in seconds.
  Model: Tier 3, effort high.
- C7.13 Test build 0.5.0 and the owner's listening. Gate G6.
  Model: Tier 2, effort medium.

## CP8 Verification

- C8.1 Conformance: every CR, CF and DY item of the frozen requirements has a test that can fail (a reviewer reads test bodies, not names); the "no NFL word" test is on everywhere; the inventory of C0.3 is empty or every remaining line is explained.
  Model: Tier 2, effort high, with a Tier 3 reviewer.
- C8.2 The owner's playtest with his screen reader, and its fixes. Every automated check first, so the playtest covers only what needs ears.
  Model: Tier 2, effort high (Tier 3 for a fault nobody can explain).
- C8.3 Stress: both bitnesses, NVDA and JAWS absent, SAPI failing, thousands of voices, damaged data files (a broken roster file for one team must not stop the game), a full or unwritable log folder, a dynasty save cut off mid-write.
  Model: Tier 2, effort high.

## CP9 to CP11 Compile, installer, release 1.0.0 (r11)

The scripts exist from the NFL game and were renamed in C0.2; the repository exists since C0.1, so the playbook's P11 is mostly done early.

- C9.1 Compile and smoke test in both bitnesses; the size budget with about 30,000 players' data.
  Model: Tier 2, effort medium.
- C10.1 The installer, the portable zip, the scripted installer checks, the clean uninstall.
  Model: Tier 2, effort medium.
- C11.1 The README made whole, the search for anything private in the history, then at the owner's word (G7) version 1.0.0 as a full release with the installer, the zip, the checksums and the changelog file as assets.
  Model: Tier 2, effort medium.
- C11.2 Wrap-up: state, lessons, improvements to the playbooks, and one question to the owner about the optional platforms.
  Model: Tier 1 or Tier 2, effort low.

## CP12 After 1.0: the rest of "all U.S. college teams", and the career

Each is its own run of sessions (research, data, the level's play-off and rules, a soak, a build), planned in detail by the session that starts it.

- C12.1 Division II (161 schools, a 32-team play-off). Tier 2 high for the data, Tier 3 high for the dynasty's reach.
- C12.2 Division III (244 schools, a 40-team play-off, no athletic scholarships). The same.
- C12.3 The NAIA (96 schools, its own play-off and rules as C1.1 found them). The same.
- C12.4 The junior colleges (about 115), as teams to play and as the place transfers come from. The same.
- C12.5 The player career: design (Tier 3 high), then its build sessions, with its own listening tests.
- C12.6 Real history as data (past champions and records). Tier 2 medium.
- C12.7 Play between coaches over the internet, only if C2.4a found a simple way and the owner wants it. Tier 3 high.

## The yearly upkeep (after any release)

- Every August and every January: the roster pull, its audit and a data release (Tier 2, effort high).
- Every spring: the NCAA's rule changes into the rules-year table; the conferences' moves; the playoff's and the calendar's changes; the new schedule file (Tier 2, effort high; Tier 3 when a rule changes how a game ends).

## How big this is

73 sessions to version 1.0 as planned here: 66 (65 before the review of 2026-12-10 split C6.3) and the 7 of phase CPS added on 2026-12-11 (college-09). Of the 66: 36 judgment sessions on Tier 3 and 30 routine ones on Tier 2 or Tier 1; of the 7: CS.1 and CS.5 on Tier 3, the other 5 on Tier 2. For scale: NFL Football 4 went from its first session to 1.0.0 in a month of many sessions a day, and the college game starts from its finished program, tools and rules. The first thing the owner hears is test build 0.1.0, after 23 sessions when only the research and design that CP3 and CP4 need are done first (CP0; C1.1 and C1.2; C2.1, C2.2 and C2.5; CP3; CP4). The Dynasty is the largest phase by far (5 design sessions and 13 build sessions).

## The review of 2026-12-10: where the added items go

A review session on 2026-12-10 (college-00 section 8) added items CF-90 to CF-114 (college-04 section 11), DY-57 to DY-67 (college-06 section 14), CR-73 to CR-77 (college-02 section 13), the computer coach's game management (college-05 section 10) and the data fields of college-03 section 10. It also did the local part of C0.1 (see C0.1 above). This is the list by session; a session reads it with its own entry above.

One session is split: C6.3 becomes C6.3a (Play Now made whole, as written above, with CF-94 and CF-96) and C6.3b (listen to a game, play only part of a game, statistics by ear, results as text files: CF-91, CF-93, CF-97, CF-98; Tier 2, effort high). So the plan is 66 sessions to version 1.0.

- Every session, at its start (rule 0.41, written after the plan): reads the new comments on the repository's open issues and on issues where a question is asked; a question a player can answer is asked there, not only in a file.
- C0.3 also: measures the minutes a whole game takes to hear (CF-94); records what the NFL base already has of two players at one keyboard, computer against computer, a box score and a version check (CF-91, CF-92, CF-97, CF-112; question CQ-58); decides what becomes of the tests that read files from the gitignored `work\` folder (CQ-74).
- C1.1 also: CR-73 to CR-76 against the NFL side; the enforcement spot of CR-75 (CQ-16).
- C1.2 also: the sources of the place data, who may play in the postseason in 2026, the details of bowl eligibility (college-03 section 10; DY-64; CQ-28).
- C1.3b also: what data exists on college coaches' fourth-down, two-point and clock decisions (college-05 section 10.1; CQ-43). Done: research part 3 section 7.2.
- C1.5: takes every added item into the requirements with its verdict; the OPTIONAL and LATER ones must not delay a test build.
- C2.1 also: whether "the computer's side" is one seam (CF-92).
- C2.2 also: the wide side and the short side (CR-77, CQ-15), with the hash-mark decision.
- C2.3 also: the game-management tables, tempo under CR-73, call sheets (college-05 section 10).
- C2.4a also: the single season (CF-90), the settings' defaults (DY-57), the rule for saves across builds (CF-114), the target length of a game and of a season by ear (CQ-57).
- C2.4b also: athletes and early enrollees (DY-61). C2.4c also: the spring game's cost (CF-95). C2.4d also: the coach's contract, the coordinator's seat, the rule on made-up news (DY-58, DY-59, DY-67). C2.4e also: projections (DY-63).
- C2.5 also: team ratings and the power rating (CF-99, CF-100), the list of player types (CF-106), the data manifest (CF-113), the place data's format.
- C2.6 also: the sound cues and the field-position cue (CF-101, CQ-63), the college moments (CF-111), the second crew (CF-84, C1.6).
- C3.2 also: CR-73, CR-74, CR-76. C3.6 also: CR-75. C3.8 also: the rules half of CF-103.
- C4.1 also: the list component (CF-102) and the team ratings said in the team choice (CF-99).
- C4.3 also: the ratings script run, the player types assigned, editing a team (CF-99, CF-106, CF-107).
- C4.5 also: the manifest and the small download, the version check (CF-113, CF-112).
- C5.3 also: the player's own playbook and call sheets, the game-management tables built (CF-105; college-05 section 10.1).
- C6.1 also: the favourite's words and the college moments' lines (CF-100, CF-111), the second crew after the first (CF-84, C1.6). C6.2 also: the sound cues and the place (CF-101, CF-110).
- C7.1 also: playing part of a game inside the week, the opponent's report, the save rule (CF-93, CF-109, CF-114); listening to any game of the week (CF-91, D-1070); the favourite's score read first (CF-96, D-1071); the fence of C4.1 emptied: the 32-team season and the NFL Franchise reused on the league data or deleted, and CF-01's count test whole (D-1065).
- C7.3 also: the single season, the season's statistics and report, weekly honours, projections, who may play in the postseason, the weekly show on the polls and the award watch (CF-90, CF-97, CF-98, DY-45, DY-62, DY-63, DY-64).
- C7.6 also: team needs, athletes and early enrollees, types for prospects (DY-60, DY-61, CF-106).
- C7.9 also: the contract and the coordinator's seat (DY-58, DY-59). C7.10 also: sharing by file and future games (CF-108, DY-65).
- C7.11 also: the settings list, the questions before what cannot be undone, the Dynasty half of CF-103 (DY-57, DY-66); two players at one keyboard in Play Now with DY-55's two-coach game (CF-92, D-1069; Q-1047 and Q-1048).
- C7.12 also: the test for made-up news (DY-67). C7.4, C7.13 and C8.3 also: a kept save of every published build opens (CF-114).
- After 1.0 (CP12): the spring game if it was left (CF-95); a braille display only at the owner's word (CF-104, CQ-80).
