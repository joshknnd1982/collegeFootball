# NEXT_PROMPT: College Football (collegefootball)

- Updated: 2026-12-10, end of session C0.3 (the baseline, measured). Finished. Phase CP0 is done. Next: phase CP1, session C1.1 (the rulebook).
- Game: College Football, folder `C:\Users\joshk\OneDrive\dev\games\collegefootball` (the game folder and the top of the Git repository; the program is in `game\`). Public repository https://github.com/joshknnd1982/collegeFootball (remote `origin`).
- The owner's order, given in C0.3: after each prompt, session and phase, ALL changes are uploaded to his GitHub in this repository (rule 0.35, r10). Push every commit to `origin`, check that the remote tip equals the local commit, and say so in the report. Never `nfl-upstream`.

How to read this file: written for any AI coding agent; "the agent" is whichever runs the session. Rewritten whole after every completed prompt, phase and session (rule 0.44). Models by tier (AGENTS.part02.md 3.4): Tier 2 Claude Code Sonnet 5.5, Tier 3 Opus 5.5.

## Where we are

CP0 (bootstrap) is finished: the game has its own name and folders (C0.2) and a measured baseline (C0.3). The program is still NFL Football 4 in College Football's name: it plays NFL rules, with NFL teams and rosters (D-1021). Nothing a player hears has changed since C0.2. The first college change is in CP3. CP1 and CP2 are research and design; they write spec files and no program code.

## This session (2026-12-10, C0.3, Claude Code on Sonnet 5.5, effort medium)

- DONE: the baseline, `spec\COLLEGE_BASELINE_C03.md` (read it first when a later session needs a number). The 34 soak, calibration and fingerprint scripts are in `game\tools\soaks\` with a README (what each does, how its run went, why some are stale); `game\tools\soaks\baseline\draw_fingerprint_c03.json` is the draw baseline; the two generators `make_help_texts_s74a.py` and `make_game_plan_sx8e.py` are in `game\tools\` and their tests read them there; the NFL inventory, `game\tools\college_nfl_inventory.py` and `spec\COLLEGE_NFL_INVENTORY.tsv` (5,725 rows), with the guard test `game\tests\test_college_no_nfl_words.py` (`ENABLED_AREAS` empty: a conversion session adds the area it converts); the timing scripts `measure_game_time.py` and `measure_week_time.py`.
- MEASURED: both suites after the changes 7,213 passed, 11 skipped (64-bit 9 min 04 s, 32-bit 12 min 48 s); a whole game 0.2 s of computer time, 56.7 minutes to hear at about 180 words a minute and 42.8 at about 300, plus 319 key waits (21 minutes at 4 s each); a Franchise week's league work 45 ms; a 16-week season on the rig 6.1 s; a saved league 24.4 ms and 137,909 bytes.
- RECORDED (Q-1032): the NFL base has no second human player (the player is always side 1; 35 comparisons in 15 files, nine engine step methods ask him), no computer-against-computer outside the test rigs (the Franchise's other games are a score table with no plays), no box score (the original's ten team statistics only; a spoken drive summary in the radio crew), and no check for a new version (the seam is `data\web.py`).
- FOUND: six seeded calibrations FAIL at 200 games and the Franchise league scripts stop with errors, identically on the NFL game's own code (compared read-only; the NFL repository stayed clean), so they are inherited, not conversion faults; not repaired (D-1026). The suite's 11 skips are by design (4 of `test_nx_pending_save.py`, 7 of `test_stress_s83_files.py`), not lost `work\` files.
- Commits, each pushed to `origin` and the remote tip checked equal to the local commit: abfb018 (the soaks, the generators, the fingerprint baseline), cc9fc03 (the inventory, the guard test, the soaks README), 833bd98 (the baseline file, the records, the state files and the first version of this file); the commit of this edit follows it.
- NOT RUN: no installer, no build, no `verify_installer.py`, no `make_portable.py` ("build no installer"); `design_bands_sx8p.py`; the stale league scripts; nobody listened to the game.
- Lessons: B-T173 to B-T176 in the master `fixesforgames.part18.md`, synced with `--skip nfl4` (nfl4's copies stay older on purpose).
- Open questions: Q-1032 answered; Q-1031, Q-1024 and Q-1040 partly answered (the later sessions named in each finish them); no question is asked on GitHub (the repository has no issues). The sweep of Q-1000 to Q-1041 found no other item the records settle today: Q-1007, Q-1003, Q-1004 and Q-1009 are C1.1's.

Decisions made automatically this session (each can be overturned in a sentence):
- D-1026: the 34 soak scripts are kept and converted; the draft, market, trade and cap scripts stay in the NFL folder; the league-economy scripts that no longer run are not repaired.
- D-1027: the baseline is the suites at the start and at the end of C0.3 plus the fingerprint file.
- D-1028: the two generator scripts live in `game\tools\`; a tracked tool writes its reports into the gitignored `work\soaks\`.
- D-1029: the NFL inventory is a script and a table; the guard test starts switched off and is enabled area by area.
- D-1030: the cost of a game is measured on the test rig (computer time and listening time); the target is C2.4a's.

## Owner-needed (one at a time; the recommended answer first)

1. Nothing is needed to start C1.1.
2. Before session C4.2 (gate G1, Q-1000): real college players' names in the public repository. Recommended: yes, as your rules 0.19, 0.32 and r13 say, with the four safeguards (the players in a separate data file, a made-up-rosters option, removal on request, facts only).
3. Optional, in session C1.2 (Q-1001): a free API key for CollegeFootballData.
4. Optional, at the first listening (G3, Q-1041): braille display output. Recommended: no for version 1.0.
5. When you like: restart the PC once (frees the empty `nfl4\game` folder) and empty the Windows Recycle Bin.

## What the next session does

CP1, session C1.1: the rulebook (college-07, entry C1.1 and its "C1.1 also" line; college-02 is the list to confirm). In short:
1. Read the 2026 NCAA football rules book as text, whole, and the 2026 rule changes, from the copies in `work\rulebooks\` (the NCAA book `ncaa_football_rules_2026.pdf`, the NFL book `nfl_rules_2026.pdf`; working material, gitignored, never committed): convert each to text in `work\` first and read the text, never a tool's summary of a page (lesson B-P171). The addresses are in college-02 "Sources and tags".
2. Confirm or correct every CR item of college-02 against the book, rule by rule; tag each fact SRC-OFFICIAL, SRC-SECONDARY, UNVERIFIED or INFERRED with the rule number and the date.
3. Build `spec\college_fouls.tsv`: every foul with its yards, its spot of enforcement, its down effect, automatic first down and ejection.
4. Settle the INFERRED items (Q-1004), the NFL-side unknowns (Q-1007: what the NFL engine does today for the momentum exception, the fair-catch kick and blocked-kick advances: read `game\src\cfb\game\` and `extras\`), the enforcement spot of CR-75 (Q-1009), and whether the NAIA and the junior colleges play by the NCAA book (Q-1003).
5. Write `spec\COLLEGE_RULES_RESEARCH.md` in parts under 55 KB, every fact tagged. Quote no long passage of the book (copyright: numbers, rules in the agent's own words, the rule's address); the book itself stays in `work\`.
6. Use Tier 2 research helpers by rule number (rules 1 to 3, 4 to 6, 7 to 8, 9 to 10, 12), each told which rule numbers, which files to write into `work\` and the tags to use; check their findings against the book yourself before they enter the spec (a helper's summary is not evidence).
7. Every commit pushed and checked; lessons into the master `fixesforgames` (part18, next B-T177) then `sync_playbooks.py --skip nfl4` (check first); sweep Q-1000 to Q-1041; `PROJECT_STATE.md`, `SESSION_LOG.md` and this file rewritten whole for C1.2, and this file again after every completed prompt (rule 0.44).
After it: C1.2 (teams and the season's rules; Tier 2, effort high).

## Model and effort for C1.1

- Model: Tier 3 (Claude Code: Opus 5.5). Reason: a wrong rule here flows into every rules session of CP3 (college-07).
- Effort: high. Reason: the work is judgment on a long text, and the helpers do the reading by rule number. Raise to extra only if two helpers disagree on a rule and the book is unclear.
- Escalate one step if the same check fails twice (AGENTS.part02.md 3.4.3).
Set the model and the effort in the agent's own controls (Claude Code: the app's model menu and effort control; Codex: `/model` and `model_reasoning_effort`). Start a fresh session (Claude Code: `/clear` or a new session; Codex: `/new`); the entry files load again.

## Warnings for any session

1. The NFL game lives in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4` and in https://github.com/joshknnd1982/nfl-football-4-audio-game. A college session NEVER writes to either (rule 0.43 (3)); read-only comparisons are allowed (redirect the NFL game's data folder to a scratch folder first, as B-T173 says). Never touch the installed NFL Football 4 or `%APPDATA%\Kitchensinc Revival\NFL Football 4`.
2. Remotes: `origin` is the college repository; `nfl-upstream` is the NFL game, push address `DISABLED_never_push_to_the_NFL_game`, no tags. Push only to `origin`, never force.
3. The rule files sync with `C:\Users\joshk\OneDrive\dev\games\tools\sync_playbooks.py` WITH `--skip nfl4`, `--check --skip nfl4` first (it must say nfl4 is skipped).
4. Tests pin the words of `README.md`, `CHANGELOG.md`, `PLAYTEST_LIST.md`, `SOUNDS_NOTICE.txt`, `.github\ISSUE_TEMPLATE\bug_report.md` and `release\installer_info.txt` (`game\tests\test_p11_readme.py`, `test_changelog.py`). Change such a text and its test in the same commit.
5. Run suites one at a time (two at once, or a soak beside a suite, give timing failures). Expect 7,213 passed, 11 skipped (a higher skip count means a lost gitignored `work\` file, Q-1040). The soaks and the timing scripts are run one at a time too, from `game\`, as `game\tools\soaks\README.md` says.
6. No suite may write into a real player folder (`conftest.py`, D-1025).
7. Use absolute paths in tool calls: the shell's working folder changes after a `cd`. Write edit scripts and commit messages with the file-writing tool.
8. An empty folder `nfl4\game` may still be held open by some program (B-T165). It holds no file and Git does not see it. Try rmdir once; if it is still held, leave it. Never stop a process you did not start.

## Prompt for the next session (C1.1; paste it as the first message; it works in any agent)

```
Follow AGENTS.md and the rule parts it names (an agent that did not load AGENTS.part01.md, AGENTS.part02.md and AGENTS.part03.md reads them in full first; rules 0.43 and 0.44 are this game's). Game: collegefootball. Folder: C:\Users\joshk\OneDrive\dev\games\collegefootball (the game folder and the top of the Git repository; the program is in game\). First read NEXT_PROMPT.md, PROJECT_STATE.md (its first section "How to run things" has every command), college.md and college-00-master-plan.md in that folder in full, then college-02-rules-ncaa-vs-nfl.md in full, the entry "C1.1" and its "C1.1 also" line with the section "What every session does" in college-07-phases-and-sessions.md, Q-1003, Q-1004, Q-1007 and Q-1009 in spec\OPEN_QUESTIONS.part05.md, spec\COLLEGE_BASELINE_C03.md, and fixesforgames section A. Run phase CP1, session C1.1: the rulebook. Before anything else run git status and git remote -v: origin must be joshknnd1982/collegeFootball and nfl-upstream must have the push address DISABLED_never_push_to_the_NFL_game; never push to nfl-upstream, never fetch its tags, never write to C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4 or to the NFL repository, and never touch the installed NFL Football 4 or its files in %APPDATA%\Kitchensinc Revival\NFL Football 4. Then do the steps under "What the next session does" in NEXT_PROMPT.md, in order. The rulebooks are in work\rulebooks\ (gitignored, never committed): turn each into text in work\ and read the text. Use Tier 2 research helpers by rule number and check their findings against the book yourself. Write spec\COLLEGE_RULES_RESEARCH.md in parts under 55 KB and spec\college_fouls.tsv, every fact tagged. Build no installer and change no program code. Commit after each working step and push every commit to origin, checking the remote tip; after each prompt, session and phase all changes are on GitHub in the college repository. Write the lessons into the master fixesforgames and run games\tools\sync_playbooks.py with --skip nfl4 (check first). Use absolute paths; write edit scripts and commit messages with your file-writing tool. Say what was and was not run. Rewrite NEXT_PROMPT.md whole after every prompt you complete (rule 0.44). Do only this session, then rewrite NEXT_PROMPT.md whole for C1.2 with its model and effort, and give me the next session block.
```
