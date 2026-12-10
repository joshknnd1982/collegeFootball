"""Calibrate the quarterback runs of the N. F. L. rules mode (written for the NFL game's Franchise, kept for College Football; NFL_EXTRAS_DESIGN 7, NX3's done-when).

The model is game/tools/soaks/calibrate_onside_sx4.py: seeded whole games with both sides played by the computer (game/tests/nflrig.py
SimEngine with RecordingRules, penalties, onside kicks and quarterback runs on), the real engine, the real NflRules, the fast
virtual clock. It reports:
* the designed runs (sneak, keeper, draw) per team per game (NFL 1.29, tuning.TARGET_QB_DESIGNED_PER_TEAM_GAME), their mean
  yards (NFL 3.66, tuning.TARGET_QB_DESIGNED_YARDS) and by kind;
* the scrambles as a share of the drop-backs (design 7.1: about 5.4 percent) with their mean yards (NFL 7.67) and how many came
  from a sack and how many from an incompletion;
* a designed run on third or fourth and 1: the share that gave a first down or a touchdown (NFL 83.4 percent);
* the slides (share of the gains of 8 or more yards that did not score: 1 in 2 by the rule) and the late hits (P18);
* the earlier bands with quarterback runs on: accepted fouls per game, the clock, the timeouts and the onside kicks;
* the properties: the statistics equal the events (a penalty may erase a run), no run of 8 or more yards that scored slid, no
  slide cut a gain below 6, every period ends at 0, the extras record is valid at the end, the redraw fallbacks and the
  play-noise net at 0, a winner.

Usage: <venv python> game\\tools\\soaks\\calibrate_qb_sx5.py <games> [<processes>] [<first seed>]
Writes its report to work\\soaks\\calibrate_qb_sx5_<games>.txt and prints it.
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
DESIGNED = ("sneak", "keeper", "draw")
COUNTED = ("run", "touchdown", "safety", "two-point try")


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
            rules = RecordingRules(penalties_on=True, onside_on=True, qb_on=True)
            rig, engine, rules, result = sim_game(Path(tmp) / ("g%d" % seed), seed, rules=rules)
            x = engine.s.extras
            problems = []
            try:
                x.check()
            except ValueError as exc:
                problems.append("the extras record: %s" % exc)
            events = list(rules.qb.events)
            for side in (1, 2):             # a penalty that erased a run takes it from the statistics, never from the events
                if x.qb_runs[side - 1] > sum(1 for e in events if e[1] == side):
                    problems.append("more runs of side %d counted than happened" % side)
            for quarter, side, kind, yards, slid, down, to_go, outcome_kind, two in events:
                if slid and yards < 6:
                    problems.append("a slide left %d yards" % yards)
                if kind == "sneak" and slid:
                    problems.append("a sneak slid")
            if any(left < 0 for _, left, _ in rules.lefts):
                problems.append("a negative clock")
            for quarter, counter, left in rules.periods:
                if left != 0:
                    problems.append("period %d ended at %d seconds" % (quarter, left))
            flows = list(rules.penalty.events)
            accepted = [e for e in flows if e[1] in ACCEPTED]
            if rig.rnd.fallbacks:
                problems.append("a redraw ran out")
            if result.scores is None or result.scores[0] == result.scores[1]:
                problems.append("no winner")
            plays = {}
            for quarter, _ in engine.steps:
                plays[quarter] = plays.get(quarter, 0) + 1
            dropbacks = sum(1 for o in engine.outcomes if o.offense_play in (3, 4, 5) and not o.two_point_try)
            out.append({"seed": seed, "events": events, "dropbacks": dropbacks, "counted": sum(x.qb_runs),
                        "yards_counted": sum(x.qb_yards), "eligible": rules.qb.eligible, "slides": list(rules.qb.slides),
                        "late_hits": rules.qb.late_hits, "flows": flows, "plays": plays, "accepted": len(accepted),
                        "timeouts": len(rules.timeouts), "onsides": len(rules.onsides), "problems": problems,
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
    lines = ["# calibration of the quarterback runs (SX.5), %d games, seeds %d to %d" % (games, first, first + games - 1)]
    lines.append("# values: computer sneak %s on third or fourth and %d or fewer, otherwise 1 in %d each for a keeper and a draw; "
                 "scramble from a sack %d percent, from an incompletion %d percent; slide 1 in %d from %d yards, cut %s; "
                 "late hit 1 in %d" % (T.QB_COMPUTER_SNEAK, T.QB_COMPUTER_SHORT, T.QB_COMPUTER_OTHER_ONE_IN,
                                        T.QB_SCRAMBLE_FROM_SACK, T.QB_SCRAMBLE_FROM_INCOMPLETE, T.QB_SLIDE_ONE_IN,
                                        T.QB_SLIDE_MIN_YARDS, T.QB_SLIDE_CUT, T.QB_LATE_HIT_ONE_IN))
    events = [e for g in results for e in g["events"]]
    designed = [e for e in events if e[2] in DESIGNED]
    scrambles = [e for e in events if e[2] == "scramble"]
    per_team = len(designed) / (2 * games)
    mean_designed = statistics.mean(e[3] for e in designed) if designed else 0.0
    lines.append("designed runs per team per game: %.3f (band %s; NFL 1.29), mean yards %.2f (band %s; NFL 3.66)"
                 % (per_team, T.TARGET_QB_DESIGNED_PER_TEAM_GAME, mean_designed, T.TARGET_QB_DESIGNED_YARDS))
    for kind in DESIGNED:
        mine = [e for e in designed if e[2] == kind]
        lines.append("  %s: %.3f per team per game, %.2f yards" % (kind, len(mine) / (2 * games),
                                                                   statistics.mean(e[3] for e in mine) if mine else 0.0))
    dropbacks = sum(g["dropbacks"] for g in results)
    share = len(scrambles) / max(1, dropbacks)
    mean_scramble = statistics.mean(e[3] for e in scrambles) if scrambles else 0.0
    lines.append("scrambles: %.3f per team per game, %.2f percent of %d drop-backs (band %s), mean yards %.2f (band %s; NFL 7.67)"
                 % (len(scrambles) / (2 * games), 100 * share, dropbacks,
                    tuple(100 * v for v in T.TARGET_QB_SCRAMBLE_SHARE), mean_scramble, T.TARGET_QB_SCRAMBLE_YARDS))
    short = [e for e in designed if e[5] in (3, 4) and e[6] == 1]
    won = [e for e in short if e[3] >= 1 or e[7] == "touchdown"]
    rate = len(won) / max(1, len(short))
    lines.append("a designed run on third or fourth and 1: %d of %d gave a first down or a touchdown = %.1f percent (band %s; "
                 "NFL 83.4)" % (len(won), len(short), 100 * rate, tuple(100 * v for v in T.TARGET_QB_SHORT_CONVERSION)))
    eligible = sum(g["eligible"] for g in results)
    cuts = [c for g in results for c in g["slides"]]
    hits = sum(g["late_hits"] for g in results)
    lines.append("slides: %d of %d gains of %d or more yards that did not score = %.1f percent (rule: 1 in %d), mean cut %.2f "
                 "yards, %.3f slides per game; late hits drawn %d (%.1f percent of the slides; rule: 1 in %d)"
                 % (len(cuts), eligible, T.QB_SLIDE_MIN_YARDS, 100 * len(cuts) / max(1, eligible), T.QB_SLIDE_ONE_IN,
                    statistics.mean(cuts) if cuts else 0.0, len(cuts) / games, hits, 100 * hits / max(1, len(cuts)),
                    T.QB_LATE_HIT_ONE_IN))
    late = {}
    for g in results:
        for e in g["flows"]:
            if e[2] == "P18":
                late[e[1]] = late.get(e[1], 0) + 1
    lines.append("unnecessary roughness (P18), all plays, by what became of it: "
                 + (", ".join("%s %d" % kv for kv in sorted(late.items())) or "none"))
    per_quarter = {q: [g["plays"].get(q, 0) for g in results] for q in (1, 2, 3, 4)}
    regulation = [n for q in (1, 2, 3, 4) for n in per_quarter[q]]
    mean_all = statistics.mean(regulation)
    means = {q: statistics.mean(per_quarter[q]) for q in per_quarter}
    extra = (means[2] + means[4]) / 2 - (means[1] + means[3]) / 2
    accepted = statistics.mean(g["accepted"] for g in results)
    onsides = statistics.mean(g["onsides"] for g in results)
    lines.append("with quarterback runs on: counted plays per regulation quarter %.2f (band %s), quarters 2 and 4 carry %.2f "
                 "more (band %s), %.2f seconds per counted play (band %s)"
                 % (mean_all, T.TARGET_PLAYS_PER_QUARTER, extra, T.TARGET_LATE_QUARTER_EXTRA, 900 / mean_all,
                    T.TARGET_SECONDS_PER_PLAY))
    lines.append("accepted fouls per game %.2f (band %s), charged timeouts per team per game %.2f, onside kicks per game %.3f "
                 "(band %s)" % (accepted, T.TARGET_ACCEPTED_FOULS_PER_GAME,
                                statistics.mean(g["timeouts"] for g in results) / 2, onsides, T.TARGET_ONSIDE_PER_GAME))
    problems = [(g["seed"], p) for g in results for p in g["problems"]]
    noise = sum(g["noise_net"] for g in results)
    lines.append("property problems: %d; play-noise safety net: %d" % (len(problems), noise))
    for seed, problem in problems[:20]:
        lines.append("  seed %d: %s" % (seed, problem))

    def inside(value, band):
        return band[0] <= value <= band[1]

    ok = (inside(per_team, T.TARGET_QB_DESIGNED_PER_TEAM_GAME) and inside(mean_designed, T.TARGET_QB_DESIGNED_YARDS)
          and inside(share, T.TARGET_QB_SCRAMBLE_SHARE) and inside(mean_scramble, T.TARGET_QB_SCRAMBLE_YARDS)
          and inside(rate, T.TARGET_QB_SHORT_CONVERSION) and inside(accepted, T.TARGET_ACCEPTED_FOULS_PER_GAME)
          and inside(mean_all, T.TARGET_PLAYS_PER_QUARTER) and inside(900 / mean_all, T.TARGET_SECONDS_PER_PLAY)
          and not problems and not noise)
    lines.append("RESULT: %s" % ("PASS" if ok else "FAIL"))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(REPORTS, "calibrate_qb_sx5_%d.txt" % games), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text, end="")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
