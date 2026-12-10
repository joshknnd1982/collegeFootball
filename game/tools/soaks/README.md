# game\tools\soaks: the soak, calibration and fingerprint scripts

These scripts played the NFL game's Franchise and its rules mode through thousands of seeded games and twenty-season leagues on paper. The NFL game kept them in a folder that no repository holds. College Football keeps them here (the owner's rule r9, decision CD-15), converted for this game in session C0.3 on 2026-12-10: the package is `cfb`, the folder is found from the script's own place, and every report goes into `work\soaks\` (gitignored), never into the repository.

They still measure the NFL game that College Football is today (D-1021: apart from its name it plays as NFL Football 4). Each college session that replaces a part of the program changes, retires or replaces the script that measures that part. They are the model for the college soaks (college-06, DY-54; college-07, CP7).

## How to run one

From the game folder, with the 64-bit environment (`-I` keeps a stray folder out of the path):

```
C:\Users\joshk\.kitchensinc-venvs\cfb-64\Scripts\python.exe -I tools\soaks\<script> <arguments>
```

Run one at a time and nothing else beside it: they are simulations and timing tests. Every script prints its report and writes it into `work\soaks\`. Set `PYTHONDONTWRITEBYTECODE=1` so no `__pycache__` folder appears here.

## What each one does and how the C0.3 run went

The C0.3 run is 2026-12-10, the 64-bit environment, this machine. "Same on the NFL code" means the NFL game's own copy of the script, run read-only on the NFL game's own code with its data folder redirected to a scratch folder, printed the same report (checked for the six calibrations and for the Franchise self-test and the fast run).

The seeded game calibrations (arguments: games, then a seed or a band number; the C0.3 run used 200 games):

- `calibrate_clock_sx2.py 200 10`: the real clock, the run-off and the timeouts. Ran 3 s. RESULT: FAIL. Counted plays per quarter 34.08, seconds per play 26.41 (just inside the band), and one game with no winner (seed 14). Same on the NFL code. Sampling noise and one tie, not a break.
- `calibrate_penalties_sx3.py 200 10`: penalties with accept or decline. Ran 4 s. RESULT: FAIL, same on the NFL code.
- `calibrate_onside_sx4.py 200 10`: onside kicks. Ran 4 s. RESULT: FAIL, same on the NFL code.
- `calibrate_qb_sx5.py 200 10`: quarterback keepers. Ran 3 s. RESULT: FAIL, same on the NFL code.
- `calibrate_review_sx6.py 200 10`: replay challenges. Ran 4 s. RESULT: FAIL, same on the NFL code.
- `calibrate_playbooks_sx7.py 20 10`: the playbooks. Ran 4 s. RESULT: FAIL, same on the NFL code: 2,501 "a call that is not in the catalog" problems, a property that went stale when the play catalog grew (SX.10).
- `tkey_games_sx2b.py 200 10`: the T key over 200 whole games (rule 0.42). Ran 4 s. RESULT: PASS, 0 property problems.

These FAILs are the measured state of the NFL base, not a conversion fault. The college sessions that touch the clock (C2.4a, C2.5), penalties, onside kicks and the playbooks re-judge each band and write the college one.

The fingerprint (a whole seeded game's random draws, hashed):

- `draw_fingerprint.py [out.json]`: plays six seeded games (Classic and the rules mode, seeds 2034, 11, 77) and prints the number of draws, the SHA-256 of the sequence and the score of each. It is the proof that a change leaves the random draws alone. The C0.3 baseline is `baseline\draw_fingerprint_c03.json`: it came out the same on a repeat, in the 32-bit environment, and with `fp_norest.py`.
- `fp_norest.py [out.json]`: the same six games with the rest between plays removed, to show the draws do not depend on it.

The league on paper (twenty seasons of the 32 teams, the Franchise's rules). These are written for the NFL economy:

- `simulate_franchise_sx8f.py [selftest | fast SEEDS SEASONS PROCS | neutral | ...]`: the driver of the whole 20-season simulation, with `full_sx8f.py` and the checks modules (`injury_checks_sx8k.py`, `staff_checks_sx8l.py`, `later_checks_sx8m.py`, `people_checks_sx8n.py`, `game_checks_sx8o.py`) imported by it, not run by hand. `neutral` ran 9 s and PASSED (27 + 2 + 23 tests: neutral ratings reproduce Classic). `selftest` and `fast 2 2 2` FAIL: see "Stale" below.
- `sweep_sx8f.py SEEDSxSEASONS base|"NAME=VALUE;..."`: runs the fast run with changed settings. FAILS the same way.
- `calibrate_ratings_sx8b.py fast 2 3 2`: the win spread and the ratings over seasons with the offseason stood in. Ran 1 s, exit 0: win sd 2.67, 2.61 and 3.05 over three seasons.
- `calibrate_aging_sx8c.py fast 2 3 2`: aging. FAILS: see "Stale".
- `regular_week_share_sx8b.py`: the share of regular-season games a stronger team wins by the gap of strengths (equal teams 0.4968; a gap of one standard deviation 0.6722; two 0.7689). Ran under 1 s.
- `sim_league_sx8b.py SEEDS SEASONS`: the stand-in offseason, about 0.17 s a league-season on paper (2 leagues of 3 seasons in 1 s). Works.
- `sim_league_sx8c.py`, `sx8d`, `sx8e`, `sx8j`, `sx8k`, `sx8l` (`SEEDS SEASONS`): the same league with the later items added one by one. FAIL: see "Stale".
- `sim_league_sx8n.py`, `sim_league_sx8o.py`: library modules (no command line); they print nothing.
- `design_bands_sx8p.py`: judges the 20-season run against the design's bands. Not run in C0.3 (it needs a finished 20-season run).

Timing and the autosave:

- `time_save_sx8d.py`: one write of `league.sav` in a league in its draft: 24.4 ms, file 137,909 bytes; 224 saves 5.5 s; the check of the file alone 7.4 ms.
- `sx14_autosave_time.py`: the autosave of a game in progress: Classic 130 writes, median 0.83 ms, p95 1.08 ms, file 11,011 bytes; rules mode 146 writes, median 0.87 ms, p95 1.20 ms, file 12,516 bytes.
- `measure_game_time.py fast N [seed]` and `measure_game_time.py ear N [seconds-per-character] [seed]` (new in C0.3): the wall time of N whole simulated games, and the minutes a game takes to hear at a speech speed (Q-1031). Reports go to `work\soaks\measure_game_time_<mode>.txt`.
- `measure_week_time.py [seasons]` (new in C0.3): the cost of the Franchise's weekly preparation and of a whole regular season on the Franchise test rig, with the rig's stand-in for the player's game: `weekly.prepare` mean 45 ms (slowest 66 ms), 13 ms a store save, about 6.1 s a season of 16 weeks (3 seasons). Report: `work\soaks\measure_week_time.txt`.
- `run_pytest_s77.py <pytest arguments>`: runs pytest in this folder's environment and prints the tail; used to run one test file by name.

## Stale: what does not run any more, and why

`simulate_franchise_sx8f.py selftest` stops with `TypeError: run_selftest.<locals>.<lambda>() takes 3 positional arguments but 5 were given`: the self-test replaces `resign.room_after` with a function of the old signature, and the program's function took two more arguments after SX.8. `fast`, `sweep_sx8f.py`, `calibrate_aging_sx8c.py` and `sim_league_sx8c/d/e/j/k/l.py` stop with `statistics.StatisticsError: mean requires at least one data point`: each league snapshot takes the mean over every position of `D.POSITIONS` for which it finds an active player, and the Franchise's position list grew in phase PR (real rosters, rule 0.32) and rule 0.40 (every real position on its own), so some position has none in the stand-in leagues. The NFL game's own copies of `selftest` and `fast 2 2 2` stop the same way on the NFL game's own code, so the break comes from the NFL game's later changes, not from this conversion.

Decision (D-1026): these league scripts are not repaired. They model the NFL economy (the draft, the cap, the market, the trades) that the Dynasty replaces (college-00, college-05); mending them first would be work for code that goes away. They stay here as the record of how the NFL game was measured and as the model for the Dynasty soaks. The scripts that still run (the table above) are the baseline.

## What was left in the NFL folder on purpose

The NFL game's `work\` also holds scripts of the draft, the market, the trades and the cap (`calibrate_draft_sx8d.py`, `calibrate_todo_sx8e.py`, `build_alone.py`, `build_whole.py`, `probe_*.py`, `sweep_market.py`, `sweep_trades.py`, `measure_pick_value.py`, `smoke_draft_flow.py`, `check_yardstick.py`). They measure parts the college Dynasty replaces, so they were not copied. They are read-only and stay there: this game never writes to the NFL folder (rule 0.43).
