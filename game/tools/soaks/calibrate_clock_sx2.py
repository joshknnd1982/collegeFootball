"""Calibrate the real clock and the computer's timeouts of the N. F. L. rules mode (written for the NFL game's Franchise, kept for College Football; NFL_EXTRAS_DESIGN 5.7).

A seeded simulation of whole games with both sides played by the computer (game/tests/nflrig.py SimEngine), on the fast
virtual clock with the real engine, the real NflRules and the fake speech of the tests. It reports:
* the mean number of counted plays (the original's unit, GAME_SPEC 5.6 item 2) per regulation quarter, per quarter kind,
  and how many more quarters 2 and 4 carry than 1 and 3 (design 5.7: 29 to 36; 2 to 7 more; NFL about 5);
* seconds per counted play (26 to 30);
* charged timeouts per team per game and per quarter (design 4: 3.85; quarters 1 and 3 about 0.2, 2 and 4 about 1.7);
* the property checks of C8 over every game: no period ends with a negative clock or two warnings, every period ends at 0,
  never more timeouts in a half or overtime unit than the rules allow, never two by one team in one dead-ball period
  (checked by the rules themselves: the refusal), the play counter and the clock agree.

Usage: <venv python> game\\tools\\soaks\\calibrate_clock_sx2.py <games> [<processes>] [<first seed>]
Writes its report to work\\soaks\\calibrate_clock_sx2_<games>.txt and prints it.
"""
import multiprocessing
import os
import statistics
import sys
import tempfile
from pathlib import Path

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")      # the reports go into the gitignored work folder
os.makedirs(REPORTS, exist_ok=True)


def _setup():
    for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests")):
        if path not in sys.path:
            sys.path.insert(0, path)
    sys.modules["numpy"] = None


def play_batch(seeds):
    _setup()
    from nflrig import sim_game
    from cfb.extras import rules_2026 as R
    from cfb.extras.timeouts import count_for
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for seed in seeds:
            rig, engine, rules, result = sim_game(Path(tmp) / ("g%d" % seed), seed)
            plays = {}
            for quarter, _ in engine.steps:
                plays[quarter] = plays.get(quarter, 0) + 1
            problems = []
            if any(left < 0 for _, left, _ in rules.lefts):
                problems.append("a negative clock")
            for quarter, counter, left in rules.periods:
                if left != 0:
                    problems.append("period %d ended at %d seconds" % (quarter, left))
            warned = {}
            for quarter, _ in rules.warnings:
                warned[quarter] = warned.get(quarter, 0) + 1
            if any(n > 1 for q, n in warned.items() if q <= 4):
                problems.append("two warnings in one period")
            units = {}
            for quarter, side, left, remaining, unit in rules.timeouts:
                units[(unit, side)] = units.get((unit, side), 0) + 1
                if remaining < 0:
                    problems.append("a timeout left below 0")
            for (unit, side), n in units.items():
                if n > count_for(unit):
                    problems.append("%d timeouts in %s for side %d" % (n, unit, side))
            if rig.rnd.fallbacks:
                problems.append("a redraw ran out")
            if result.scores is None or result.scores[0] == result.scores[1]:
                problems.append("no winner")
            by_quarter = {}
            for quarter, side, *_ in rules.timeouts:
                key = min(quarter, 5)
                by_quarter[key] = by_quarter.get(key, 0) + 1
            out.append({"seed": seed, "plays": plays, "timeouts": len(rules.timeouts), "by_quarter": by_quarter,
                        "warnings": len(rules.warnings), "overtime": engine.s.overtime, "problems": problems,
                        "noise_net": engine.noise_net})
    return out


def main() -> int:
    games = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    processes = int(sys.argv[2]) if len(sys.argv) > 2 else max(1, (os.cpu_count() or 2) - 1)
    first = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    seeds = list(range(first, first + games))
    chunks = [seeds[i::processes] for i in range(processes)]
    with multiprocessing.Pool(processes) as pool:
        results = [game for batch in pool.map(play_batch, chunks) for game in batch]
    _setup()
    from cfb.extras import tuning as T
    lines = ["# calibration of the real clock and the timeouts (SX.2), %d games, seeds %d to %d" % (games, first,
                                                                                                     first + games - 1)]
    lines.append("# values: runoff normal %s, hurry %s, milk %s; live run %s, complete %s, incomplete %s; rule 6 1 in %d"
                 % (T.RUNOFF_NORMAL, T.RUNOFF_HURRY, T.RUNOFF_MILK, T.LIVE_RUN, T.LIVE_PASS_COMPLETE,
                    T.LIVE_PASS_INCOMPLETE, T.RULE6_CHANCE))
    per_quarter = {q: [g["plays"].get(q, 0) for g in results] for q in (1, 2, 3, 4)}
    regulation = [n for q in (1, 2, 3, 4) for n in per_quarter[q]]
    mean_all = statistics.mean(regulation)
    means = {q: statistics.mean(per_quarter[q]) for q in per_quarter}
    extra = (means[2] + means[4]) / 2 - (means[1] + means[3]) / 2
    seconds = 900 / mean_all
    lines.append("counted plays per regulation quarter: mean %.2f (band %s), min %d, max %d"
                 % (mean_all, T.TARGET_PLAYS_PER_QUARTER, min(regulation), max(regulation)))
    lines.append("by quarter: " + ", ".join("Q%d %.2f" % (q, means[q]) for q in (1, 2, 3, 4)))
    lines.append("quarters 2 and 4 carry %.2f more than 1 and 3 (band %s)" % (extra, T.TARGET_LATE_QUARTER_EXTRA))
    lines.append("seconds per counted play: %.2f (band %s)" % (seconds, T.TARGET_SECONDS_PER_PLAY))
    per_team = statistics.mean(g["timeouts"] for g in results) / 2
    lines.append("charged timeouts per team per game: %.2f (target %.2f)" % (per_team, T.TARGET_TIMEOUTS_PER_TEAM_GAME))
    for q in (1, 2, 3, 4, 5):
        value = statistics.mean(g["by_quarter"].get(q, 0) for g in results) / 2
        lines.append("  per team in %s: %.3f" % ("overtime" if q == 5 else "quarter %d" % q, value))
    overtime = sum(1 for g in results if g["overtime"])
    lines.append("games with overtime: %d; warnings per game: %.2f" % (overtime, statistics.mean(g["warnings"]
                                                                                              for g in results)))
    problems = [(g["seed"], p) for g in results for p in g["problems"]]
    noise = sum(g["noise_net"] for g in results)
    lines.append("property problems: %d; play-noise safety net: %d" % (len(problems), noise))
    for seed, problem in problems[:20]:
        lines.append("  seed %d: %s" % (seed, problem))
    in_band = (T.TARGET_PLAYS_PER_QUARTER[0] <= mean_all <= T.TARGET_PLAYS_PER_QUARTER[1]
               and T.TARGET_LATE_QUARTER_EXTRA[0] <= extra <= T.TARGET_LATE_QUARTER_EXTRA[1]
               and T.TARGET_SECONDS_PER_PLAY[0] <= seconds <= T.TARGET_SECONDS_PER_PLAY[1])
    lines.append("RESULT: %s" % ("PASS" if in_band and not problems and not noise else "FAIL"))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(REPORTS, "calibrate_clock_sx2_%d.txt" % games), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text, end="")
    return 0 if "PASS" in lines[-1] else 1


if __name__ == "__main__":
    sys.exit(main())
