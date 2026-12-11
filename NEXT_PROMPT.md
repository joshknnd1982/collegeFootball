# NEXT_PROMPT: College Football (collegefootball)

- Updated: 2026-12-11 11:10, after session C1.6 (the audit and the freeze). Finished; phase CP1 is finished. Next: phase CP2, session C2.1, the architecture.
- Game: College Football. Its folder is `C:\Users\joshk\OneDrive\dev\games\collegefootball`, the game folder and the top of the Git repository; the program is in `game\`. Public repository: https://github.com/joshknnd1982/collegeFootball (remote `origin`).
- The owner's order, given in C0.3: after each prompt, session and phase, ALL changes go up to his GitHub, in this repository (rule 0.35, r10). Push every commit to `origin`, check that the remote tip equals the local commit, and say so in the report. Never push to `nfl-upstream`.

How to read this file. It is written for any AI coding agent; "the agent" is whichever one runs the session. It is rewritten whole after every completed prompt, phase and session (rule 0.44). Models by tier (AGENTS.part02.md 3.4): Tier 2 is Claude Code's Sonnet 5.5, Tier 3 is Opus 5.5.

## Where we are

- CP0, the bootstrap, is finished.
- CP1, the research, is finished: the rules (C1.1), the teams and the season's rules (C1.2), the model game's features (C1.3a), college plays (C1.3b), the radio study (C1.4), the requirements (C1.5) and their audit and freeze (C1.6).
- The requirements, `spec\COLLEGE_REQUIREMENTS.part01.md` to `part05.md`, are frozen as version 1. Every later session builds against them; an item changes only through a D entry that names it.
- The program is still NFL Football 4 under College Football's name. It plays NFL rules, with NFL teams and rosters (D-1021). Nothing a player hears has changed since C0.2.
- CP2 is design: it writes spec files and no program code. The first college change to the program comes in CP3.

## Session C1.6 (2026-12-11, Claude Code on Opus 5.5, effort high, four Tier 2 helpers that only read)

- DONE: the audit, `spec\COLLEGE_REQUIREMENTS_AUDIT.md`: 77 findings, each with its source and its fix, every one settled.
  - 37 items had no design session, and two could have been designed after their build. Each now has a design session that runs before its build.
  - Tests that would have pinned a wrong rule were corrected against the rulebook research. Examples: a coach's challenge is charged when the ruling stands, not when it is overturned (CR-10); a first targeting foul ends only that game (DY-10); more than two steps after a fair catch is the foul (CR-43).
  - Facts the research corrects: the playoff field (CF-54), a thirteenth game for a trip to Hawaii (CF-13), the play counts (CF-67), the coach-change portal window (DY-29), bowl rules for reclassifying schools (DY-64), and others.
  - CF-84, a second radio crew, is now in 1.0, built in C6.1 after the first crew. Your rule r3 asks for as many of the model game's features as possible, and the plan and the research both said build it. If C6.1 runs out of time, a D entry there moves it later; it never delays a test build.
  - A gap: no item said that the Classic mode and the NFL rules mode leave the player's path. It is now CR-112, built in C3.1.
- THE FREEZE: part 1 says "Status: Version 1, frozen 2026-12-11 in session C1.6 (D-1060)." `game\tests\test_c15_requirements.py` now requires that line, and a design session for every item that is built, run before its build in CP3 and CP4. Both new checks fail on the C1.5 draft, as they should.
- THE COUNTS: 309 items: 284 IN 1.0, 4 OPTIONAL, 7 LATER, 14 NOT BUILT. By the first test build that carries them: 0.1.0 122 items, 0.2.0 47, 0.3.0 34, 0.5.0 85.
- QUESTIONS ON GITHUB (rule 0.41): Q-1045 (a neutral radio crew or a home crew) and Q-1046 (is a time out asked for during a play still charged when the play stopped the clock anyway) are asked in issue 1, https://github.com/joshknnd1982/collegeFootball/issues/1, with the label `question`. The game keeps its defaults (neutral; charged) until a player answers. Earlier sessions had held them back "until the game has testers", a condition the rule does not have (D-1057).
- HOW: the four helpers read the items against the research and returned findings; they wrote nothing. The lead checked every finding in the files (all but three held; the audit's section 7 says why those three were left). The changes went through the generator: `py -3.14 -I work\c16\apply_c16.py` writes the overrides and CR-112's row, then `py -3.14 -I work\c15\make_requirements.py --write` rewrites the five parts (both folders are gitignored).
- Plan files: CR-112 in `college-02` section 15; in `college-07` the C1.6 status line, CR-112 under C3.1, the second crew under C2.6 and C6.1, the weekly show (DY-45) under C7.3.
- Commits, each pushed to `origin` with the remote tip checked equal to the local commit:
  - 4b79916: the audit, the regenerated requirements, the test, the plan files and the records;
  - then the commit of the lessons, the state files and this file.
- RAN:
  - `test_c15_requirements.py` (now 9 tests) with `test_c14_college_radio_guide.py`, `test_rs1_radio_style.py`, `test_p11_readme.py`, `test_changelog.py` and `test_college_no_nfl_words.py`, in `cfb-64` and `cfb-32`: 49 passed in each.
  - The two new checks against the C1.5 draft: both fail, as they should.
  - `release_notes.py --check 0.1.0`: PASS.
  - `sync_playbooks.py --check --skip nfl4`, then the sync: all copies identical, nfl4 skipped.
- NOT RUN: the full suites, the build, an installer. No program code changed, and nobody listened to the game.
- Lessons B-T200 to B-T203 in the master `fixesforgames.part19.md`, synced with `--skip nfl4`.
- Open questions: read first, the college repository had no issue. nfl4's issue 23 (its Q-104, the same question as Q-1046) had no tester's answer by 2026-12-11 (read only). The sweep of Q-1000 to Q-1046 answered none; no new question. Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6). Partly answered: Q-1024 (C2.5), Q-1031 (C2.4a), Q-1040 (C3.1).

Decisions made automatically in C1.6 (each can be overturned in a sentence):
- D-1056: the audit's settlements. It also corrects three earlier decisions: D-1034's better-of-two eligibility rule covers the class of 2026 too; D-1036's "sixth" playoff bid is the fifth; D-1055 called CF-92 "a fair computer coach", but CF-92 is two players at one keyboard. And it brings CF-84, the second crew, into 1.0.
- D-1057: a question a player can answer goes to GitHub when it arises, not when the game has testers.
- D-1058: without your CollegeFootballData key, rule 0.32's second roster source is each school's own second publication (its game notes or media guide roster), plus a person's check of a sample; the report names every team with no second source.
- D-1059: before 1.0, every play concept still waiting for a source is built, merged into another, or recorded as no distinct real play, so no real play is missing at 1.0 (rule 0.20).
- D-1060: the freeze, version 1.

## Owner-needed (one at a time; the recommended answer first)

1. Nothing is needed to start C2.1.
2. Before session C4.2 (gate G1, Q-1000): real college players' names in the public repository. Recommended: yes, as your rules 0.19, 0.32 and r13 say, with the four safeguards (the players in a separate data file, a made-up-rosters option, removal on request, facts only).
3. Optional, at the first listening (G3, Q-1041): braille display output. Recommended: no for version 1.0.
4. When you like: restart the PC once (it frees the empty `nfl4\game` folder) and empty the Windows Recycle Bin.

## What the next session does

CP2, session C2.1: the architecture (the `college-07` entry C2.1, and "C2.1 also": whether the computer's side is one seam, CF-92). It writes `spec\COLLEGE_ARCHITECTURE.md` and the build order, and no program code. In short:

1. Read the entry C2.1, "C2.1 also" and "What every session does" in `college-07-phases-and-sessions.md`; `college-01-nfl4-baseline.md`; section 8 of `college-03-teams-and-data.md`; `spec\COLLEGE_BASELINE_C03.md` (the measured base: the 32, 8 and 4 counts, the nine engine step methods that ask the player, the save markers, the version check); `spec\COLLEGE_NFL_INVENTORY.tsv` and D-1029 (the NFL words, area by area); decisions D-1004, D-1021, D-1026, D-1029 and D-1056 to D-1060; Q-1032, Q-1039 and Q-1040.
2. Read the items the frozen requirements give to C2.1 (Design: C2.1): CR-112 (Classic and the NFL rules mode leave the player's path), CF-01 (Play Now, schools picked by level, conference and letters), CF-91 (listen to a game), CF-92 (two players at one keyboard, if the computer's side is one seam), CF-96 (a favourite school), CF-102 (one list component for every long list). Read also every item first built in CP3 and CP4, since the architecture must carry them.
3. Design, from the code (read it; change nothing): the team database and its IDs for hundreds of schools at every level; where every 32, 8 and 4 is read from data; the order in which the Classic switch and the NFL rules mode leave the player's path, with the suite green at each step (CR-112, Q-1040's tests); the module names; the text table; the save markers; the rules-year table; the college golden transcript that pins a seeded college game once CP3 ends; and the CF-92 seam, settled by a D entry (built in C6.3a, or LATER with its reason).
4. Write `spec\COLLEGE_ARCHITECTURE.md` (in parts if it passes 55 KB) and the build order for CP3 and CP4. A fresh reviewer (a Tier 2 or Tier 3 subagent that only reads) checks it before the session ends, as `college-07` section 0 asks.
5. Records: decisions from D-1061 in `spec\DECISIONS.part17.md`; the C2.1 status line in `college-07`; the sweep of Q-1000 to Q-1046 (new questions from Q-1047, in `spec\OPEN_QUESTIONS.part06.md`); a question a player can answer goes to GitHub at once (rule 0.41). A requirement item changes only by a D entry that names it, its line changed in the same commit (D-1060).
6. Commit after each working step, push, and check the remote tip each time.
7. Lessons go into the master `C:\Users\joshk\OneDrive\dev\fixesforgames.part19.md` (9.9 KB, B-T203 the newest). Then run `sync_playbooks.py --check --skip nfl4` and the sync.
8. Write the new paragraph at the top of `PROJECT_STATE.md` (under "How to run things"; the file is 51 KB, so first move the oldest paragraphs to `PROJECT_STATE.part02.md`, keeping "How to run things" at the top of part 1), the line in `SESSION_LOG.md`, and this file whole for C2.2 (the rules design: Tier 3, effort high).

After it: C2.2, the rules design. CP3 needs only C2.1 and C2.2.

## Model and effort for C2.1

- Model: Tier 3 (Claude Code: Opus 5.5), in a fresh session. Reason: the architecture decides how every later session changes a large inherited program, and `college-07` gives it Tier 3; a mistake here flows into every build session.
- Effort: high. Reason: it is a judgment across the engine, the menus, the saves and the tests, with the suite to keep green at every step.
- Escalate: if the CF-92 seam or the order of the Classic removal cannot be settled from the code after two tries, raise the effort one level and record why.

Set the model and the effort in the agent's own controls (Claude Code: the app's model menu and effort control; Codex: `/model` and `model_reasoning_effort`). Start a fresh session (Claude Code: `/clear` or a new session; Codex: `/new`), so the entry files load again.

## Warnings for any session

1. The NFL game lives in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4` and in https://github.com/joshknnd1982/nfl-football-4-audio-game. A college session NEVER writes to either (rule 0.43 (3)). Read-only comparisons are allowed; redirect the NFL game's data folder to a scratch folder first, as B-T173 says. Never touch the installed NFL Football 4 or `%APPDATA%\Kitchensinc Revival\NFL Football 4`.
2. Remotes: `origin` is the college repository. `nfl-upstream` is the NFL game, with the push address `DISABLED_never_push_to_the_NFL_game` and no tags. Push only to `origin`, and never force.
3. The rule files sync with `C:\Users\joshk\OneDrive\dev\games\tools\sync_playbooks.py` WITH `--skip nfl4`. Run `--check --skip nfl4` first; it must say nfl4 is skipped.
4. Tests pin the words of `README.md`, `CHANGELOG.md`, `PLAYTEST_LIST.md`, `SOUNDS_NOTICE.txt`, `.github\ISSUE_TEMPLATE\bug_report.md` and `release\installer_info.txt` (`game\tests\test_p11_readme.py`, `test_changelog.py`). Change such a text and its test in the same commit. `test_c15_requirements.py` checks the frozen requirements against the plan files: a new requirement gets its ID in the plan file first, and no other line starts with an ID (B-T198).
5. Run suites one at a time: two at once, or a soak beside a suite, give timing failures. Expect 7,213 passed and 11 skipped before C1.4's, C1.5's and C1.6's new tests (now 13 more); a higher skip count means a lost gitignored `work\` file (Q-1040).
6. No suite may write into a real player folder (`conftest.py`, D-1025).
7. Use absolute paths in tool calls, because the shell's working folder changes after a `cd`. Write edit scripts and commit messages with the file-writing tool. Every markdown file is LF; count line ends on the bytes, not with grep in Git Bash (B-T199).
8. An empty folder `nfl4\game` may still be held open by some program (B-T165). It holds no file and Git does not see it. Try rmdir once; if it is still held, leave it. Never stop a process you did not start.
9. Copyright and privacy in research: no long quotation of any page; working material stays in the gitignored `work\`; a commercial game's features and plays are concepts, never its names, texts, numbers, ratings or art; a real broadcast's audio and transcript are never committed, shipped or quoted (rule 0.33).
10. Before ANY page or file of a site is saved, read its robots file and terms and record the verdict (D-1047, B-T191, B-T192). EA's pages are never fetched by a script (D-1042).
11. Helpers' rows and findings carry remarks and guesses; the lead checks every one in the files (B-T197). A rule's action deferred "until" something must quote the rule's words that allow it (B-T202).

## Prompt for the next session (C2.1; paste it as the first message; it works in any agent)

```
Follow AGENTS.md and the rule parts it names (an agent that did not load AGENTS.part01.md, AGENTS.part02.md and AGENTS.part03.md reads them in full first; rules 0.41, 0.43 and 0.44 matter most here). Game: collegefootball. Folder: C:\Users\joshk\OneDrive\dev\games\collegefootball (the game folder and the top of the Git repository; the program is in game\). First read NEXT_PROMPT.md, PROJECT_STATE.md (its first section "How to run things" has every command), college.md and college-00-master-plan.md in that folder in full, then the entry "C2.1", "C2.1 also" and the section "What every session does" in college-07-phases-and-sessions.md, college-01-nfl4-baseline.md, section 8 of college-03-teams-and-data.md, spec\COLLEGE_BASELINE_C03.md, part 1 of spec\COLLEGE_REQUIREMENTS and every item there whose Design is C2.1 or whose first build is in CP3 or CP4, decisions D-1004, D-1021, D-1026, D-1029 and D-1056 to D-1060 in spec\DECISIONS, and fixesforgames section A and entries B-T197 to B-T203. Run phase CP2, session C2.1: the architecture. Before anything else run git status and git remote -v: origin must be joshknnd1982/collegeFootball and nfl-upstream must have the push address DISABLED_never_push_to_the_NFL_game; never push to nfl-upstream, never fetch its tags, never write to C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4 or to the NFL repository, and never touch the installed NFL Football 4 or its files in %APPDATA%\Kitchensinc Revival\NFL Football 4. Read the new comments on the college repository's issues first, issue 1 included (rule 0.41). Then do the steps under "What the next session does" in NEXT_PROMPT.md, in order: design from the code how the NFL program becomes one for hundreds of schools under college rules (the team database and IDs, every 32, 8 and 4 read from data, the order in which Classic and the NFL rules mode leave the player's path with the suite green at each step, the module names, the text table, the save markers, the rules-year table, the college golden transcript, and whether the computer's side is one seam for CF-92, settled by a D entry); write spec\COLLEGE_ARCHITECTURE.md and the build order, and have a fresh read-only reviewer check it. Change no program code and build no installer; a requirement item changes only by a D entry that names it (D-1060). Commit after each working step and push every commit to origin, checking the remote tip; after each prompt, session and phase all changes are on GitHub in the college repository. Write the lessons into the master fixesforgames and run games\tools\sync_playbooks.py with --skip nfl4 (check first). Use absolute paths; write edit scripts and commit messages with your file-writing tool. Say what was and was not run. Rewrite NEXT_PROMPT.md whole after every prompt you complete (rule 0.44). Do only this session, then rewrite NEXT_PROMPT.md whole for C2.2 with its model and effort, and give me the next session block.
```
