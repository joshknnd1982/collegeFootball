"""Calibrate the penalties of the N. F. L. rules mode (written for the NFL game's Franchise, kept for College Football; NFL_EXTRAS_DESIGN 9, NX7's done-when).

The model is game/tools/soaks/calibrate_clock_sx2.py: seeded whole games with both sides played by the computer (game/tests/nflrig.py
SimEngine with RecordingRules and penalties on), the real engine, the real NflRules, the fast virtual clock. It reports:
* accepted fouls per game, both teams (design 4 and N7.7: 12.8, band 12.0 to 13.6), the share before the snap (Part 8:
  37 to 39 percent), penalty yards per game and per accepted foul (Part 8: about 103 and 8.1);
* the computer's declines: declined divided by accepted plus declined (Part 8 section 6: 12 to 13 percent, a plausibility
  check of the rule, not a target) and offsetting flags per game (0.4 to 0.65);
* the mix: accepted per game for every foul ID;
* the clock and the timeouts with penalties on (the bands of design 5.7 still hold);
* the properties: every period ends at 0 with no negative clock, the extras record is valid at the end, the statistics'
  penalty counts equal the accepted events, never a winner missing, the redraw fallbacks and the play-noise net at 0.

Usage: <venv python> game\\tools\\soaks\\calibrate_penalties_sx3.py <games> [<processes>] [<first seed>]
Writes its report to work\\soaks\\calibrate_penalties_sx3_<games>.txt and prints it.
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
ACCEPTED = ("accepted", "major", "on the try")
DECLINED = ("declined", "not offered")


def _setup():
    for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests")):
        if path not in sys.path:
            sys.path.insert(0, path)
    sys.modules["numpy"] = None


def play_batch(seeds):
    _setup()
    from nflrig import RecordingRules, sim_game
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for seed in seeds:
            rules = RecordingRules(penalties_on=True)
            rig, engine, rules, result = sim_game(Path(tmp) / ("g%d" % seed), seed, rules=rules)
            events = list(rules.penalty.events)
            plays = {}
            for quarter, _ in engine.steps:
                plays[quarter] = plays.get(quarter, 0) + 1
            problems = []
            x = engine.s.extras
            try:
                x.check()
            except ValueError as exc:
                problems.append("the extras record: %s" % exc)
            if any(left < 0 for _, left, _ in rules.lefts):
                problems.append("a negative clock")
            for quarter, counter, left in rules.periods:
                if left != 0:
                    problems.append("period %d ended at %d seconds" % (quarter, left))
            accepted = [e for e in events if e[1] in ACCEPTED]
            for side in (1, 2):
                if x.flags[side - 1] != sum(1 for e in accepted if e[3] == side):
                    problems.append("the statistics count %d penalties of side %d, the events %d"
                                    % (x.flags[side - 1], side, sum(1 for e in accepted if e[3] == side)))
            if rig.rnd.fallbacks:
                problems.append("a redraw ran out")
            if result.scores is None or result.scores[0] == result.scores[1]:
                problems.append("no winner")
            out.append({"seed": seed, "events": events, "plays": plays, "timeouts": len(rules.timeouts),
                        "yards": sum(x.flag_yards), "problems": problems, "noise_net": engine.noise_net,
                        "overtime": engine.s.overtime})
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
    lines = ["# calibration of the penalties (SX.3), %d games, seeds %d to %d" % (games, first, first + games - 1)]
    lines.append("# values: rate scale %.3f, grounding %d per 10,000 sacks, second foul 1 in %d"
                 % (T.PENALTY_RATE_SCALE, T.GROUNDING_PER_10000_SACKS, T.SECOND_FOUL_CHANCE))
    accepted = [sum(1 for e in g["events"] if e[1] in ACCEPTED) for g in results]
    declined = [sum(1 for e in g["events"] if e[1] in DECLINED) for g in results]
    pre = [sum(1 for e in g["events"] if e[1] in ACCEPTED and e[5]) for g in results]
    offset = [sum(1 for e in g["events"] if e[1] == "offset") for g in results]
    mean_accepted = statistics.mean(accepted)
    share_declined = sum(declined) / max(1, sum(declined) + sum(accepted))
    share_pre = sum(pre) / max(1, sum(accepted))
    yards = statistics.mean(g["yards"] for g in results)
    lines.append("accepted fouls per game: %.2f (band %s), standard deviation %.2f, min %d, max %d"
                 % (mean_accepted, T.TARGET_ACCEPTED_FOULS_PER_GAME, statistics.pstdev(accepted), min(accepted),
                    max(accepted)))
    lines.append("  before the snap: %.1f percent (band %s)" % (100 * share_pre,
                                                                 tuple(100 * v for v in T.TARGET_PRE_SNAP_SHARE)))
    lines.append("  penalty yards per game %.1f, per accepted foul %.2f" % (yards, yards / max(0.01, mean_accepted)))
    lines.append("declined (accepted plus declined): %.1f percent (plausibility %s)"
                 % (100 * share_declined, tuple(100 * v for v in T.TARGET_DECLINED_SHARE)))
    lines.append("offsetting flags per game: %.2f" % statistics.mean(offset))
    kinds = {}
    for g in results:
        for e in g["events"]:
            kinds.setdefault(e[1], 0)
            kinds[e[1]] += 1
    lines.append("events: " + ", ".join("%s %d" % (k, v) for k, v in sorted(kinds.items())))
    mix = {}
    declines = {}
    for g in results:
        for e in g["events"]:
            if e[1] in ACCEPTED:
                mix[e[2]] = mix.get(e[2], 0) + 1
            if e[1] in DECLINED:
                declines[e[2]] = declines.get(e[2], 0) + 1
    lines.append("accepted per game by foul (declined per game):")
    for foul_id in sorted(set(mix) | set(declines)):
        lines.append("  %s %.3f (%.3f)" % (foul_id, mix.get(foul_id, 0) / games, declines.get(foul_id, 0) / games))
    per_quarter = {q: [g["plays"].get(q, 0) for g in results] for q in (1, 2, 3, 4)}
    regulation = [n for q in (1, 2, 3, 4) for n in per_quarter[q]]
    mean_all = statistics.mean(regulation)
    means = {q: statistics.mean(per_quarter[q]) for q in per_quarter}
    extra = (means[2] + means[4]) / 2 - (means[1] + means[3]) / 2
    lines.append("with penalties on: counted plays per regulation quarter %.2f (band %s), quarters 2 and 4 carry %.2f "
                 "more (band %s), %.2f seconds per counted play (band %s)"
                 % (mean_all, T.TARGET_PLAYS_PER_QUARTER, extra, T.TARGET_LATE_QUARTER_EXTRA, 900 / mean_all,
                    T.TARGET_SECONDS_PER_PLAY))
    lines.append("  by quarter: " + ", ".join("Q%d %.2f" % (q, means[q]) for q in (1, 2, 3, 4)))
    by_quarter = {}
    for g in results:
        for e in g["events"]:
            if e[1] in ACCEPTED:
                by_quarter[min(e[0], 5)] = by_quarter.get(min(e[0], 5), 0) + 1
    total = max(1, sum(by_quarter.values()))
    lines.append("  accepted fouls by quarter (Part 8: 21, 30, 23, 25, overtime 0.5 percent): "
                 + ", ".join("%s %.1f" % ("OT" if q == 5 else "Q%d" % q, 100 * by_quarter.get(q, 0) / total)
                             for q in (1, 2, 3, 4, 5)))
    lines.append("charged timeouts per team per game: %.2f; games with overtime: %d"
                 % (statistics.mean(g["timeouts"] for g in results) / 2, sum(1 for g in results if g["overtime"])))
    problems = [(g["seed"], p) for g in results for p in g["problems"]]
    noise = sum(g["noise_net"] for g in results)
    lines.append("property problems: %d; play-noise safety net: %d" % (len(problems), noise))
    for seed, problem in problems[:20]:
        lines.append("  seed %d: %s" % (seed, problem))
    in_band = T.TARGET_ACCEPTED_FOULS_PER_GAME[0] <= mean_accepted <= T.TARGET_ACCEPTED_FOULS_PER_GAME[1]
    clock_ok = (T.TARGET_PLAYS_PER_QUARTER[0] <= mean_all <= T.TARGET_PLAYS_PER_QUARTER[1]
                and T.TARGET_SECONDS_PER_PLAY[0] <= 900 / mean_all <= T.TARGET_SECONDS_PER_PLAY[1])
    lines.append("RESULT: %s" % ("PASS" if in_band and clock_ok and not problems and not noise else "FAIL"))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(REPORTS, "calibrate_penalties_sx3_%d.txt" % games), "w", encoding="utf-8",
              newline="\n") as handle:
        handle.write(text)
    print(text, end="")
    return 0 if "PASS" in lines[-1] else 1


if __name__ == "__main__":
    sys.exit(main())
