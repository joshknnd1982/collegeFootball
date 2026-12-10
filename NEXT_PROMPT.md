# NEXT_PROMPT: College Football (collegefootball)

- Updated: 2026-12-10, in the MIDDLE of session C0.3 (the baseline, measured). Not finished: see "Done so far" and "Still to do".
- Game: College Football, folder `C:\Users\joshk\OneDrive\dev\games\collegefootball`. Public repository https://github.com/joshknnd1982/collegeFootball (remote `origin`).
- The owner's order, given during this session: after each prompt, session and phase, ALL changes are uploaded to his GitHub in this repository (rule 0.35, r10). Push every commit to `origin`, check the remote tip equals the local commit, and say so in the report. Never `nfl-upstream`.

How to read this file: written for any AI coding agent; "the agent" is whichever runs the session. Rewritten whole after every completed prompt, phase and session (rule 0.44). Models by tier (AGENTS.part02.md 3.4): Tier 2 Claude Code Sonnet 5.5, Tier 3 Opus 5.5.

## Done so far in C0.3 (2026-12-10)

- Remotes checked first: `origin` = joshknnd1982/collegeFootball, `nfl-upstream` push address `DISABLED_never_push_to_the_NFL_game`. The repository has no issues (no questions to read).
- Step 1, baseline (MEASURED, 64-bit, cfb-64): the whole suite 7,207 passed, 11 skipped, 0 failed, 1 warning (the deliberate worker-thread test), 586 s (9 min 46 s). Stand-alone, each alone: `test_audio_disk.py` + `test_audio_library.py` 27 passed (2.5 s) in both bits; `test_real_engines.py` 12 passed (31 s) in both bits; the random-bytes test 3 passed (17 s 64-bit, 12 s 32-bit). The 32-bit whole suite is run at the end of the session, after the changes (C0.2's 32-bit numbers: 7,206 passed, 1 timing failure that passes alone, 12 min 51 s).
- Step 2, started: the converted soak, calibration and fingerprint scripts are in `game\tools\soaks\` (34 files; CLONE found from the script's own place, reports into `work\soaks\`); `make_help_texts_s74a.py` and `make_game_plan_sx8e.py` moved into `game\tools\` and the tests `test_fr_todo.py` and `test_prompt_texts.py` read them there (50 passed). The draw fingerprint baseline is `game\tools\soaks\baseline\draw_fingerprint_c03.json` (equal in 64-bit and in 32-bit with no hash seed, and with the no-rest variant).
- NOT yet run: the other converted scripts (each must be run once), the soaks README, the inventory script and its test, the measuring of a game, a saved league and a week, the step-5 record, the lessons, the sync, the final suites in both bits.

## Still to do (the six steps of the C0.3 prompt)

1. Done for 64-bit; the final 32-bit and 64-bit suites after all changes (64-bit with `-rs` to name the 11 skips).
2. Run each converted script once with small settings; write `game\tools\soaks\README.md` (what each does, arguments, the time of its run, what was left in the NFL folder on purpose: the draft, market, trades and cap scripts).
3. `game\tools\college_nfl_inventory.py`, `spec\COLLEGE_NFL_INVENTORY.tsv`, `game\tests\test_college_no_nfl_words.py` (guard switched off per area; drafts exist in the session's scratch folder, to be rewritten if lost).
4. Measure: one game (fast and by ear, `soaks\measure_game_time.py`), one saved league write (`time_save_sx8d.py`), one league-season and week on paper (`simulate_franchise_sx8f.py fast`). Answers Q-1031.
5. Record what the NFL base has: two players at one keyboard (none; the engine's player is side 1 and `SimEngine` in `tests\nflrig.py` overrides about nine methods to make side 1 the computer), computer against computer (only the test rig), a box score (only the original's ten team statistics), a version check (none; About says the version; `data\web.py` is the seam). Answers Q-1032.
6. Lessons into the master `fixesforgames.part18.md`, then `sync_playbooks.py --check --skip nfl4` and the real run; sweep Q-1000 to Q-1041; state files; this file rewritten whole for C1.1; push, check the remote tip.

## Warnings for any session

1. The NFL game lives in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4` and its own repository; a college session never writes to either. Read-only comparisons are allowed. Never touch the installed NFL Football 4 or `%APPDATA%\Kitchensinc Revival\NFL Football 4`.
2. Rule files sync with `C:\Users\joshk\OneDrive\dev\games\tools\sync_playbooks.py` WITH `--skip nfl4`, `--check` first.
3. Run suites one at a time (two at once, or the soaks beside a suite, give timing failures). Expect 7,207 passed, 11 skipped (more skips means a lost gitignored `work\` file, Q-1040).
4. No suite may write into a real player folder (`conftest.py`, D-1025).
5. Use absolute paths in tool calls: the shell's working folder changes after a `cd`.

## Prompt for the next step (works in a blank session in any agent)

```
Follow AGENTS.md and the rule parts it names (rules 0.43 and 0.44 are this game's). Game: collegefootball. Folder: C:\Users\joshk\OneDrive\dev\games\collegefootball. Read NEXT_PROMPT.md and PROJECT_STATE.md first. Session C0.3 is in the middle: continue at "Still to do" in NEXT_PROMPT.md (run git status and git remote -v first; origin must be joshknnd1982/collegeFootball; never push to nfl-upstream). Commit after each working step and push every commit to origin, checking the remote tip. Rewrite NEXT_PROMPT.md whole after every prompt you complete (rule 0.44). Do only this session, then rewrite NEXT_PROMPT.md whole for C1.1 with its model and effort.
```
