# College Football: the measured baseline (session C0.3, 2026-12-10)

What the program is, in numbers, before the first college change. College Football is nfl4 version 1.1.0 under a new name (D-1021), so these are the NFL base's numbers on this PC. Every later session that changes a part compares with this file (C2.5 compares the costs; every session compares the suites and the fingerprint). Method and commands are in `PROJECT_STATE.md` ("How to run things") and in `game\tools\soaks\README.md`.

Machine and environment: Windows 11, Python 3.14, the 64-bit environment `cfb-64` and the 32-bit `cfb-32` under `%USERPROFILE%\.kitchensinc-venvs`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, one suite at a time with nothing else running.

## 1. The suites

- Full suite, 64-bit, `-n 12`, with the one known skip-by-deselection (`test_damaged_player_file_falls_back_to_the_original`, as in C0.2): 7,207 passed, 11 skipped, 0 failed, 1 warning (the deliberate worker-thread ZeroDivisionError), 586.19 s (9 min 46 s). This is the same count as at the end of C0.2.
- The same run at the end of C0.3 (the six new guard tests added, `-rs` naming the skips), and the 32-bit run: section 7 below. The 11 skips are by design and named: 4 cases of `test_nx_pending_save.py` ("no prompt from this one on could be kept in this game") and 7 cases of `test_stress_s83_files.py` ("the file is in the data folder itself", a damage case that cannot apply to a file in the data folder). They are not lost `work\` files (Q-1040): a lost file would add skips to these 11.
- Stand-alone groups, each run alone (they cannot share a run with the suite):
  - `test_audio_disk.py` + `test_audio_library.py`: 27 passed; 2.55 s (64-bit), 2.53 s (32-bit).
  - `test_real_engines.py`: 12 passed; 30.8 s (64-bit), 31.1 s (32-bit).
  - the random-bytes test (`-k` on its name): 3 passed; 17.2 s (64-bit), 11.5 s (32-bit).
- The Franchise's three heaviest test files alone (`test_fr_week.py`, `test_fr_games.py`, `test_fr_league.py`): 90 passed in 73.64 s; the slowest tests are the new-season ones at 10.3 s each (four of them).
- `test_fr_todo.py` + `test_prompt_texts.py` after the two generator scripts moved into `game\tools\`: 50 passed, none skipped (the `work\lift` folder is present on this PC; on a fresh clone the test that reads it still skips: Q-1040).

## 2. The draw fingerprint

`game\tools\soaks\draw_fingerprint.py` plays six seeded whole games and hashes the sequence of random draws. The baseline is `game\tools\soaks\baseline\draw_fingerprint_c03.json`. It came out identical on a repeat, in the 32-bit environment with no `PYTHONHASHSEED`, and with `fp_norest.py` (no rest between plays).

- Classic: seed 2034 4,327 draws, score (28, 39); seed 11 4,211 draws, (20, 23); seed 77 4,373 draws, (3, 47).
- The N. F. L. rules (the owner's mode): seed 2034 5,896 draws, (21, 27); seed 11 5,734 draws, (27, 26); seed 77 5,657 draws, (20, 16).

A college change that must not move the game's random draws (a rename, a text change, a menu change) leaves this file's hashes alone. A change that moves them on purpose (the college rules, C2.x) writes a new baseline file with its reason in a D entry.

## 3. The soak and calibration scripts

The 34 scripts now in `game\tools\soaks\` and the result of running each once are in its README. The short reading:

- Run and pass: the T key over 200 games (PASS, 0 problems), `simulate_franchise_sx8f.py neutral` (PASS), the draw fingerprint, the league-on-paper stand-in (`sim_league_sx8b.py`), `calibrate_ratings_sx8b.py fast`, `regular_week_share_sx8b.py`, the save and autosave timings, the pytest runner.
- Run and FAIL, the same on the NFL game's own code (so inherited, not a conversion fault): the clock (one tie, seed 14), penalties, onside kicks, quarterback keepers, replay challenges at 200 games, and the playbooks at 20 games (a property stale since the SX.10 catalog: 2,501 problems "a call that is not in the catalog").
- Do not run, the same on the NFL game's own code: `simulate_franchise_sx8f.py selftest` (a patched function of the old signature), `fast`, `sweep_sx8f.py`, `calibrate_aging_sx8c.py` and `sim_league_sx8c/d/e/j/k/l.py` (the stand-in leagues have a position with no player after the position list grew in phase PR and rule 0.40). D-1026: not repaired; the Dynasty replaces the NFL economy they measure.

## 4. What one game, one week and one league cost

Computer time (the 64-bit environment; `game\tools\soaks\measure_game_time.py` and `measure_week_time.py`):

- One whole game, both sides by the computer, the fast virtual clock, the owner's mode with every extra on (penalties, onside kicks, quarterback runs, challenges, playbooks, the radio crew, the stadium): 0.18 to 0.20 s of wall time; 130 to 141 counted plays (mean 135.6); 54,903 spoken characters on average (five games, seeds 1 to 5).
- One game as a person plays it (the player's side by a key policy: Enter or a digit, the menus and the questions asked; three games): about 1.5 s of wall time; 64,660 spoken characters; 319 key waits.
- One week of the Franchise, the league's own work (`weekly.prepare`: the news, the computer teams' trades, the injuries, the to-do list): mean 45 ms, slowest 66 ms (week 9). With the rig's keys, speech and the league's saves (13 ms each, about 10 a week) a week is about 380 ms. The player's own game is added: about 0.2 s.
- One regular season of 16 weeks on the rig with the stand-in for the player's game: 5.8 to 6.4 s (3 seasons, a new league each time, 131 to 178 saves of the league).
- One saved league (`league.sav`, a league in its draft): 24.4 ms to write, 137,909 bytes; 224 saves in 5.5 s; the check of the file alone 7.4 ms. The autosave of a game in progress: Classic median 0.83 ms (p95 1.08 ms), file 11,011 bytes; the N. F. L. rules median 0.87 ms (p95 1.20 ms), file 12,516 bytes.
- The stand-in 20-season league on paper (`sim_league_sx8b.py`): about 0.17 s a league-season. No working measure exists for the real offseason of a 130-team league: C2.5 builds it for the Dynasty and compares with these numbers.

Listening time (Q-1031; the fake voice takes the stated seconds per character, the virtual clock at its true pace; `measure_game_time.py ear`):

- The minutes to hear one game when the player decides at once: 56.7 (55.3 to 58.4) at 0.06 s a character (about 180 words a minute, a screen reader's usual rate); 42.8 (41.7 to 44.0) at 0.036 s (about 300 words a minute, a fast user). Three games each, seeds 1 to 3.
- The player thinks too: 319 key waits a game; at 4 seconds each that is 21.2 minutes more. A whole game by ear today is therefore about 78 minutes at the usual rate and about 64 minutes at the fast rate.
- A computer-against-computer game with no menus (the listening mode, CF-91): the radio crew speaks about 54,900 characters a game, which is 55 minutes at 0.06 s a character and 33 minutes at 0.036 s, so a "listen to a game" mode needs a pace setting and a skip to the next score or the next quarter, as CF-91 says.
- Quarters are counted plays (30 to 37 a quarter, the original's unit), never minutes; a game is 130 to 141 counted plays.

These are the figures C2.4a reads to set the target length of a game and of a Dynasty season by ear (risk R-13). The target is not set here.

## 5. What the NFL base already has (Q-1032)

Two players at one keyboard (CF-92): not in the program. The player is always side 1. The engine names its two sides 1 and 2, reads `wisoff` (the side on offense) 249 times in 33 files and compares `defense` or `wisoff` with 1 or 2 at 35 places in 15 files (14 of the 35 are in `game\`, mostly `pag_results.py` and `pag.py`; 21 are in `extras\`, led by `subs_flow.py` and `nfl_rules.py`). The choices that are asked of the player sit in nine step methods of the engine: `_call_the_toss`, `_receive_or_kick`, `offense_menu`, `defense_menu`, `defense_chosen`, `run_it_out`, `ask_run_it_out`, `extra_point_choice`, and `next_play`. Reading: the asking is concentrated, but "which side is the person" is not one switch. The test rig's `SimEngine` (`tests\nflrig.py`) already overrides those nine methods to make side 1 a computer, which is the proof that the questions are the seam. C2.1 decides CF-92 (build or later) from this reading and a trial.

Computer against computer (CF-91): only on the test rigs (`nflrig.SimEngine`, `pagrig`, the soaks). The program has no "let the computer play my game" and no listen-only mode. In the Franchise the other teams' games are not played at all: they are a score table with no plays (tuning.py, D-076). So "listen to any other game of the week" (CF-91) needs the real engine to play those games, which costs about 0.2 s of computer time each.

Box score and statistics by ear (CF-97): none. The program keeps the original's ten team statistics of the game in progress (passing attempts, completions and yards, sacks, interceptions, running plays and yards and the like; `data\files\savedgame.py`, `STATISTICS`), no player's statistics, no leaders, no drives; the Franchise has no statistics model (D-076). The only drive summary is a spoken line of the radio crew with the N. F. L. rules (the pool DRV in `extras\broadcast.py`), not a report the player can ask for. All of CF-97 is new work, and the player-level counting needs the plays of every game the player wants a box score for (the engine's play results are the source).

A new version (CF-112): the About text says "Version {VERSION}" (`game\extra_texts.py`, ABOUT_LINES). The program never looks for a newer release. The seam exists: `data\web.py` is a small WinHTTP client (`fetch(url, timeout, max_bytes)`, errors as `WebError`; the build has no Python ssl), used only when the player asks, by the rosters' update (`rosters_flow.py`) and the calendar's (`calendar_flow.py`). So CF-112 is a small build: one more caller of `fetch` on the repository's releases address, on request, never by itself (rule 0.15), with the same error handling.

## 6. The NFL words of the program

`game\tools\college_nfl_inventory.py` lists every NFL-specific place into `spec\COLLEGE_NFL_INVENTORY.tsv` (5,725 rows at the end of C0.3: file, line, kind word, number, rule or data, whether it is in a string, a comment or code). Counts by area (words / numbers / rules / data / of the words, those in a text literal):

- `src/cfb/game` 352 / 76 / 54; `src/cfb/extras` 345 / 70 / 406; `src/cfb/extras/franchise` 156 / 101 / 822; `src/cfb/data` 74 / 18 / 9; `src/cfb/extras/plays` 27; `src/cfb` 10; `src/cfb/speech` 8; `src/cfb/audio` 3 / 0 / 1; `src/cfb/ui` 3.
- `tests` 1,628 / 291 / 764; `tools` 60 / 0 / 41; `tools/soaks` 78 / 63 / 253; the data folders 12 data places.
- 925 word places sit inside a text literal that a player can hear or read (the number the guard test counts).

`game\tests\test_college_no_nfl_words.py` fails on an NFL word in a text literal of any area listed in its `ENABLED_AREAS`. The set is empty today. Each conversion session adds the area it finishes, so the guard grows with the work and no area slides back. A test proves the guard can fail (more than 100 words in `src/cfb` today).

## 7. The final suites of C0.3

After all the changes of C0.3 (the inventory script, the guard test, the soaks README, the timing scripts; no program code changed), one at a time, each in the background:

- 64-bit, `-n 12`, `-rs`: 7,213 passed, 11 skipped, 0 failed, 1 warning (the deliberate worker-thread ZeroDivisionError), 544.45 s (9 min 04 s), 12:32 to 12:41 on 2026-12-10. 7,207 + the six tests of `test_college_no_nfl_words.py` = 7,213.
- 32-bit, `-n 8`, `-rs`: 7,213 passed, 11 skipped (the same two files), 0 failed, 1 warning (the same deliberate one), 767.82 s (12 min 48 s), 12:41 to 12:54. The timing failure that C0.2's 32-bit run had once (`test_a_normal_start_says_the_title_and_closes_cleanly`) did not come back.
