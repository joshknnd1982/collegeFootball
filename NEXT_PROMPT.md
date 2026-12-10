# NEXT_PROMPT: College Football (collegefootball)

- Updated: 2026-12-10 11:50 (US Eastern), at the end of session C0.2.
- Game: College Football, folder `C:\Users\joshk\OneDrive\dev\games\collegefootball`.
- Phase and session: CP0, session C0.2 (the game's own name) is FINISHED. Next: C0.3, the baseline measured.

How to read this file: it is written for any AI coding agent (Claude Code, OpenAI Codex or another); "the agent" is whichever one runs the session. It is rewritten whole after every completed prompt, phase and session (rule 0.44). Models are named by tier (AGENTS.part02.md 3.4): Tier 1 cheapest and fastest, Tier 2 everyday, Tier 3 strong, Tier 4 top. Claude Code today: Tier 1 Haiku 5.5, Tier 2 Sonnet 5.5, Tier 3 Opus 5.5, Tier 4 Fable 5.2. Codex: the Codex section of `C:\Users\joshk\OneDrive\dev\games\tools\MODEL_GUIDE.md`.

## Where we are

- The game: College Football by Josh Kennedy, an audio game for blind players, made from NFL Football 4 version 1.1.0 (Python 3.14). The folder above is the game folder and the top of the Git repository; the program is in `game\`, the spec in `spec\`, the installer script in `release\`.
- Since C0.2 the program has its own name: College Football 0.1.0, package `cfb` (`game\src\cfb`), `cfb.exe`, its own welcome, exit sentence, per-user folder `%APPDATA%\Kitchensinc Revival\College Football`, installer AppId, build folders and test environments (`cfb-64`, `cfb-32`). Apart from its name it still plays as NFL Football 4: no college code exists yet.
- The public repository: https://github.com/joshknnd1982/collegeFootball (remote `origin`; `master` tracks `origin/master`). Every commit is pushed there (rule 0.35).
- The plan: `college.md` (the owner's rules r1 to r14; edited only at his word), `college-00-master-plan.md` (START HERE), `college-01` to `college-08`; the sessions are in `college-07-phases-and-sessions.md`.
- Decisions: `spec\DECISIONS.part16.md` (D-1000 onward; D-1025 the newest). Questions: `spec\OPEN_QUESTIONS.part05.md` (Q-1000 onward; Q-1041 the newest; a new one is Q-1042).
- State files: this file, `PROJECT_STATE.md` (its first section, "How to run things", has every command with the new names), `SESSION_LOG.md`, `PLAYTEST_LIST.md`. The NFL game's own state files and changelog are a record in `nfl-baseline\` (never edited).

## Warnings for any session

1. The NFL game lives in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4` and in https://github.com/joshknnd1982/nfl-football-4-audio-game. A college session NEVER writes to either (rule 0.43 (3)); read-only comparisons are allowed. Never touch the installed NFL Football 4 or `%APPDATA%\Kitchensinc Revival\NFL Football 4`.
2. Remotes: `origin` is the college repository; `nfl-upstream` is the NFL game, push address `DISABLED_never_push_to_the_NFL_game`, no tags. Never give it a push address, never fetch its tags, never push to it. Push only to `origin`, never force.
3. The rule files sync with `C:\Users\joshk\OneDrive\dev\games\tools\sync_playbooks.py` WITH `--skip nfl4`, and `--check --skip nfl4` first (it must say nfl4 is skipped). nfl4's own copies are older than the master on purpose.
4. Tests pin the words of `README.md`, `CHANGELOG.md`, `PLAYTEST_LIST.md`, `SOUNDS_NOTICE.txt`, `.github\ISSUE_TEMPLATE\bug_report.md` and `release\installer_info.txt` (`game\tests\test_p11_readme.py`, `test_changelog.py`). Change such a text and its test in the same commit.
5. Tests read some gitignored files of `work\` and SKIP in silence when one is missing: the suites must keep saying 11 skipped (Q-1040).
6. The NFL game's working scripts in `work\` still import `nfl4` and assume the NFL folder (except the two generators C0.2 changed). Read a script before running it.
7. No suite may write into a real player folder: `game\tests\conftest.py` points `CFB_DATA_DIR` at a temporary folder (D-1025). Keep it.
8. An empty folder `nfl4\game` is still held open by some program (B-T165). It holds no file and Git does not see it. Try rmdir once; if it is still held, leave it. Never stop a process you did not start.

## This session (2026-12-10, C0.2, Claude Code on Opus 5.5)

- DONE: the rename by script (448 files) to College Football 0.1.0, package `cfb`, with a NEW installer AppId `{0DA46BC1-1AA2-48D3-9A10-EA3E87DCA28D}`; the pinned texts with their tests; the CHANGELOG item "The game's own name, version 0.1.0, and a folder of its own" under Unreleased with How to test; the environments `cfb-64` and `cfb-32`; the test guard (D-1025); "How to run things" at the top of `PROJECT_STATE.md`.
- The owner's new rule, given during this session: "[the agent] must always record where we are and the next prompt in markdown file after each completed prompt, phase and session". Rule 0.44 in the master rule files, synced with `--skip nfl4`; this file was renamed from `NEXT_PROMPT.txt` (D-1020).
- Commits, each pushed and the remote tip checked: f86e6b4 (the rename), 661a2dc (rule 0.44, lessons, plan files), then the state commit.
- RUN: 64-bit suite 7,207 passed, 11 skipped, 0 failed (8 min 55 s); 32-bit 7,206 passed, 11 skipped, 1 failed (12 min 51 s), the timing test `test_a_normal_start_says_the_title_and_closes_cleanly`, which passed alone twice (20 of 20); `tests\test_real_engines.py` alone 12 passed; `release_notes.py --check 0.1.0` PASS; the build of both bits; `exe_smoke.py` 23 PASS on each bit with SAPI and with JAWS absent, the new welcome spoken; `bundled_dll_check.py` both bits; each built program, started with an empty AppData, wrote only into `Kitchensinc Revival\College Football` (plus an empty folder an installed third-party voice makes); the real `%APPDATA%\Kitchensinc Revival` identical at the start and the end of the session.
- NOT RUN: no installer (rule 0.37 would publish it), `verify_installer.py`, `make_portable.py`; the audio tests and the random-bytes test alone; nobody listened to the game.
- FOUND: the NFL game's `logs\nfl4-state.txt` (46 bytes) carries 10:31 today, written by C0.1b's test suite before this session began. C0.2's guard stops that for this game (B-T172); nfl4's own tests have the same gap, for nfl4's next session to fix by hand.
- Lessons: B-T170 (rule 0.44), B-T171 (renaming a package by script), B-T172 (no test writes a real player folder), in the master `fixesforgames.part18.md`, synced.
- Open questions: Q-1038 answered (the build and smoke tools work after the rename); Q-1040 notes the two changed work generators; the others unchanged. No question on GitHub: the repository has no issues.

Decisions made automatically this session (each can be overturned in a sentence):
- D-1020: the handoff file is `NEXT_PROMPT.md`, rewritten after every completed prompt (amends D-1016, CD-17).
- D-1021: what the rename covers, and what it leaves (the N. F. L. content the player hears, history notes in comments) for later sessions.
- D-1022: the in-game roster and calendar downloads read this repository, never the NFL game's.
- D-1023: `verify_installer.py`'s "older version" is 0.0.1.
- D-1024: College Football imports nothing of NFL Football 4's settings or saves.
- D-1025: the test suite never writes into a real per-user folder.

## Owner-needed (one at a time; the recommended answer first)

1. Nothing is needed to start C0.3.
2. Before session C4.2 (gate G1, Q-1000): real college players' names in the public repository. Recommended: yes, as your rules 0.19, 0.32 and r13 say, with the four safeguards (the players in a separate data file, a made-up-rosters option, removal on request, facts only).
3. Optional, in session C1.2 (Q-1001): a free API key for CollegeFootballData.
4. Optional, at the first listening (G3, Q-1041): braille display output. Recommended: no for version 1.0.
5. When you like: restart the PC once (frees the empty `nfl4\game` folder) and empty the Windows Recycle Bin.

## What the next session does

CP0, session C0.3: the baseline, measured (college-07, entry C0.3 and its "C0.3 also" line). In short:
1. Record the suites' counts and times (the C0.2 numbers above are the start) and run the stand-alone tests the full suite leaves out (`test_audio_disk.py` with `test_audio_library.py`, `test_real_engines.py`, the random-bytes test), each alone.
2. Copy the soak, calibration and fingerprint scripts the college game will need from `work\` into a tracked `game\tools\soaks\` with a README (rule r9: they were never in a repository), changed from `nfl4` to `cfb` and to this folder, each run once; move the two generator scripts `work\make_help_texts_s74a.py` and `work\make_game_plan_sx8e.py` into `game\tools\` (Q-1040) and point the tests that read them there, so a fresh clone skips fewer tests.
3. Write the script that lists every NFL-specific place into `spec\COLLEGE_NFL_INVENTORY.tsv` (file, line, kind: word, number, rule, data) and a test that will later fail on any NFL word left in a spoken text, switched off for now and on per area as each area is converted.
4. Measure what one simulated game, one saved league and one week cost in time today (the baseline for C2.5), and the minutes a whole game takes to hear (CF-94, Q-1031).
5. Record what the NFL base already has of two players at one keyboard, computer against computer, a box score and a version check (CF-91, CF-92, CF-97, CF-112; Q-1032).
6. Every commit pushed and checked; lessons into the master `fixesforgames` (part18), then `sync_playbooks.py --skip nfl4` (check first); sweep Q-1000 to Q-1041; `PROJECT_STATE.md`, `SESSION_LOG.md` and this file rewritten whole for C1.1, and this file again after every completed prompt (rule 0.44).
After it: CP1, the research, starting with C1.1 (the rulebook; Tier 3, effort high).

## Model and effort for C0.3

- Model: Tier 2 (Claude Code: Sonnet 5.5). Reason: measuring and moving scripts is routine work with clear checks.
- Effort: medium. Reason: nothing public changes and the suites catch a slip; raise it to high only if the inventory script's kinds turn out hard to tell apart.
- Escalate one step if the same check fails twice (AGENTS.part02.md 3.4.3).
Set the model and the effort in the agent's own controls (Claude Code: the app's model menu and effort control; Codex: `/model` and `model_reasoning_effort`). Start a fresh session (Claude Code: `/clear` or a new session; Codex: `/new`); the entry files load again.

## Prompt for the next session (C0.3; paste it as the first message; it works in any agent)

```
Follow AGENTS.md and the rule parts it names (an agent that did not load AGENTS.part01.md, AGENTS.part02.md and AGENTS.part03.md reads them in full first; rules 0.43 and 0.44 are this game's). Game: collegefootball. Folder: C:\Users\joshk\OneDrive\dev\games\collegefootball (the game folder and the top of the Git repository; the program is in game\). First read NEXT_PROMPT.md, PROJECT_STATE.md (its first section "How to run things" has every command), college.md and college-00-master-plan.md in that folder in full, then the entry "C0.3" and its "C0.3 also" line with the section "What every session does" in college-07-phases-and-sessions.md, Q-1031, Q-1032 and Q-1040 in spec\OPEN_QUESTIONS.part05.md, and fixesforgames section A. Run phase CP0, session C0.3: the baseline, measured. Before anything else run git status and git remote -v: origin must be joshknnd1982/collegeFootball and nfl-upstream must have the push address DISABLED_never_push_to_the_NFL_game; never push to nfl-upstream, never fetch its tags, never write to C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4 or to the NFL repository, and never touch the installed NFL Football 4 or its files in %APPDATA%\Kitchensinc Revival\NFL Football 4. Then do the six steps under "What the next session does" in NEXT_PROMPT.md, in order. Run every suite one at a time in the background with the cfb-64 and cfb-32 environments. Build no installer. Commit after each working step and push every commit to origin, checking the remote tip. Write the lessons into the master fixesforgames and run games\tools\sync_playbooks.py with --skip nfl4 (check first). Use absolute paths; write edit scripts and commit messages with your file-writing tool. Say what was and was not run. Rewrite NEXT_PROMPT.md whole after every prompt you complete (rule 0.44). Do only this session, then rewrite NEXT_PROMPT.md whole for C1.1 with its model and effort, and give me the next session block.
```
