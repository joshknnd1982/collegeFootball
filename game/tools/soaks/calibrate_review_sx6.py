"""Calibrate the ruling model, the booth reviews and the coaches' challenges of the N. F. L. rules mode (cfb only, rule 0.13;
NFL_EXTRAS_DESIGN 6.1, 6.2, 6.4; NX2's done-when).

The model is game/tools/soaks/calibrate_qb_sx5.py: seeded whole games with both sides played by the computer (game/tests/nflrig.py SimEngine
with RecordingRules, penalties, onside kicks, quarterback runs and challenges on), the real engine, the real NflRules, the fast
virtual clock. It reports:
* the rulings per game by aspect (plain, close, wrong), the hints, how many were reviewed;
* the coaches' challenges per team per game (NFL 0.24 to 0.28, tuning.TARGET_COACH_CHALLENGES_PER_TEAM_GAME) and the share that
  changed the ruling (NFL 38 to 52 percent), by aspect and by the side that had the ball (NFL: 30 percent offense, 70 percent
  defense), and how many team-games had 0, 1, 2 and 3;
* the replay official's reviews per game (NFL about 0.65) and the share that changed the ruling (NFL 74 to 78 percent);
* the earlier bands with challenges on: accepted fouls per game, the clock, the timeouts, the onside kicks, the quarterback runs;
* the properties: at most 3 challenges a team and a third only after a success, a time out in hand, only plays a coach may
  challenge, every period ends at 0, the extras record is valid, the redraw fallbacks and the play-noise net at 0, a winner.

Usage: <venv python> game\\tools\\soaks\\calibrate_review_sx6.py <games> [<processes>] [<first seed>]
Writes its report to work\\soaks\\calibrate_review_sx6_<games>.txt and prints it.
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


def _setup():
    for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests")):
        if path not in sys.path:
            sys.path.insert(0, path)
    sys.modules["numpy"] = None


def play_batch(seeds):
    _setup()
    from nflrig import RecordingRules, sim_game
    from cfb.extras import review as RV
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for seed in seeds:
            rules = RecordingRules(penalties_on=True, onside_on=True, qb_on=True, challenges_on=True)
            rig, engine, rules, result = sim_game(Path(tmp) / ("g%d" % seed), seed, rules=rules)
            x = engine.s.extras
            problems = []
            try:
                x.check()
            except ValueError as exc:
                problems.append("the extras record: %s" % exc)
            events = list(rules.review.events)
            for side in (1, 2):
                mine = [e for e in events if e[1] == "coach" and e[2] == side]
                if len(mine) > 3:
                    problems.append("side %d threw %d challenges" % (side, len(mine)))
                if len(mine) >= 3 and not any(e[5] == RV.REVERSED for e in mine[:2]):
                    problems.append("side %d threw a third challenge without a success" % side)
                if len(mine) != x.chal_used[side - 1]:
                    problems.append("side %d: %d events, record says %d" % (side, len(mine), x.chal_used[side - 1]))
            for quarter, who, side, category, wrong, outcome, ruled, reason, timeouts in events:
                if who == "coach" and (reason != "" or timeouts < 1 or quarter > 4):
                    problems.append("a coach challenged with reason %r, %d time outs, quarter %d" % (reason, timeouts, quarter))
                if who == "booth" and reason == "":
                    problems.append("the replay official reviewed a coach's play")
            for side in (1, 2):
                stats = engine.s.stats[side]
                if min(stats.pass_attempts, stats.completions, stats.running_plays, stats.fumbles_lost, stats.first_downs) < 0:
                    problems.append("a negative statistic of side %d" % side)
                if stats.completions > stats.pass_attempts:
                    problems.append("more completions than attempts, side %d" % side)
            if any(left < 0 for _, left, _ in rules.lefts):
                problems.append("a negative clock")
            for quarter, counter, left in rules.periods:
                if left != 0:
                    problems.append("period %d ended at %d seconds" % (quarter, left))
            if rules.review.replaying:
                problems.append("a corrected end point was never reached")
            flows = list(rules.penalty.events)
            accepted = [e for e in flows if e[1] in ACCEPTED]
            if rig.rnd.fallbacks:
                problems.append("a redraw ran out")
            legal_tie = (engine.s.overtime == 1 and engine.s.extras.left == 0 and not engine.s.extras.postseason)   # SX.12: Rule 16
            if result.scores is None or (result.scores[0] == result.scores[1] and not legal_tie):
                problems.append("no winner")
            plays = {}
            for quarter, _ in engine.steps:
                plays[quarter] = plays.get(quarter, 0) + 1
            qb_events = list(rules.qb.events)
            out.append({"seed": seed, "events": events, "rulings": list(rules.review.rulings), "plays": plays,
                        "accepted": len(accepted), "timeouts": len(rules.timeouts), "onsides": len(rules.onsides),
                        "qb": [e for e in qb_events if e[2] in DESIGNED], "problems": problems,
                        "noise_net": engine.noise_net, "outcomes": len(engine.outcomes),
                        "used": list(x.chal_used), "won": list(x.chal_won)})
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
    lines = ["# calibration of the ruling model, booth reviews and challenges (SX.6), %d games, seeds %d to %d"
             % (games, first, first + games - 1)]
    lines.append("# values: rates (wrong, close per 1000) %s; clear and obvious %d percent; hint %d and %d percent; booth on a close "
                 "ruling %d percent; computer's flag %d percent after a strong hint, %d after a close one"
                 % (T.RULING_RATES, T.RULING_CLEAR_PERCENT, T.HINT_STRONG_PERCENT, T.HINT_CLOSE_PERCENT,
                    T.BOOTH_CLOSE_PERCENT, T.COMPUTER_CHALLENGE_STRONG_PERCENT, T.COMPUTER_CHALLENGE_CLOSE_PERCENT))
    rulings = [r for g in results for r in g["rulings"]]
    by = {}
    for quarter, category, wrong, close, hint, reason in rulings:
        row = by.setdefault(category, [0, 0, 0, 0, 0])
        row[0] += 1
        row[1] += 1 if wrong else 0
        row[2] += 1 if close else 0
        row[3] += 1 if hint else 0
        row[4] += 1 if reason else 0
    lines.append("rulings per game: %.2f (of %.1f end points a game); wrong %.3f, close %.3f, hinted %.3f, a booth play %.2f"
                 % (len(rulings) / games, statistics.mean(g["outcomes"] for g in results),
                    sum(1 for r in rulings if r[2]) / games, sum(1 for r in rulings if r[3]) / games,
                    sum(1 for r in rulings if r[4]) / games, sum(1 for r in rulings if r[5]) / games))
    for category, (n, wrong, close, hint, booth) in sorted(by.items()):
        lines.append("  %s: %d rulings (%.2f a game), wrong %d (%.2f percent), close %d (%.2f percent), hinted %d, booth plays %d"
                     % (category, n, n / games, wrong, 100 * wrong / n, close, 100 * close / n, hint, booth))
    events = [e for g in results for e in g["events"]]
    coach = [e for e in events if e[1] == "coach"]
    booth = [e for e in events if e[1] == "booth"]
    per_team = len(coach) / (2 * games)
    rev_coach = sum(1 for e in coach if e[5] == "reversed") / max(1, len(coach))
    lines.append("coach challenges per team per game: %.3f (band %s; NFL 0.24 to 0.28), changed the ruling %.1f percent (band %s; "
                 "NFL 38 to 52), reversed %d, confirmed %d, stood %d"
                 % (per_team, T.TARGET_COACH_CHALLENGES_PER_TEAM_GAME, 100 * rev_coach,
                    tuple(100 * v for v in T.TARGET_CHALLENGE_REVERSED), sum(1 for e in coach if e[5] == "reversed"),
                    sum(1 for e in coach if e[5] == "confirmed"), sum(1 for e in coach if e[5] == "stands")))
    cats = {}
    for e in coach:
        row = cats.setdefault(e[3], [0, 0])
        row[0] += 1
        row[1] += 1 if e[5] == "reversed" else 0
    lines.append("  by aspect: " + "; ".join("%s %d (%.0f percent reversed)" % (c, n, 100 * r / n)
                                              for c, (n, r) in sorted(cats.items())))
    spread = {0: 0, 1: 0, 2: 0, 3: 0}
    for g in results:
        for side in (0, 1):
            spread[min(3, g["used"][side])] += 1
    total = 2 * games
    lines.append("  team-games with 0, 1, 2, 3 challenges: " + ", ".join("%.1f percent" % (100 * spread[k] / total) for k in range(4))
                 + " (NFL 77, 21, 2, 0.3)")
    by_quarter = {q: sum(1 for e in coach if e[0] == q) for q in (1, 2, 3, 4)}
    lines.append("  by quarter: " + ", ".join("Q%d %.1f percent" % (q, 100 * n / max(1, len(coach))) for q, n in by_quarter.items())
                 + " (NFL 22, 24, 27, 28)")
    rev_booth = sum(1 for e in booth if e[5] == "reversed") / max(1, len(booth))
    lines.append("replay official reviews per game: %.3f (band %s; NFL about 0.65), changed the ruling %.1f percent (band %s; NFL "
                 "74 to 78), reversed %d, confirmed %d, stood %d"
                 % (len(booth) / games, T.TARGET_BOOTH_PER_GAME, 100 * rev_booth,
                    tuple(100 * v for v in T.TARGET_BOOTH_REVERSED), sum(1 for e in booth if e[5] == "reversed"),
                    sum(1 for e in booth if e[5] == "confirmed"), sum(1 for e in booth if e[5] == "stands")))
    lines.append("  by reason: " + ", ".join("%s %d" % (r, sum(1 for e in booth if e[7] == r)) for r in ("booth", "warning", "overtime")))
    per_quarter = {q: [g["plays"].get(q, 0) for g in results] for q in (1, 2, 3, 4)}
    regulation = [n for q in (1, 2, 3, 4) for n in per_quarter[q]]
    mean_all = statistics.mean(regulation)
    means = {q: statistics.mean(per_quarter[q]) for q in per_quarter}
    extra = (means[2] + means[4]) / 2 - (means[1] + means[3]) / 2
    accepted = statistics.mean(g["accepted"] for g in results)
    onsides = statistics.mean(g["onsides"] for g in results)
    designed = [e for g in results for e in g["qb"]]
    lines.append("with challenges on: counted plays per regulation quarter %.2f (band %s), quarters 2 and 4 carry %.2f more (band "
                 "%s), %.2f seconds per counted play (band %s)"
                 % (mean_all, T.TARGET_PLAYS_PER_QUARTER, extra, T.TARGET_LATE_QUARTER_EXTRA, 900 / mean_all,
                    T.TARGET_SECONDS_PER_PLAY))
    lines.append("accepted fouls per game %.2f (band %s), charged timeouts per team per game %.2f (target %.2f), onside kicks per game "
                 "%.3f (band %s), designed quarterback runs per team per game %.3f (band %s)"
                 % (accepted, T.TARGET_ACCEPTED_FOULS_PER_GAME, statistics.mean(g["timeouts"] for g in results) / 2,
                    T.TARGET_TIMEOUTS_PER_TEAM_GAME, onsides, T.TARGET_ONSIDE_PER_GAME, len(designed) / (2 * games),
                    T.TARGET_QB_DESIGNED_PER_TEAM_GAME))
    problems = [(g["seed"], p) for g in results for p in g["problems"]]
    noise = sum(g["noise_net"] for g in results)
    lines.append("property problems: %d; play-noise safety net: %d" % (len(problems), noise))
    for seed, problem in problems[:20]:
        lines.append("  seed %d: %s" % (seed, problem))

    def inside(value, band):
        return band[0] <= value <= band[1]

    ok = (inside(per_team, T.TARGET_COACH_CHALLENGES_PER_TEAM_GAME) and inside(rev_coach, T.TARGET_CHALLENGE_REVERSED)
          and inside(len(booth) / games, T.TARGET_BOOTH_PER_GAME) and inside(rev_booth, T.TARGET_BOOTH_REVERSED)
          and inside(accepted, T.TARGET_ACCEPTED_FOULS_PER_GAME) and inside(mean_all, T.TARGET_PLAYS_PER_QUARTER)
          and inside(900 / mean_all, T.TARGET_SECONDS_PER_PLAY) and not problems and not noise)
    lines.append("RESULT: %s" % ("PASS" if ok else "FAIL"))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(REPORTS, "calibrate_review_sx6_%d.txt" % games), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text, end="")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
