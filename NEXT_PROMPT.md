# NEXT_PROMPT: College Football (collegefootball)

- Updated: 2026-12-11 10:25, after session C1.4 (the radio study). Finished. Next: phase CP1, session C1.5, the requirements.
- Game: College Football. Its folder is `C:\Users\joshk\OneDrive\dev\games\collegefootball`, the game folder and the top of the Git repository; the program is in `game\`. Public repository: https://github.com/joshknnd1982/collegeFootball (remote `origin`).
- The owner's order, given in C0.3: after each prompt, session and phase, ALL changes go up to his GitHub, in this repository (rule 0.35, r10). Push every commit to `origin`, check that the remote tip equals the local commit, and say so in the report. Never push to `nfl-upstream`.

How to read this file. It is written for any AI coding agent; "the agent" is whichever one runs the session. It is rewritten whole after every completed prompt, phase and session (rule 0.44). Models by tier (AGENTS.part02.md 3.4): Tier 2 is Claude Code's Sonnet 5.5, Tier 3 is Opus 5.5.

## Where we are

- CP0, the bootstrap, is finished.
- CP1, the research, has five sessions done: the rules (C1.1), the teams and the season's rules (C1.2), the model game's features (C1.3a), college plays (C1.3b) and the radio study (C1.4). C1.5 (the requirements) and C1.6 (the audit and the freeze) close CP1.
- The program is still NFL Football 4 under College Football's name. It plays NFL rules, with NFL teams and rosters (D-1021). Nothing a player hears has changed since C0.2.
- CP1 and CP2 are research and design: they write spec files and no program code. The first college change comes in CP3.

## Session C1.4 (2026-12-11, Claude Code on Opus 5.5, no helpers)

- DONE: `spec\RADIO_COLLEGE_FOOTBALL_STYLE.md`, the college radio style guide (22 KB, the template's eight sections, 17 example lines written new), and its test `game\tests\test_c14_college_radio_guide.py`.
- HOW:
  - The Internet Archive's robots file and terms were read first and recorded (reading and a private copy for research allowed, nothing republished; D-1047). Video sites were not used: their terms bar downloads.
  - Five whole college broadcasts were found, none with a license label: a school network's call of a ranked game of 2010, an HBCU network's web stream of 2005, classic calls of 1974 and 1946, a Division III college station's call of 2019.
  - All five were transcribed in full with faster-whisper on the GPU (Python 3.14, PyAV pinned to 16.1.0), and counted with one script together with the NFL guide's two calls. The hits of every counted move were read by the agent.
- FOUND:
  - A college call has the NFL call's pace and sentence length (median 8 to 11 words).
  - The college moves: a player's class year and home town, the coach called Coach, the polls, the conference race, and other games' scores at the breaks and the half.
  - Rivalry, traditions, students and the award race are rare during play; they belong to the sign-on, the half and the final.
  - The band depends on the call: none on the 2010 school network, often on the 1946 national call, a halftime feature on the HBCU network.
  - School networks lean to their own team; national calls are even.
  - Missing from the Archive: a named rivalry game, and any big-network call after 2015. None of the calls has the current Two-Minute Timeout.
- DELETED (rule 0.33): Whisper's environment, the 1.6 GB model, the 0.9 GB of audio and the nine study scripts. Checked: nothing of them is left on the PC. The transcripts and counts stay in the gitignored `work\radio\`.
- Commits, each pushed to `origin` with the remote tip checked equal to the local commit:
  - 2fbf828: the guide and its test;
  - 0e3b97d: the decisions, the questions and the plan notes;
  - then the commit of the lessons, the state files and this file.
- RAN:
  - The guide's line check against all seven transcripts: PASS (ASCII, at most 150 characters, no digit, no line twice, no run of eight words of any transcript).
  - The new test with `test_rs1_radio_style.py`, `test_p11_readme.py`, `test_changelog.py` and `test_college_no_nfl_words.py`, in `cfb-64` and `cfb-32`: 40 passed in each.
  - `release_notes.py --check 0.1.0`: PASS.
  - `sync_playbooks.py --check --skip nfl4`, then the sync: all copies identical, nfl4 skipped.
- NOT RUN: the full suites, the build, an installer. No program code changed, and nobody listened to the game.
- NOT DONE: the radio lines themselves (C6.1) and the crew's design (C2.6).
- Lessons B-T194 to B-T196 in the master `fixesforgames.part19.md` (new: part 18 is full), and the Whisper recipe of playbook 7.24 updated, synced with `--skip nfl4`.
- Open questions:
  - Answered: Q-1033 (where the broadcasts are).
  - New: Q-1045, a neutral crew or a home crew for the player's team. Default: neutral (D-1052); C2.6 decides whether a home crew is a setting.
  - Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6), Q-1045 (C2.6).
  - GitHub: the repository has no issues and no tester yet, so nothing was read there and nothing was asked (rule 0.41).

Decisions made automatically in C1.4 (each can be overturned in a sentence):
- D-1051: the college radio guide is the authority for the college broadcast; C2.6 designs the crew from it and C6.1 writes the lines to it.
- D-1052: the radio crew is neutral by default; a home crew for your team is a design option for C2.6.

## Owner-needed (one at a time; the recommended answer first)

1. Nothing is needed to start C1.5.
2. Before session C4.2 (gate G1, Q-1000): real college players' names in the public repository. Recommended: yes, as your rules 0.19, 0.32 and r13 say, with the four safeguards (the players in a separate data file, a made-up-rosters option, removal on request, facts only).
3. Optional, at the first listening (G3, Q-1041): braille display output. Recommended: no for version 1.0.
4. When you like: restart the PC once (it frees the empty `nfl4\game` folder) and empty the Windows Recycle Bin.

## What the next session does

CP1, session C1.5: the requirements (the college-07 entry C1.5, and its line in "The review of 2026-12-10: where the added items go"). In short:

1. Read the entry C1.5, "What every session does" and "The review of 2026-12-10" in `college-07-phases-and-sessions.md`; section 4 of `college-00-master-plan.md` (how each standing rule takes its college form); `college.md` (the owner's rules r1 to r14).
2. The inputs, about 860 KB in all:
   - the plan: `college-02` (the CR items), `college-03`, `college-04` (the CF items), `college-05`, `college-06` (the DY items), with their "C1.x:" notes;
   - the research, which wins over the plan's summaries: `spec\COLLEGE_RULES_RESEARCH.part01.md` to `part08.md` (D-1031), `spec\COLLEGE_TEAMS_RESEARCH` and `COLLEGE_SEASON_RULES_RESEARCH` (two parts each) with `COLLEGE_DATA_SOURCES.md` (D-1033), `spec\CFB27_FEATURE_RESEARCH.part01.md` and `part02.md` (D-1043), `spec\COLLEGE_PLAYS_RESEARCH.part01.md` to `part03.md` (D-1045), and `spec\RADIO_COLLEGE_FOOTBALL_STYLE.md` (D-1051);
   - the standing rules 0.10 to 0.44 (`AGENTS.part01.md` to `part03.md`).
3. Use Tier 2 helpers for the reading, read-only, one per input group. Each returns a list of its items with the research's verdict and the place that settles it (file and section). The helpers write nothing in the repository; the lead checks a sample against the files and writes alone.
4. Write `spec\COLLEGE_REQUIREMENTS.md`, in parts under 55 KB. For every CR, CF and DY item: its ID, one line, the verdict (in 1.0, LATER, OPTIONAL, or NOT BUILT with why), the research that settles it, the session that builds it, and the test that will prove it. Then every standing rule with its college form and where it is built; the gaps; and the open questions Q-1000 to Q-1045 with their status. The OPTIONAL and LATER items must not delay a test build.
5. Prove the count: a small test (for example `game\tests\test_c15_requirements.py`) fails when an ID of college-02, college-04 or college-06 is missing from the requirements or is there twice.
6. Records: new decisions from D-1053; the C1.5 status line in college-07; the sweep of Q-1000 to Q-1045 (new questions in `spec\OPEN_QUESTIONS.part06.md`). A question a player can answer is asked on GitHub only once the game has testers, as before (rule 0.41).
7. Commit after each working step, push, and check the remote tip each time.
8. Lessons go into the master `C:\Users\joshk\OneDrive\dev\fixesforgames.part19.md` (3 KB). Then run `sync_playbooks.py --check --skip nfl4` and the sync.
9. Write the new paragraph at the top of `PROJECT_STATE.md` (under "How to run things"), the line in `SESSION_LOG.md`, and this file whole for C1.6 (the audit and the freeze, by a fresh reviewer: Tier 3, effort high).

After it: C1.6, the audit and the freeze, by a reviewer who did not write C1.5.

## Model and effort for C1.5

- Model: Tier 3 (Claude Code: Opus 5.5), with Tier 2 helpers (Sonnet 5.5) for the reading. Reason: each verdict is a judgment of scope for version 1.0, and a silent mistake flows into the frozen requirements and every later session (college-07 gives Tier 3).
- Effort: high. Reason: many sources disagree with the plan's summaries, and the merge must say which wins, item by item.
- Escalate: if two inputs contradict each other and the rule files do not settle it, record both and the default in a D entry rather than guessing.

Set the model and the effort in the agent's own controls (Claude Code: the app's model menu and effort control; Codex: `/model` and `model_reasoning_effort`). Start a fresh session (Claude Code: `/clear` or a new session; Codex: `/new`), so the entry files load again.

## Warnings for any session

1. The NFL game lives in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4` and in https://github.com/joshknnd1982/nfl-football-4-audio-game. A college session NEVER writes to either (rule 0.43 (3)). Read-only comparisons are allowed; redirect the NFL game's data folder to a scratch folder first, as B-T173 says. Never touch the installed NFL Football 4 or `%APPDATA%\Kitchensinc Revival\NFL Football 4`.
2. Remotes: `origin` is the college repository. `nfl-upstream` is the NFL game, with the push address `DISABLED_never_push_to_the_NFL_game` and no tags. Push only to `origin`, and never force.
3. The rule files sync with `C:\Users\joshk\OneDrive\dev\games\tools\sync_playbooks.py` WITH `--skip nfl4`. Run `--check --skip nfl4` first; it must say nfl4 is skipped.
4. Tests pin the words of `README.md`, `CHANGELOG.md`, `PLAYTEST_LIST.md`, `SOUNDS_NOTICE.txt`, `.github\ISSUE_TEMPLATE\bug_report.md` and `release\installer_info.txt` (`game\tests\test_p11_readme.py`, `test_changelog.py`). Change such a text and its test in the same commit.
5. Run suites one at a time: two at once, or a soak beside a suite, give timing failures. Expect 7,213 passed and 11 skipped before C1.4's new test (now 4 more); a higher skip count means a lost gitignored `work\` file (Q-1040).
6. No suite may write into a real player folder (`conftest.py`, D-1025).
7. Use absolute paths in tool calls, because the shell's working folder changes after a `cd`. Write edit scripts and commit messages with the file-writing tool. Every markdown file is LF.
8. An empty folder `nfl4\game` may still be held open by some program (B-T165). It holds no file and Git does not see it. Try rmdir once; if it is still held, leave it. Never stop a process you did not start.
9. Copyright and privacy in research:
   - No long quotation of any page: facts, numbers and addresses in plain words.
   - Working material stays in the gitignored `work\`, and no person's private data goes in the repository.
   - A commercial game's features and plays are concepts; its names, texts, numbers, ratings and art are never copied.
   - A real broadcast's audio and transcript are never committed, shipped or quoted (rule 0.33); the college transcripts are in `work\radio\`.
10. Before ANY page or file of a site is saved, read its robots file and terms and record the verdict (D-1047, B-T191, B-T192). Where they bar copying or automated reading, license viewing only, reserve all rights, or shut out AI crawlers, read the site as a person in the built-in browser and keep notes only. Never call a site's hidden endpoints from inside a page (B-T181, B-T189). Read long pages in slices of about 30,000 characters (B-T190). EA's pages are never fetched by a script (D-1042).
11. A packaged desktop app may redirect the agent's writes to `%LOCALAPPDATA%` into its own folder (B-T194): make and delete such a working folder from the same session.

## Prompt for the next session (C1.5; paste it as the first message; it works in any agent)

```
Follow AGENTS.md and the rule parts it names (an agent that did not load AGENTS.part01.md, AGENTS.part02.md and AGENTS.part03.md reads them in full first; rules 0.41, 0.43 and 0.44 matter most here). Game: collegefootball. Folder: C:\Users\joshk\OneDrive\dev\games\collegefootball (the game folder and the top of the Git repository; the program is in game\). First read NEXT_PROMPT.md, PROJECT_STATE.md (its first section "How to run things" has every command), college.md and college-00-master-plan.md in that folder in full, then the entry "C1.5", the section "What every session does" and the section "The review of 2026-12-10" in college-07-phases-and-sessions.md, spec\OPEN_QUESTIONS.part06.md, decisions D-1041 to D-1052 in spec\DECISIONS.part17.md, and fixesforgames section A and entries B-T189 to B-T196. Run phase CP1, session C1.5: the requirements. Before anything else run git status and git remote -v: origin must be joshknnd1982/collegeFootball and nfl-upstream must have the push address DISABLED_never_push_to_the_NFL_game; never push to nfl-upstream, never fetch its tags, never write to C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4 or to the NFL repository, and never touch the installed NFL Football 4 or its files in %APPDATA%\Kitchensinc Revival\NFL Football 4. Read the new comments on the college repository's issues (rule 0.41). Then do the steps under "What the next session does" in NEXT_PROMPT.md, in order: merge college-02 to college-06, the research files and the standing rules 0.10 to 0.44 into spec\COLLEGE_REQUIREMENTS.md (parts under 55 KB), every CR, CF and DY item with its verdict, the research that settles it, the session that builds it and its test, with a small test that fails when an item is missing or there twice. Use Tier 2 helpers only to read, never to write in the repository; check a sample of their lists against the files yourself. Build no installer and change no program code. Commit after each working step and push every commit to origin, checking the remote tip; after each prompt, session and phase all changes are on GitHub in the college repository. Write the lessons into the master fixesforgames and run games\tools\sync_playbooks.py with --skip nfl4 (check first). Use absolute paths; write edit scripts and commit messages with your file-writing tool. Say what was and was not run. Rewrite NEXT_PROMPT.md whole after every prompt you complete (rule 0.44). Do only this session, then rewrite NEXT_PROMPT.md whole for C1.6 with its model and effort, and give me the next session block.
```
