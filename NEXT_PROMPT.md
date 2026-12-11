# NEXT_PROMPT: College Football (collegefootball)

- Updated: 2026-12-11 10:45, after session C1.5 (the requirements). Finished. Next: phase CP1, session C1.6, the audit and the freeze.
- Game: College Football. Its folder is `C:\Users\joshk\OneDrive\dev\games\collegefootball`, the game folder and the top of the Git repository; the program is in `game\`. Public repository: https://github.com/joshknnd1982/collegeFootball (remote `origin`).
- The owner's order, given in C0.3: after each prompt, session and phase, ALL changes go up to his GitHub, in this repository (rule 0.35, r10). Push every commit to `origin`, check that the remote tip equals the local commit, and say so in the report. Never push to `nfl-upstream`.

How to read this file. It is written for any AI coding agent; "the agent" is whichever one runs the session. It is rewritten whole after every completed prompt, phase and session (rule 0.44). Models by tier (AGENTS.part02.md 3.4): Tier 2 is Claude Code's Sonnet 5.5, Tier 3 is Opus 5.5.

## Where we are

- CP0, the bootstrap, is finished.
- CP1, the research, has six sessions done: the rules (C1.1), the teams and the season's rules (C1.2), the model game's features (C1.3a), college plays (C1.3b), the radio study (C1.4) and the requirements (C1.5). C1.6 (the audit and the freeze) closes CP1.
- The program is still NFL Football 4 under College Football's name. It plays NFL rules, with NFL teams and rosters (D-1021). Nothing a player hears has changed since C0.2.
- CP1 and CP2 are research and design: they write spec files and no program code. The first college change comes in CP3.

## Session C1.5 (2026-12-11, Claude Code on Opus 5.5, four Tier 2 helpers that only read)

- DONE: `spec\COLLEGE_REQUIREMENTS.part01.md` to `part05.md`, the requirements, marked DRAFT for C1.6, and their test `game\tests\test_c15_requirements.py`.
  - Part 1: what the file is, how an item reads, the test builds, the owner's rules r1 to r14 and every standing rule 0.10 to 0.44 in its college form, each with where it is built.
  - Part 2: the rules (CR). Parts 3 and 4: the features (CF). Part 5: the Dynasty (DY), the gaps, the questions Q-1000 to Q-1046 and the counts.
  - Each item: its ID, one line, its verdict (IN 1.0, OPTIONAL, LATER or NOT BUILT, with the reason for every one but IN 1.0), the research that settles it, the design session, the build sessions, the first test build that carries it, and its test.
- THE COUNTS: 308 items: 282 IN 1.0, 4 OPTIONAL, 8 LATER, 14 NOT BUILT.
  - OPTIONAL (off by default, your ear decides at a listening gate): CR-76 (shortening a rout), CF-73 (the timed kick and option pitch), CF-101 (short sound cues), CF-116 (a real play clock for your calls).
  - LATER (after 1.0): CF-04 and CF-64 (the one-player career), CF-84 (a second radio crew), CF-95 (the spring game), CF-117 (growth by hand), CF-118 (spoken hints), DY-50, DY-56 (online play).
  - NOT BUILT, each with its reason: CR-79, CR-82, CR-86, CR-93, CR-96, CR-98, CR-106, CF-06, CF-07, CF-22, CF-65, CF-79, CF-104 (braille, at your word only), DY-31.
  - By the first test build that carries them: 0.1.0 121 items, 0.2.0 46, 0.3.0 34, 0.5.0 85.
- NEW IDS, for requirements of the plan that had none: CF-120 to CF-125 in `college-04` section 13, DY-68 to DY-72 in `college-06` section 15. The other gaps were placed in existing items (part 5 section 10). The plan files stay the register of the IDs.
- HOW: the four helpers read the plan and the research and returned rows; they wrote nothing in the repository. The lead checked a sample of every list against the sources (all faithful), settled every row they left open, and wrote the file with a generator. The generator, the rows and the lead's overrides are in the gitignored `work\c15\` (`py -3.14 -I work\c15\make_requirements.py --write` rewrites the five parts from `work\c15\rows\*.tsv`, `work\c15\new_items.tsv`, `work\c15\overrides.tsv` and the pieces in `work\c15\pieces\`).
- Commits, each pushed to `origin` with the remote tip checked equal to the local commit:
  - 0e4ff80: the requirements, the test, the plan notes and the records;
  - then the commit of the lessons, the state files and this file.
- RAN:
  - `test_c15_requirements.py` (7 tests) with `test_c14_college_radio_guide.py`, `test_rs1_radio_style.py`, `test_p11_readme.py`, `test_changelog.py` and `test_college_no_nfl_words.py`, in `cfb-64` and `cfb-32`: 47 passed in each.
  - `release_notes.py --check 0.1.0`: PASS.
  - `sync_playbooks.py --check --skip nfl4`, then the sync: all copies identical, nfl4 skipped.
- NOT RUN: the full suites, the build, an installer. No program code changed, and nobody listened to the game.
- NOT DONE: the audit and the freeze (C1.6, by a reviewer who did not write C1.5).
- Lessons B-T197 to B-T199 in the master `fixesforgames.part19.md`, synced with `--skip nfl4`.
- Open questions:
  - The sweep of Q-1000 to Q-1045 answered none; nothing new settled one.
  - New: Q-1046, whether a time out asked for during a play is still charged when the play stopped the clock anyway. Default: charged, as in the NFL game (D-1054).
  - Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6). Partly answered: Q-1024 (C2.5), Q-1031 (C2.4a), Q-1040 (C3.1).
  - GitHub: the college repository has no issues and no tester yet, so nothing was read there and nothing was asked (rule 0.41). Q-1045 and Q-1046 wait for testers.

Decisions made automatically in C1.5 (each can be overturned in a sentence):
- D-1053: the requirements file is the merge of the plan and the research, with four verdicts; it is a draft until C1.6 freezes it; OPTIONAL and LATER items never delay a test build.
- D-1054: a time out asked for during a play is charged even when the play stopped the clock itself, as in the NFL game, until C3.2 or testers say otherwise.
- D-1055: the lead's verdicts where the sources left a choice: CR-47, CR-70 and CR-77 in 1.0; CR-76 optional; CF-84 later; CF-92 decided by C2.1; CF-70 by C2.3; DY-14 and DY-15 as rule 0.34's college forms (no practice squad, no free agents); DY-64's academic rate a fixed value.

## Owner-needed (one at a time; the recommended answer first)

1. Nothing is needed to start C1.6.
2. Before session C4.2 (gate G1, Q-1000): real college players' names in the public repository. Recommended: yes, as your rules 0.19, 0.32 and r13 say, with the four safeguards (the players in a separate data file, a made-up-rosters option, removal on request, facts only).
3. Optional, at the first listening (G3, Q-1041): braille display output. Recommended: no for version 1.0.
4. When you like: restart the PC once (it frees the empty `nfl4\game` folder) and empty the Windows Recycle Bin.

## What the next session does

CP1, session C1.6: the audit and the freeze (the college-07 entry C1.6). The reviewer must be fresh: a new session that did not write C1.5 (the C1.5 session was the writer). In short:

1. Read the entry C1.6 and "What every session does" in `college-07-phases-and-sessions.md`; section 4 of `college-00-master-plan.md`; `college.md` (the owner's rules r1 to r14); the five parts of `spec\COLLEGE_REQUIREMENTS` in full; D-1053 to D-1055 in `spec\DECISIONS.part17.md`.
2. Audit the requirements against the research files (they win over the plan's summaries), the owner's rules r1 to r14 and the standing rules 0.10 to 0.44. Tier 2 helpers may read one input group each and return findings, read-only; the reviewer checks every finding against the files and decides alone. Check at least:
   - every verdict against its research, and every reason of an OPTIONAL, LATER or NOT BUILT item;
   - D-1055's verdicts, CF-92's condition (C2.1) and CF-70's list (C2.3);
   - that every IN 1.0 item has a design session and a build session that exist in `college-07`, in a phase before the test build its "First heard" names, and a test that can really be run;
   - that no OPTIONAL or LATER item holds up a test build, and that 0.1.0's load (121 items) fits CP3 and CP4;
   - the standing rules' college forms (part 1 section 5) and r1 to r14 (section 4), against `college-00` section 4;
   - the gaps (part 5 section 10): every requirement of the plan without an ID is placed;
   - the questions (part 5 section 11): each status as in `spec\OPEN_QUESTIONS`.
3. Write the findings in `spec\COLLEGE_REQUIREMENTS_AUDIT.md` (each: the item, what is wrong, the source, the fix), and settle each one. Change the requirements through the generator: add the change to `work\c15\overrides.tsv` (columns id, column, set or append, value) or the pieces, then `py -3.14 -I work\c15\make_requirements.py --write`, so the counts stay right. If `work\c15` is missing, edit the parts by hand; the test checks the counts.
4. Freeze: change part 1's status line from DRAFT to a version (for example "Version 1, frozen 2026-12-xx in C1.6"), and make the test require the frozen line. From then on an item changes only through a D entry that names it, with its line changed in the same commit.
5. Records: decisions from D-1056; the C1.6 status line in `college-07` (CP1 done); the sweep of Q-1000 to Q-1046 (new questions from Q-1047, in `spec\OPEN_QUESTIONS.part06.md`). A question a player can answer is asked on GitHub only once the game has testers (rule 0.41).
6. Commit after each working step, push, and check the remote tip each time.
7. Lessons go into the master `C:\Users\joshk\OneDrive\dev\fixesforgames.part19.md` (5.4 KB). Then run `sync_playbooks.py --check --skip nfl4` and the sync.
8. Write the new paragraph at the top of `PROJECT_STATE.md` (under "How to run things"), the line in `SESSION_LOG.md`, and this file whole for C2.1 (the architecture: Tier 3, effort high).

After it: CP2, the design, starting with C2.1, the architecture.

## Model and effort for C1.6

- Model: Tier 3 (Claude Code: Opus 5.5), in a fresh session; Tier 2 helpers (Sonnet 5.5) may read. Reason: the audit is the last check before the requirements bind every later session, and rule 3.4.3 asks for an independent strong reviewer (college-07 gives Tier 3).
- Effort: high. Reason: each finding is a judgment of scope against several sources that may disagree.
- Escalate: if a finding needs the owner (only what rule 0.8 allows), record it with a default in a D entry and freeze anyway; the item changes later by its D entry.

Set the model and the effort in the agent's own controls (Claude Code: the app's model menu and effort control; Codex: `/model` and `model_reasoning_effort`). Start a fresh session (Claude Code: `/clear` or a new session; Codex: `/new`), so the entry files load again and the reviewer is fresh.

## Warnings for any session

1. The NFL game lives in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4` and in https://github.com/joshknnd1982/nfl-football-4-audio-game. A college session NEVER writes to either (rule 0.43 (3)). Read-only comparisons are allowed; redirect the NFL game's data folder to a scratch folder first, as B-T173 says. Never touch the installed NFL Football 4 or `%APPDATA%\Kitchensinc Revival\NFL Football 4`.
2. Remotes: `origin` is the college repository. `nfl-upstream` is the NFL game, with the push address `DISABLED_never_push_to_the_NFL_game` and no tags. Push only to `origin`, and never force.
3. The rule files sync with `C:\Users\joshk\OneDrive\dev\games\tools\sync_playbooks.py` WITH `--skip nfl4`. Run `--check --skip nfl4` first; it must say nfl4 is skipped.
4. Tests pin the words of `README.md`, `CHANGELOG.md`, `PLAYTEST_LIST.md`, `SOUNDS_NOTICE.txt`, `.github\ISSUE_TEMPLATE\bug_report.md` and `release\installer_info.txt` (`game\tests\test_p11_readme.py`, `test_changelog.py`). Change such a text and its test in the same commit. `test_c15_requirements.py` checks the requirements against the plan files: a new requirement gets its ID in the plan file first, and no other line starts with an ID (B-T198).
5. Run suites one at a time: two at once, or a soak beside a suite, give timing failures. Expect 7,213 passed and 11 skipped before C1.4's and C1.5's new tests (now 11 more); a higher skip count means a lost gitignored `work\` file (Q-1040).
6. No suite may write into a real player folder (`conftest.py`, D-1025).
7. Use absolute paths in tool calls, because the shell's working folder changes after a `cd`. Write edit scripts and commit messages with the file-writing tool. Every markdown file is LF; count line ends on the bytes, not with grep in Git Bash (B-T199).
8. An empty folder `nfl4\game` may still be held open by some program (B-T165). It holds no file and Git does not see it. Try rmdir once; if it is still held, leave it. Never stop a process you did not start.
9. Copyright and privacy in research:
   - No long quotation of any page: facts, numbers and addresses in plain words.
   - Working material stays in the gitignored `work\`, and no person's private data goes in the repository.
   - A commercial game's features and plays are concepts; its names, texts, numbers, ratings and art are never copied.
   - A real broadcast's audio and transcript are never committed, shipped or quoted (rule 0.33); the college transcripts are in `work\radio\`.
10. Before ANY page or file of a site is saved, read its robots file and terms and record the verdict (D-1047, B-T191, B-T192). Where they bar copying or automated reading, license viewing only, reserve all rights, or shut out AI crawlers, read the site as a person in the built-in browser and keep notes only. Never call a site's hidden endpoints from inside a page (B-T181, B-T189). Read long pages in slices of about 30,000 characters (B-T190). EA's pages are never fetched by a script (D-1042).
11. A packaged desktop app may redirect the agent's writes to `%LOCALAPPDATA%` into its own folder (B-T194): make and delete such a working folder from the same session.
12. Helpers' rows carry remarks to the lead and guessed sessions; a merged file is checked for them (B-T197).

## Prompt for the next session (C1.6; paste it as the first message; it works in any agent)

```
Follow AGENTS.md and the rule parts it names (an agent that did not load AGENTS.part01.md, AGENTS.part02.md and AGENTS.part03.md reads them in full first; rules 0.41, 0.43 and 0.44 matter most here). Game: collegefootball. Folder: C:\Users\joshk\OneDrive\dev\games\collegefootball (the game folder and the top of the Git repository; the program is in game\). First read NEXT_PROMPT.md, PROJECT_STATE.md (its first section "How to run things" has every command), college.md and college-00-master-plan.md in that folder in full, then the entry "C1.6" and the section "What every session does" in college-07-phases-and-sessions.md, the five parts of spec\COLLEGE_REQUIREMENTS in full, spec\OPEN_QUESTIONS.part06.md, decisions D-1041 to D-1055 in spec\DECISIONS.part17.md, and fixesforgames section A and entries B-T189 to B-T199. Run phase CP1, session C1.6: the audit and the freeze. You are the fresh reviewer: you did not write C1.5. Before anything else run git status and git remote -v: origin must be joshknnd1982/collegeFootball and nfl-upstream must have the push address DISABLED_never_push_to_the_NFL_game; never push to nfl-upstream, never fetch its tags, never write to C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4 or to the NFL repository, and never touch the installed NFL Football 4 or its files in %APPDATA%\Kitchensinc Revival\NFL Football 4. Read the new comments on the college repository's issues (rule 0.41). Then do the steps under "What the next session does" in NEXT_PROMPT.md, in order: audit the requirements against the research files, the owner's rules r1 to r14 and the standing rules 0.10 to 0.44; write the findings in spec\COLLEGE_REQUIREMENTS_AUDIT.md and settle each, changing the requirements through work\c15\overrides.tsv and work\c15\make_requirements.py --write; then freeze the file with a version and make game\tests\test_c15_requirements.py require it. Tier 2 helpers may only read, never write in the repository; check every finding against the files yourself. Build no installer and change no program code. Commit after each working step and push every commit to origin, checking the remote tip; after each prompt, session and phase all changes are on GitHub in the college repository. Write the lessons into the master fixesforgames and run games\tools\sync_playbooks.py with --skip nfl4 (check first). Use absolute paths; write edit scripts and commit messages with your file-writing tool. Say what was and was not run. Rewrite NEXT_PROMPT.md whole after every prompt you complete (rule 0.44). Do only this session, then rewrite NEXT_PROMPT.md whole for C2.1 with its model and effort, and give me the next session block.
```
