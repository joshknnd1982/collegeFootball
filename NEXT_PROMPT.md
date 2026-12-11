# NEXT_PROMPT: College Football (collegefootball)

- Updated: 2026-12-11 12:20, after session C2.1 (the architecture). Finished. Next: phase CP2, session C2.2, the rules design.
- Game: College Football. Its folder is `C:\Users\joshk\OneDrive\dev\games\collegefootball`, the game folder and the top of the Git repository; the program is in `game\`. Public repository: https://github.com/joshknnd1982/collegeFootball (remote `origin`).
- The owner's order, given in C0.3: after each prompt, session and phase, ALL changes go up to his GitHub, in this repository (rule 0.35, r10). Push every commit to `origin`, check that the remote tip equals the local commit, and say so in the report. Never push to `nfl-upstream`.

How to read this file. It is written for any AI coding agent; "the agent" is whichever one runs the session. It is rewritten whole after every completed prompt, phase and session (rule 0.44). Models by tier (AGENTS.part02.md 3.4): Tier 2 is Claude Code's Sonnet 5.5, Tier 3 is Opus 5.5.

## Where we are

- CP0, the bootstrap, is finished. CP1, the research, is finished; the requirements are frozen as version 1 (D-1060).
- CP2, the design, has begun: C2.1, the architecture, is finished. Next is C2.2, the rules design. CP3 (the college rules build) needs only C2.1 and C2.2.
- The program is still NFL Football 4 under College Football's name. It plays NFL rules, with NFL teams and rosters (D-1021). Nothing a player hears has changed since C0.2.
- CP2 writes spec files and no program code. The first college change to the program comes in C3.1.

## Session C2.1 (2026-12-11, Claude Code on Opus 5.5, effort high, four helpers and a fresh reviewer that only read)

- DONE: `spec\COLLEGE_ARCHITECTURE.md` (49 KB). It says how the NFL program becomes College Football:
  - the facts of the code it stands on, counted at commit d537ee2;
  - the module names (a new package `schools\` for the league data; `extras\college_rules.py`, `extras\rules_college.py`, `extras\rules_years.py`, `game\long_list.py`, `game\team_choice.py`, `game\play_now.py`, `extras\listen.py`);
  - school IDs (readable, permanent, never reused) and the league data that answers every count;
  - the Matchup, the record every game is given (the two schools, home or neutral, the season and rules year, who plays each side);
  - the fence: from C4.1 the old 32-team season and the NFL Franchise leave the player's path and wait for the Dynasty in C7.1, so test build 0.1.0 is Play Now only;
  - the seven-step order of C3.1 that takes the Classic mode and the N. F. L. rules choice off the player's path with the tests green after each step (CR-112), and the session that removes each mode check;
  - the rules-year table, the save markers, the computer's side, the pinned draws, the text table, and the build order of every CP3 and CP4 session.
- MAIN CHOICES:
  - The new rules class is the NFL rules class renamed by a script in C3.1, not a copy beside it: 20 checks in 14 files test for the NFL class, and a copy would silently switch them off (D-1062).
  - The original's rules stay inside the program as the engine's defaults and the test baseline; no player reaches them after C3.1. The Classic golden transcript stays until the rules audit C3.9, as D-1004 says (D-1068).
  - Two players at one keyboard (CF-92) is not one seam: about 80 to 95 places in 22 files. But the Dynasty's two-coach game (DY-55) needs the same work in C7.11, so CF-92 is built there with it, and you first hear it in test build 0.5.0 instead of 0.2.0 (D-1069).
- THE REVIEW: a fresh Opus 5.5 reviewer that only read returned 14 findings on the first draft. Two were blockers in the order of C3.1: the setting that chose Classic also chose the original's start-up music and celebration sounds, so it must be read from the rules object before the setting goes; and the list of tests that leave was far from complete. Each finding was checked in the files; all held; all are settled (section 12 of the file).
- REQUIREMENT LINES changed by D entry (D-1060): CR-01 (the fenced season's standings keep their tie columns until C7.1), CR-112 (an old saved game is refused from C4.1), CF-01 and CF-96 (C7.1 added to their builds), CF-91 (listening to any game of the week comes in C7.1), CF-92 (built in C7.11). The counts: 309 items, 284 IN 1.0, 4 OPTIONAL, 7 LATER, 14 NOT BUILT; first heard 0.1.0 122, 0.2.0 46, 0.3.0 34, 0.5.0 86.
- QUESTIONS ON GITHUB (rule 0.41): issue 1 (Q-1045, Q-1046) had no comment. New: Q-1047 (how a play call stays secret when two people play at one keyboard) and Q-1048 (whose time out the T key is then), asked in issue 2, https://github.com/joshknnd1982/collegeFootball/issues/2, label `question`. The defaults stand until a player answers: the other coach steps away and a call is confirmed only as "called"; T is the time out of the coach whose menu is open. Q-1039 is answered (fixes are carried by hand between the two games).
- Commits, each pushed to `origin` with the remote tip checked equal to the local commit:
  - 9f31240: the first draft of the architecture;
  - 78d20b7: the reviewed architecture, decisions D-1061 to D-1071, the requirement lines, the questions, the plan notes;
  - then the commit of the lessons, the state files and this file.
- RAN: the six document tests (`test_c15_requirements.py`, `test_c14_college_radio_guide.py`, `test_rs1_radio_style.py`, `test_p11_readme.py`, `test_changelog.py`, `test_college_no_nfl_words.py`) in `cfb-64` and `cfb-32`: 49 passed in each, before and after the changes. `sync_playbooks.py --check --skip nfl4`, the sync, and the check again: all copies identical, nfl4 skipped.
- NOT RUN: the full suites, the build, an installer. No program code changed, and nobody listened to the game.
- Lessons B-T204 to B-T208 in the master `fixesforgames.part19.md` (16 KB), synced with `--skip nfl4`.
- State files: `PROJECT_STATE.md` was 51 KB, so the paragraphs of C1.2 and older moved word for word to `PROJECT_STATE.part02.md`; the C2.1 paragraph is under "How to run things".
- Open questions: still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6). Partly answered: Q-1024 (C2.5), Q-1031 (C2.4a), Q-1040 (C3.1). Asked on GitHub: Q-1045, Q-1046 (issue 1), Q-1047, Q-1048 (issue 2).

Decisions made automatically in C2.1 (each can be overturned in a sentence):
- D-1061: the architecture and how its review was settled.
- D-1062: the new rules class is the NFL class renamed; the original's rules stay as the engine's defaults and test baseline.
- D-1063: the seven steps of C3.1, each with the tests green.
- D-1064: the rules-year table (numbers that change by season in a data file; a game keeps its rules' values when saved).
- D-1065: school IDs, no count in code, and the fence of the 32-team season and the NFL Franchise until C7.1.
- D-1066: save markers; old saved games open with one sentence until C4.1 and are refused after it, never changed or deleted.
- D-1067: one text table, and no shipped text made from a file outside the repository.
- D-1068: the college golden transcript from C3.1, the Classic one until C3.9.
- D-1069: two players at one keyboard is built with the Dynasty's two-coach game in C7.11.
- D-1070: listening to a game: C6.3b, and any game of the week in C7.1.
- D-1071: the team choice, the favourite school and the list component.

## Owner-needed (one at a time; the recommended answer first)

1. Nothing is needed to start C2.2.
2. Before session C4.2 (gate G1, Q-1000): real college players' names in the public repository. Recommended: yes, as your rules 0.19, 0.32 and r13 say, with the four safeguards (the players in a separate data file, a made-up-rosters option, removal on request, facts only).
3. Optional, at the first listening (G3, Q-1041): braille display output. Recommended: no for version 1.0.
4. When you like: restart the PC once (it frees the empty `nfl4\game` folder) and empty the Windows Recycle Bin.

## What the next session does

CP2, session C2.2: the rules design (the `college-07` entry C2.2, and "C2.2 also": the wide side and the short side, CR-77, CQ-15, with the hash-mark decision). It writes `spec\COLLEGE_RULES_DESIGN.md` and no program code. In short:

1. Read the entry C2.2 and "C2.2 also" in `college-07-phases-and-sessions.md`; sections 12 and 15 of `college-02-rules-ncaa-vs-nfl.md`; `spec\COLLEGE_ARCHITECTURE.md` in full (above all sections 2.1, 5, 6 and 11: the rules class, the order of C3.1, the rules-year table, the build order); part 1 of `spec\COLLEGE_RULES_RESEARCH` (the summary and the book's silences) and the other parts as each area needs them; decisions D-1031, D-1032, D-1054 and D-1061 to D-1071; questions Q-1005, Q-1006, Q-1008, Q-1042 and Q-1046.
2. Read the 111 items whose Design names C2.2 (CR-01 to CR-111, CF-103, DY-10) in parts 2, 4 and 5 of `spec\COLLEGE_REQUIREMENTS`.
3. Design, from the code of `extras\nfl_rules.py` and the hooks of `game\rules.py` (read them; change nothing): the `CollegeRules` answers area by area in the order of CP3 (the clock, overtime, catches and the runner down, the kicking game, penalties and their enforcement, targeting with review, ejection and suspension, replay and challenges); the hooks to add; the playing-rule keys of the rules-year table and the fixed numbers of `rules_college.py`; the hash-mark decision (CR-47) with the wide and short side (CR-77); which rules the lower levels play without; the tests of each area named by CR ID.
4. Write `spec\COLLEGE_RULES_DESIGN.md` (in parts if it passes 55 KB). A fresh reviewer (a Tier 3 subagent that only reads and did not write it) checks it against the rulebook research and the code before the session ends, with its own probes.
5. Records: decisions from D-1072 in `spec\DECISIONS.part17.md` (46 KB now; start `DECISIONS.part18.md` before it would pass 55 KB); the C2.2 status line in `college-07`; the sweep of Q-1000 to Q-1048 (`work\c15\list_questions.py`; new questions from Q-1049 in `spec\OPEN_QUESTIONS.part06.md`, 11 KB); read issues 1 and 2 first; a question a player can answer goes to GitHub at once (rule 0.41). A requirement item changes only by a D entry that names it, its line changed in the same commit (D-1060), and the counts with it.
6. Commit after each working step, push, and check the remote tip each time.
7. Lessons go into the master `C:\Users\joshk\OneDrive\dev\fixesforgames.part19.md` (16 KB, B-T208 the newest). Then run `sync_playbooks.py --check --skip nfl4` and the sync.
8. Write the new paragraph at the top of `PROJECT_STATE.md` (under "How to run things"; 32 KB), the line in `SESSION_LOG.md`, and this file whole for the next session: C2.5, the data model and speed (Tier 3, effort high), which comes before the Dynasty design.

After it: C2.5 (data model and speed), C2.3 (plays), C2.4a to C2.4e (the Dynasty), C2.6 (broadcast and sound). CP3 may start after C2.2 if the owner prefers to build before the rest of the design.

## Model and effort for C2.2

- Model: Tier 3 (Claude Code: Opus 5.5), in a fresh session. Reason: the rules design has many interlocking cases (the clock, overtime, enforcement, targeting with review), `college-07` gives it Tier 3, and a mistake flows into nine build sessions.
- Effort: high. Reason: each rule must be read against the book's research and the NFL code it replaces, and the reviewer must run its own probes.
- Escalate: if an area's design fails the reviewer's probes twice, raise the effort one level and record why.

Set the model and the effort in the agent's own controls (Claude Code: the app's model menu and effort control; Codex: `/model` and `model_reasoning_effort`). Start a fresh session (Claude Code: `/clear` or a new session; Codex: `/new`), so the entry files load again.

## Warnings for any session

1. The NFL game lives in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4` and in https://github.com/joshknnd1982/nfl-football-4-audio-game. A college session NEVER writes to either (rule 0.43 (3)). Read-only comparisons are allowed; redirect the NFL game's data folder to a scratch folder first, as B-T173 says. Never touch the installed NFL Football 4 or `%APPDATA%\Kitchensinc Revival\NFL Football 4`.
2. Remotes: `origin` is the college repository. `nfl-upstream` is the NFL game, with the push address `DISABLED_never_push_to_the_NFL_game` and no tags. Push only to `origin`, and never force.
3. The rule files sync with `C:\Users\joshk\OneDrive\dev\games\tools\sync_playbooks.py` WITH `--skip nfl4`. Run `--check --skip nfl4` first; it must say nfl4 is skipped.
4. Tests pin the words of `README.md`, `CHANGELOG.md`, `PLAYTEST_LIST.md`, `SOUNDS_NOTICE.txt`, `.github\ISSUE_TEMPLATE\bug_report.md` and `release\installer_info.txt` (`game\tests\test_p11_readme.py`, `test_changelog.py`). Change such a text and its test in the same commit. `test_c15_requirements.py` checks the frozen requirements against the plan files and requires every open question to be named in part 5 section 11: a new question gets its line there in the same commit.
5. Run suites one at a time: two at once, or a soak beside a suite, give timing failures. Expect 7,213 passed and 11 skipped before C1.4's, C1.5's and C1.6's new tests (now 13 more); a higher skip count means a lost gitignored `work\` file (Q-1040).
6. No suite may write into a real player folder (`conftest.py`, D-1025).
7. Use absolute paths in tool calls, because the shell's working folder changes after a `cd`. Write edit scripts and commit messages with the file-writing tool. Every markdown file is LF; count line ends on the bytes, not with grep in Git Bash (B-T199).
8. An empty folder `nfl4\game` may still be held open by some program (B-T165). It holds no file and Git does not see it. Try rmdir once; if it is still held, leave it. Never stop a process you did not start.
9. Copyright and privacy in research: no long quotation of any page; working material stays in the gitignored `work\`; a commercial game's features and plays are concepts, never its names, texts, numbers, ratings or art; a real broadcast's audio and transcript are never committed, shipped or quoted (rule 0.33).
10. Before ANY page or file of a site is saved, read its robots file and terms and record the verdict (D-1047, B-T191, B-T192). EA's pages are never fetched by a script (D-1042).
11. Helpers' and reviewers' findings carry remarks and guesses; the lead checks every one in the files (B-T197). A rule's action deferred "until" something must quote the rule's words that allow it (B-T202). Before calling a change small, count every form of it and read the test rigs' defaults (B-T204).

## Prompt for the next session (C2.2; paste it as the first message; it works in any agent)

```
Follow AGENTS.md and the rule parts it names (an agent that did not load AGENTS.part01.md, AGENTS.part02.md and AGENTS.part03.md reads them in full first; rules 0.41, 0.43 and 0.44 matter most here). Game: collegefootball. Folder: C:\Users\joshk\OneDrive\dev\games\collegefootball (the game folder and the top of the Git repository; the program is in game\). First read NEXT_PROMPT.md, PROJECT_STATE.md (its first section "How to run things" has every command), college.md and college-00-master-plan.md in that folder in full, then the entry "C2.2", "C2.2 also" and the section "What every session does" in college-07-phases-and-sessions.md, sections 12 and 15 of college-02-rules-ncaa-vs-nfl.md, spec\COLLEGE_ARCHITECTURE.md in full, part 1 of spec\COLLEGE_RULES_RESEARCH and the other parts as each area needs them, part 1 of spec\COLLEGE_REQUIREMENTS and every item there whose Design names C2.2, decisions D-1031, D-1032, D-1054 and D-1061 to D-1071 in spec\DECISIONS, questions Q-1005, Q-1006, Q-1008, Q-1042 and Q-1046, and fixesforgames section A and entries B-T197 to B-T208. Run phase CP2, session C2.2: the rules design. Before anything else run git status and git remote -v: origin must be joshknnd1982/collegeFootball and nfl-upstream must have the push address DISABLED_never_push_to_the_NFL_game; never push to nfl-upstream, never fetch its tags, never write to C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4 or to the NFL repository, and never touch the installed NFL Football 4 or its files in %APPDATA%\Kitchensinc Revival\NFL Football 4. Read the new comments on the college repository's issues first, issues 1 and 2 included (rule 0.41). Then do the steps under "What the next session does" in NEXT_PROMPT.md, in order: design from the code of extras\nfl_rules.py and the hooks of game\rules.py the CollegeRules answers area by area in the order of CP3 (the clock, overtime, catches and the runner down, the kicking game, penalties and enforcement, targeting with review, ejection and suspension, replay and challenges), the hooks to add, the rules-year keys and the fixed numbers of rules_college.py, the hash-mark decision (CR-47) with the wide and short side (CR-77), which rules the lower levels play without, and the tests of each area by CR ID; write spec\COLLEGE_RULES_DESIGN.md and have a fresh read-only Tier 3 reviewer check it with its own probes. Change no program code and build no installer; a requirement item changes only by a D entry that names it (D-1060). Commit after each working step and push every commit to origin, checking the remote tip; after each prompt, session and phase all changes are on GitHub in the college repository. Write the lessons into the master fixesforgames and run games\tools\sync_playbooks.py with --skip nfl4 (check first). Use absolute paths; write edit scripts and commit messages with your file-writing tool. Say what was and was not run. Rewrite NEXT_PROMPT.md whole after every prompt you complete (rule 0.44). Do only this session, then rewrite NEXT_PROMPT.md whole for C2.5 with its model and effort, and give me the next session block.
```
