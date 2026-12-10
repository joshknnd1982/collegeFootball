"""Calibrate the onside kicks of the N. F. L. rules mode (written for the NFL game's Franchise, kept for College Football; NFL_EXTRAS_DESIGN 8, NX4's done-when).

The model is game/tools/soaks/calibrate_penalties_sx3.py: seeded whole games with both sides played by the computer (game/tests/nflrig.py
SimEngine with RecordingRules, penalties and onside kicks on), the real engine, the real NflRules, the fast virtual clock. It
reports:
* onside kicks tried per game, both teams (design 8.4 and 9 of the research: NFL 0.19 a game in 2024 and 2025, 0.14 in
  2026 to week 5; the target band is tuning.TARGET_ONSIDE_PER_GAME), all in the fourth quarter by the team behind;
* the share the kicking team recovered (design 8.3: 8 percent; the NFL 6.0 percent in 2024, 9.6 percent in 2025) and what
  the others did (the receivers fell on the ball, ran it back, scored);
* the kicks by the time left and by the deficit (the rules of design 8.4 are what the numbers should follow);
* the fouls of the kick (P24, P33: accepted and declined);
* the earlier bands with onside kicks on: accepted fouls per game (12.0 to 13.6), the clock (counted plays per quarter,
  seconds per counted play) and the timeouts;
* the properties: every kick in the fourth quarter by the team behind with at most 10:00 left, the statistics equal the
  events, every period ends at 0, the extras record is valid at the end, the redraw fallbacks and the play-noise net at 0.

Usage: <venv python> game\\tools\\soaks\\calibrate_onside_sx4.py <games> [<processes>] [<first seed>]
Writes its report to work\\soaks\\calibrate_onside_sx4_<games>.txt and prints it.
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
            rules = RecordingRules(penalties_on=True, onside_on=True)
            rig, engine, rules, result = sim_game(Path(tmp) / ("g%d" % seed), seed, rules=rules)
            x = engine.s.extras
            problems = []
            try:
                x.check()
            except ValueError as exc:
                problems.append("the extras record: %s" % exc)
            for quarter, kicking, left, lead, answer in rules.onsides:
                if quarter != 4 or lead >= 0 or left > 600:
                    problems.append("a kick in quarter %d, lead %d, %d seconds left" % (quarter, lead, left))
            if any(left < 0 for _, left, _ in rules.lefts):
                problems.append("a negative clock")
            for quarter, counter, left in rules.periods:
                if left != 0:
                    problems.append("period %d ended at %d seconds" % (quarter, left))
            events = list(rules.penalty.events)
            accepted = [e for e in events if e[1] in ACCEPTED]
            for side in (1, 2):
                if x.flags[side - 1] != sum(1 for e in accepted if e[3] == side):
                    problems.append("the statistics count %d penalties of side %d" % (x.flags[side - 1], side))
            if sum(x.onside_tried) > len(rules.onsides) or sum(x.onside_recovered) > sum(x.onside_tried):
                problems.append("the onside statistics do not fit the kicks")
            if rig.rnd.fallbacks:
                problems.append("a redraw ran out")
            if result.scores is None or result.scores[0] == result.scores[1]:
                problems.append("no winner")
            plays = {}
            for quarter, _ in engine.steps:
                plays[quarter] = plays.get(quarter, 0) + 1
            out.append({"seed": seed, "onsides": list(rules.onsides), "tried": sum(x.onside_tried),
                        "recovered": sum(x.onside_recovered), "events": events, "plays": plays,
                        "timeouts": len(rules.timeouts), "problems": problems, "noise_net": engine.noise_net})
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
    lines = ["# calibration of the onside kicks (SX.4), %d games, seeds %d to %d" % (games, first, first + games - 1)]
    lines.append("# values: distance %s, recovery %d percent, return %d in 100 (touchdown %d), the computer's rules %s"
                 % (T.ONSIDE_DISTANCE, T.ONSIDE_RECOVERY_PERCENT, T.ONSIDE_RETURN_IN_100, T.ONSIDE_TOUCHDOWN_IN_100,
                    T.ONSIDE_COMPUTER_RULES))
    kicks = [k for g in results for k in g["onsides"]]
    per_game = len(kicks) / games
    lines.append("onside kicks per game: %.3f (band %s), in %d of %d games"
                 % (per_game, T.TARGET_ONSIDE_PER_GAME, sum(1 for g in results if g["onsides"]), games))
    counts = {}
    for k in kicks:
        counts[k[4]] = counts.get(k[4], 0) + 1
    total = max(1, len(kicks))
    lines.append("results: " + ", ".join("%s %d (%.1f percent)" % (name, n, 100 * n / total)
                                         for name, n in sorted(counts.items())))
    tried = sum(g["tried"] for g in results)
    recovered = sum(g["recovered"] for g in results)
    lines.append("recovered by the kicking team (statistics, after fouls): %d of %d tried = %.1f percent (kept results %.1f "
                 "percent; band %s, design %d percent)"
                 % (recovered, tried, 100 * recovered / max(1, tried), 100 * counts.get("kept", 0) / total,
                    tuple(100 * v for v in T.TARGET_ONSIDE_RECOVERED), T.ONSIDE_RECOVERY_PERCENT))
    windows = ((0, 120, "last 2:00"), (120, 300, "2:00 to 5:00"), (300, 600, "5:00 to 10:00"))
    for low, high, name in windows:
        n = sum(1 for k in kicks if low < k[2] <= high)
        lines.append("  kicks with %s left: %d (%.1f percent of the kicks)" % (name, n, 100 * n / total))
    for name, low, high in (("trailing 1 to 8", 1, 8), ("trailing 9 to 16", 9, 16), ("trailing 17 or more", 17, 999)):
        n = sum(1 for k in kicks if low <= -k[3] <= high)
        lines.append("  %s: %d (%.1f percent)" % (name, n, 100 * n / total))
    fouls = {}
    for g in results:
        for e in g["events"]:
            if e[2] in ("P24", "P33") and e[1] in ACCEPTED + ("declined", "not offered"):
                fouls[(e[2], e[1])] = fouls.get((e[2], e[1]), 0) + 1
    lines.append("fouls P24 and P33 (accepted or declined, all kick-offs): "
                 + (", ".join("%s %s %d" % (a, b, n) for (a, b), n in sorted(fouls.items())) or "none"))
    accepted = [sum(1 for e in g["events"] if e[1] in ACCEPTED) for g in results]
    mean_accepted = statistics.mean(accepted)
    lines.append("accepted fouls per game: %.2f (band %s)" % (mean_accepted, T.TARGET_ACCEPTED_FOULS_PER_GAME))
    per_quarter = {q: [g["plays"].get(q, 0) for g in results] for q in (1, 2, 3, 4)}
    regulation = [n for q in (1, 2, 3, 4) for n in per_quarter[q]]
    mean_all = statistics.mean(regulation)
    means = {q: statistics.mean(per_quarter[q]) for q in per_quarter}
    extra = (means[2] + means[4]) / 2 - (means[1] + means[3]) / 2
    lines.append("with onside kicks on: counted plays per regulation quarter %.2f (band %s), quarters 2 and 4 carry %.2f "
                 "more (band %s), %.2f seconds per counted play (band %s)"
                 % (mean_all, T.TARGET_PLAYS_PER_QUARTER, extra, T.TARGET_LATE_QUARTER_EXTRA, 900 / mean_all,
                    T.TARGET_SECONDS_PER_PLAY))
    lines.append("charged timeouts per team per game: %.2f" % (statistics.mean(g["timeouts"] for g in results) / 2))
    problems = [(g["seed"], p) for g in results for p in g["problems"]]
    noise = sum(g["noise_net"] for g in results)
    lines.append("property problems: %d; play-noise safety net: %d" % (len(problems), noise))
    for seed, problem in problems[:20]:
        lines.append("  seed %d: %s" % (seed, problem))
    in_rate = T.TARGET_ONSIDE_PER_GAME[0] <= per_game <= T.TARGET_ONSIDE_PER_GAME[1]
    share = recovered / max(1, tried)
    in_share = T.TARGET_ONSIDE_RECOVERED[0] <= share <= T.TARGET_ONSIDE_RECOVERED[1]
    in_fouls = T.TARGET_ACCEPTED_FOULS_PER_GAME[0] <= mean_accepted <= T.TARGET_ACCEPTED_FOULS_PER_GAME[1]
    clock_ok = (T.TARGET_PLAYS_PER_QUARTER[0] <= mean_all <= T.TARGET_PLAYS_PER_QUARTER[1]
                and T.TARGET_SECONDS_PER_PLAY[0] <= 900 / mean_all <= T.TARGET_SECONDS_PER_PLAY[1])
    ok = in_rate and in_share and in_fouls and clock_ok and not problems and not noise
    lines.append("RESULT: %s" % ("PASS" if ok else "FAIL"))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(REPORTS, "calibrate_onside_sx4_%d.txt" % games), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text, end="")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
