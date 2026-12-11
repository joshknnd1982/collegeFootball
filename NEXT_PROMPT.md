# NEXT_PROMPT: College Football (collegefootball)

- Updated: 2026-12-11 09:10, after session C1.3b (college plays). Finished. Next: phase CP1, session C1.4, the radio study of rule 0.33.
- Game: College Football. Its folder is `C:\Users\joshk\OneDrive\dev\games\collegefootball`, the game folder and the top of the Git repository; the program is in `game\`. Public repository: https://github.com/joshknnd1982/collegeFootball (remote `origin`).
- The owner's order, given in C0.3: after each prompt, session and phase, ALL changes go up to his GitHub, in this repository (rule 0.35, r10). Push every commit to `origin`, check that the remote tip equals the local commit, and say so in the report. Never push to `nfl-upstream`.

How to read this file. It is written for any AI coding agent; "the agent" is whichever one runs the session. It is rewritten whole after every completed prompt, phase and session (rule 0.44). Models by tier (AGENTS.part02.md 3.4): Tier 2 is Claude Code's Sonnet 5.5, Tier 3 is Opus 5.5.

## Where we are

- CP0, the bootstrap, is finished.
- CP1, the research, has four sessions done: the rules (C1.1), the teams and the season's rules (C1.2), the model game's features (C1.3a), and college plays (C1.3b).
- The program is still NFL Football 4 under College Football's name. It plays NFL rules, with NFL teams and rosters (D-1021). Nothing a player hears has changed since C0.2.
- CP1 and CP2 are research and design: they write spec files and no program code. The first college change comes in CP3.

## Session C1.3b (2026-12-11, Claude Code on Opus 5.5, effort high, four Tier 2 helpers)

- DONE: `spec\COLLEGE_PLAYS_RESEARCH.part01.md` to `part03.md`. They hold:
  - the method and the answers in brief;
  - the college rules that shape plays;
  - offense: the option under center, the wishbone, split-T and wing-T, spread and pistol options, run-pass options, tempo, the passing systems, screens, quarterback runs and formations, and what the base models lack;
  - defense; special teams, tries and trick plays;
  - the model game's playbook families as concepts;
  - which concepts are distinct: 32 NEW, 39 VARIANT, 14 merges and splits, 5 never built;
  - data (Q-1020) and the coaches' decisions (Q-1023);
  - the sources with their terms verdicts, and the open points for C2.3.
- HOW: four helpers read and saved pages by topic (the option, spread and tempo, defense, special teams with data). They used a shared fetch tool that obeys robots files. The lead checked their key claims in the saved copies and in the 2026 rule books, and corrected their catalog mappings.
  - collegefootball.gg's playbook list and two USA Football posts were read by the lead as a person in the browser, with notes only.
  - CHANGED METHOD: the helpers had saved 160 files from 22 sites whose terms bar copying, license viewing only, or reserve all rights. The lead read those clauses and deleted the files, each logged in the gitignored `work\c13b\DELETED.tsv`. The fetch tool now refuses any host without a terms verdict in its ledger (D-1047, lessons B-T191 and B-T192).
- FOUND:
  - Run-pass options are wider in college, because linemen may be three yards downfield.
  - The college defense may match a substitution all game; the NFL allows it only before the two-minute warning.
  - The sky kick, the surprise onside kick and the kick-off fair catch are legal in college. The inherited catalog had left them out for NFL reasons (D-1050).
  - The option must be modelled as reads of named defenders, with no perimeter cut blocks (D-1048).
  - Thirteen offensive styles (the model's eleven plus the wing-T and the wishbone). A team's defense is a front family with a coverage style (D-1049).
  - The sneak push is legal in college, so CF-67 was corrected.
  - FBS teams tried 25.4 percent of fourth downs in 2024 and made 53.1 percent of those tries. They went for two 493 times and made 45.8 percent.
  - No free copy of college play-by-play is clean, because each carries its provider's bar (D-1046). Division II, Division III and the NAIA have no public play-by-play.
- The plan corrected: college-05 (a status line and "C1.3b:" notes), college-07 (the C1.3b status line), CF-67.
- Commits, each pushed to `origin` with the remote tip checked equal to the local commit:
  - ffc52f1: the research;
  - abdc9bd: the plan, the decisions and the questions;
  - then the commit of the lessons, the state files and this file.
- RAN:
  - `tests\test_p11_readme.py`, `test_changelog.py` and `test_college_no_nfl_words.py`: 28 passed.
  - `release_notes.py --check 0.1.0`: PASS.
  - `sync_playbooks.py --check --skip nfl4`, then the sync: all copies identical, nfl4 skipped.
- NOT RUN: the full suites, the build, an installer. No program code changed, and nobody listened to the game.
- NOT DONE:
  - National averages: every site that has them bars scripts. C5.4 gets them with your key, or by a person's reading.
  - College kicking numbers by distance were not found.
  - The UNVERIFIED concepts stay for C2.3 (Q-1044).
- Lessons B-T191 to B-T193, B-P243 and B-P244, in the master `fixesforgames.part18.md` (now 52.3 KB), synced with `--skip nfl4`.
- Open questions:
  - Answered: Q-1020 and Q-1023.
  - Q-1022 keeps C2.3, with the real tempo choices settled.
  - Q-1001's condition is met, so it is asked again as Q-1043.
  - New: `spec\OPEN_QUESTIONS.part06.md`, with Q-1043 (the key) and Q-1044 (the UNVERIFIED concepts).
  - Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1033 (C1.4), Q-1034 (C2.6), Q-1044 (C2.3).
  - Nothing went to GitHub: no question is a player's to answer, and the repository has no tester yet.

Decisions made automatically in C1.3b (each can be overturned in a sentence):
- D-1045: the plays research is the authority on college plays; college-05 keeps the design.
- D-1046: no free copy of play-by-play is used; the clean route is your own CollegeFootballData key.
- D-1047: pages are saved only from hosts with a recorded terms verdict; barred sites are read by a person, notes only.
- D-1048: option plays are reads of named defenders, with no perimeter cut blocks.
- D-1049: thirteen offensive styles; the defense as a front family with a coverage style (C2.3 may change it with a reason).
- D-1050: the inherited catalog's NFL tables are not college facts until C2.3 checks them; the sneak push is legal.

## Owner-needed (one at a time; the recommended answer first)

1. Q-1043, needed by C5.4 and blocking nothing before then: will you get a free CollegeFootballData key? Recommended: yes. It is the only clean source of real college play-by-play for tuning the game's numbers. The key would stay in your own settings, never on GitHub, and no data rows would ever be published. Without it, the game is tuned to a few published rates and says which numbers are guesses.
2. Before session C4.2 (gate G1, Q-1000): real college players' names in the public repository. Recommended: yes, as your rules 0.19, 0.32 and r13 say, with the four safeguards (the players in a separate data file, a made-up-rosters option, removal on request, facts only).
3. Optional, at the first listening (G3, Q-1041): braille display output. Recommended: no for version 1.0.
4. When you like: restart the PC once (it frees the empty `nfl4\game` folder) and empty the Windows Recycle Bin.

## What the next session does

CP1, session C1.4: the radio study (rule 0.33; the college-07 entry C1.4). In short:

1. Read rule 0.33 and the recipe: playbook 7.24 and 7.25 in `playbook-2-clone.part04.md` in full, and 7.19 in `playbook-2-clone.part03.md`. Also read the NFL game's worked example `spec\RADIO_NFL_STYLE.md` and the template `C:\Users\joshk\OneDrive\dev\games\shared\broadcast-style\STYLE_GUIDE_TEMPLATE.md`.
2. Q-1033: find whole college football radio broadcasts, a whole game called live, the Internet Archive first. Aim for at least two, a recent one and an older one, with college moves in them: the band, the student section, rivalry talk, poll talk, scores from other games, conference talk, the Heisman race, traditions.
   - Before anything is downloaded, read the Internet Archive's robots file and terms and record the verdict, as D-1047 says.
   - A video page is turned into audio with yt-dlp only when no audio exists AND that site's terms allow downloading.
   - Record each item's license label.
3. Transcribe the whole of each broadcast with faster-whisper, in its own environment outside every repository (`%LOCALAPPDATA%\kitchensinc-tools\whisper\venv`), on the GPU, into markdown with times. The audio and the transcripts go in the gitignored `work\radio\` and are never committed.
4. Study the live game: words, the speech share, words per minute, sentence lengths, openers, and the rate of each recurring move (the situation call, the score, the clock, station identification, the crowd, the band, rivalry and poll talk). Compare with the NFL guide.
5. Write `spec\RADIO_COLLEGE_FOOTBALL_STYLE.md` from the template:
   - numbers, patterns, and lines written new;
   - no real announcer, player, team, station, sponsor or statistic anywhere but the Sources table;
   - no sentence copied.
   The radio lines themselves are written in CP6 (C6.1), not now.
6. Delete every trace of Whisper (7.24 step 5): the tools folder with the environment and the audio, the Whisper models in the Hugging Face cache, the pip cache files of the installation, and every helper script written for the study. Check that none is left. The transcripts and the guide stay.
7. Answer Q-1033 and give college-07 the C1.4 status line.
8. Commit after each working step, push, and check the remote tip each time.
9. Lessons go into the master `fixesforgames.part18.md` (52.3 KB; an entry that would take it past 55 KB starts `fixesforgames.part19.md`, headed like part 18). Then run `sync_playbooks.py --check --skip nfl4` and the sync.
10. Sweep Q-1000 to Q-1044 (new questions go in `spec\OPEN_QUESTIONS.part06.md`).
11. Write the new paragraph at the top of `PROJECT_STATE.md`, the line in `SESSION_LOG.md`, and this file whole for C1.5 (the requirements).

After it: C1.5, the requirements: every CR, CF and DY item merged with its verdict into `spec\COLLEGE_REQUIREMENTS.md`.

## Model and effort for C1.4

- Model: Tier 2 (Claude Code: Sonnet 5.5). Reason: the NFL study is a worked example and playbook 7.24 is a tested recipe, so the work is finding, transcribing, counting and writing to a template (college-07 gives this).
- Effort: medium. Reason: the steps are known, and the copyright limits are written rules, not judgment calls.
- Escalate one step (effort high, then Tier 3):
  - if no whole college broadcast with a clear source is found after the Archive search;
  - if the Whisper GPU install fails twice;
  - if a site's terms are unclear (AGENTS.part02.md 3.4.3).

Set the model and the effort in the agent's own controls (Claude Code: the app's model menu and effort control; Codex: `/model` and `model_reasoning_effort`). Start a fresh session (Claude Code: `/clear` or a new session; Codex: `/new`), so the entry files load again.

## Warnings for any session

1. The NFL game lives in `C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4` and in https://github.com/joshknnd1982/nfl-football-4-audio-game. A college session NEVER writes to either (rule 0.43 (3)). Read-only comparisons are allowed; redirect the NFL game's data folder to a scratch folder first, as B-T173 says. Never touch the installed NFL Football 4 or `%APPDATA%\Kitchensinc Revival\NFL Football 4`.
2. Remotes: `origin` is the college repository. `nfl-upstream` is the NFL game, with the push address `DISABLED_never_push_to_the_NFL_game` and no tags. Push only to `origin`, and never force.
3. The rule files sync with `C:\Users\joshk\OneDrive\dev\games\tools\sync_playbooks.py` WITH `--skip nfl4`. Run `--check --skip nfl4` first; it must say nfl4 is skipped.
4. Tests pin the words of `README.md`, `CHANGELOG.md`, `PLAYTEST_LIST.md`, `SOUNDS_NOTICE.txt`, `.github\ISSUE_TEMPLATE\bug_report.md` and `release\installer_info.txt` (`game\tests\test_p11_readme.py`, `test_changelog.py`). Change such a text and its test in the same commit.
5. Run suites one at a time: two at once, or a soak beside a suite, give timing failures. Expect 7,213 passed and 11 skipped; a higher skip count means a lost gitignored `work\` file (Q-1040).
6. No suite may write into a real player folder (`conftest.py`, D-1025).
7. Use absolute paths in tool calls, because the shell's working folder changes after a `cd`. Write edit scripts and commit messages with the file-writing tool. Every markdown file is LF.
8. An empty folder `nfl4\game` may still be held open by some program (B-T165). It holds no file and Git does not see it. Try rmdir once; if it is still held, leave it. Never stop a process you did not start.
9. Copyright and privacy in research:
   - No long quotation of any page: facts, numbers and addresses in plain words.
   - Working material stays in the gitignored `work\`, and no person's private data goes in the repository.
   - A commercial game's features and plays are concepts; its names, texts, numbers, ratings and art are never copied.
   - A real broadcast's audio and transcript are never committed, shipped or quoted (rule 0.33).
10. Before ANY page or file of a site is saved, read its robots file and terms and record the verdict (D-1047, B-T191, B-T192). Where they bar copying or automated reading, license viewing only, reserve all rights, or shut out AI crawlers, read the site as a person in the built-in browser and keep notes only. Never call a site's hidden endpoints from inside a page (B-T181, B-T189). Read long pages in slices of about 30,000 characters (B-T190). EA's pages are never fetched by a script (D-1042).

## Prompt for the next session (C1.4; paste it as the first message; it works in any agent)

```
Follow AGENTS.md and the rule parts it names (an agent that did not load AGENTS.part01.md, AGENTS.part02.md and AGENTS.part03.md reads them in full first; rules 0.33, 0.43 and 0.44 matter most here). Game: collegefootball. Folder: C:\Users\joshk\OneDrive\dev\games\collegefootball (the game folder and the top of the Git repository; the program is in game\). First read NEXT_PROMPT.md, PROJECT_STATE.md (its first section "How to run things" has every command), college.md and college-00-master-plan.md in that folder in full, then the entry "C1.4" and the section "What every session does" in college-07-phases-and-sessions.md, section 7.19 of playbook-2-clone.part03.md and sections 7.24 and 7.25 of playbook-2-clone.part04.md, spec\RADIO_NFL_STYLE.md (the NFL game's worked example), C:\Users\joshk\OneDrive\dev\games\shared\broadcast-style\STYLE_GUIDE_TEMPLATE.md, CF-81 to CF-89 in spec\CFB27_FEATURE_RESEARCH.part02.md, DY-45 in college-06-dynasty-mode.md, Q-1033 and Q-1034 in spec\OPEN_QUESTIONS.part05.md, spec\OPEN_QUESTIONS.part06.md, decisions D-1041 to D-1050 in spec\DECISIONS.part17.md, and fixesforgames section A and entries B-T189 to B-T193. Run phase CP1, session C1.4: the radio study. Before anything else run git status and git remote -v: origin must be joshknnd1982/collegeFootball and nfl-upstream must have the push address DISABLED_never_push_to_the_NFL_game; never push to nfl-upstream, never fetch its tags, never write to C:\Users\joshk\OneDrive\dev\games\kitchensinc\nfl4 or to the NFL repository, and never touch the installed NFL Football 4 or its files in %APPDATA%\Kitchensinc Revival\NFL Football 4. Then do the steps under "What the next session does" in NEXT_PROMPT.md, in order. Before any page or file of a site is saved, read its robots file and terms and record the verdict (D-1047); where they bar copying or downloading, read as a person in the built-in browser and keep notes only. Transcribe whole broadcasts with faster-whisper in its own environment outside every repository; the audio and the transcripts stay in the gitignored work\radio\ and are never committed, shipped or quoted. Write spec\RADIO_COLLEGE_FOOTBALL_STYLE.md from the template with numbers, patterns and lines written new, naming no real announcer, player, team, station or sponsor outside its Sources table. When the guide is written, delete every trace of Whisper as playbook 7.24 step 5 says, with the downloaded audio and every helper script, and check that none is left. Build no installer and change no program code. Commit after each working step and push every commit to origin, checking the remote tip; after each prompt, session and phase all changes are on GitHub in the college repository. Write the lessons into the master fixesforgames and run games\tools\sync_playbooks.py with --skip nfl4 (check first). Use absolute paths; write edit scripts and commit messages with your file-writing tool. Say what was and was not run. Rewrite NEXT_PROMPT.md whole after every prompt you complete (rule 0.44). Do only this session, then rewrite NEXT_PROMPT.md whole for C1.5 with its model and effort, and give me the next session block.
```
