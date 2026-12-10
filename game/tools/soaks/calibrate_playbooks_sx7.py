"""Calibrate the playbooks of the N. F. L. rules mode: the balance test (written for the NFL game's Franchise, kept for College Football; NFL_EXTRAS_DESIGN 10.3; NX5's done-when).

Seeded whole games with both sides played by the computer (game/tests/nflrig.py SimEngine with RecordingRules, every extra on), the
real engine, the real NflRules, the fast virtual clock. One style plays offense AND defense on one side and Classic (the original's
plays) on the other; the style takes side 1 in the games with an even seed and side 2 in the odd ones, so the side that receives the
opening kick-off does not matter. Reported per style:
* the share of the games the style won (design 10.3: 45 to 55 percent; tuning.TARGET_PLAYBOOK_WIN) with its standard error, the
  points for and against a game, and the same for Classic against Classic (the control);
* the calls of the style's offense by family against its designed mix (playbook_data.MASS) and the mean yards a play of each family;
* the properties: the extras record is valid, no redraw ran out, the play-noise net stayed at 0, a winner every game, every call
  an ID of the catalog and of the style.

Usage: <venv python> game\\tools\\soaks\\calibrate_playbooks_sx7.py <games per style> [<processes>] [<first seed>] [<style keys, or classic>...]
Writes its report to work\\soaks\\calibrate_playbooks_sx7_<games>.txt and prints it.
"""
import multiprocessing
import math
import os
import statistics
import sys
import tempfile
from pathlib import Path

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")      # the reports go into the gitignored work folder
os.makedirs(REPORTS, exist_ok=True)
STYLES = ("pro", "west", "air", "power", "zone", "option", "pressure")


def _setup():
    for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests")):
        if path not in sys.path:
            sys.path.insert(0, path)
    sys.modules["numpy"] = None
    strength = os.environ.get("SX7_STRENGTH")            # a tuning run: the situation percents' strength (tuning.PB_SITUATION_STRENGTH)
    if strength is not None:
        from cfb.extras import tuning
        tuning.PB_SITUATION_STRENGTH = int(strength)


def play_batch(job):
    style, seeds = job
    _setup()
    from nflrig import RecordingRules, sim_game
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for seed in seeds:
            mine = (style, style)
            classic = ("classic", "classic")
            side = 1 if seed % 2 == 0 else 2
            forced = (mine, classic) if side == 1 else (classic, mine)
            rules = RecordingRules(penalties_on=True, onside_on=True, qb_on=True, challenges_on=True, playbooks_on=True)
            rules.forced = forced
            rig, engine, rules, result = sim_game(Path(tmp) / ("g%d" % seed), seed, rules=rules)
            x = engine.s.extras
            problems = []
            try:
                x.check()
            except ValueError as exc:
                problems.append("the extras record: %s" % exc)
            if rig.rnd.fallbacks:
                problems.append("a redraw ran out")
            if result.scores is None or result.scores[0] == result.scores[1]:
                problems.append("no winner")
            events = rules.books.events
            from cfb.extras import playbook_data as D
            for _side, off_id, def_id, *_rest in events:
                if off_id and off_id not in D.PLAYS or def_id and def_id not in D.PLAYS:
                    problems.append("a call that is not in the catalog: %r %r" % (off_id, def_id))
            style_points, other_points = (result.scores[side - 1], result.scores[2 - side])
            out.append({"style": style, "seed": seed, "side": side, "for": style_points, "against": other_points,
                        "events": events, "problems": problems, "noise_net": engine.noise_net})
    return out


def main() -> int:
    games = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    processes = int(sys.argv[2]) if len(sys.argv) > 2 else max(1, (os.cpu_count() or 2) - 1)
    first = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    styles = tuple(sys.argv[4:]) or ("classic",) + STYLES
    seeds = list(range(first, first + games))
    jobs = [(style, seeds[i::processes]) for style in styles for i in range(processes)]
    with multiprocessing.Pool(processes) as pool:
        results = [game for batch in pool.map(play_batch, jobs, chunksize=1) for game in batch]
    _setup()
    from cfb.extras import playbook_data as D
    from cfb.extras import tuning as T
    lines = ["# calibration of the playbooks (SX.7), %d games per style, seeds %d to %d, one style (offense and defense) against "
             "Classic, the side alternating" % (games, first, first + games - 1)]
    ok = True
    for style in styles:
        mine = [g for g in results if g["style"] == style]
        wins = sum(1 for g in mine if g["for"] > g["against"])
        share = wins / len(mine)
        error = math.sqrt(share * (1 - share) / len(mine))
        low, high = T.TARGET_PLAYBOOK_WIN
        inside = low <= share <= high
        if style != "classic":
            ok = ok and inside
        lines.append("%-9s wins %.1f percent (+-%.1f, band %d to %d percent)%s, points %.2f for and %.2f against a game"
                     % (style, 100 * share, 100 * error, 100 * low, 100 * high, "" if inside or style == "classic" else " OUT",
                        statistics.mean(g["for"] for g in mine), statistics.mean(g["against"] for g in mine)))
        if style == "classic":
            continue
        calls = [e for g in mine for e in g["events"] if e[0] == g["side"]]
        by = {}
        for _side, off_id, def_id, family, d_family, kind, yards in calls:
            if family == 0:                                   # a kick-off's return
                continue
            row = by.setdefault(family, [0, 0])
            row[0] += 1
            row[1] += yards
        total = sum(n for n, _ in by.values())
        classic_calls = [e for g in mine for e in g["events"] if e[0] != g["side"]]
        cby = {}
        for _side, off_id, def_id, family, d_family, kind, yards in classic_calls:
            if family == 0:
                continue
            row = cby.setdefault(family, [0, 0])
            row[0] += 1
            row[1] += yards
        ctotal = sum(n for n, _ in cby.values())
        lines.append("   offense calls %.1f a game; by family (share, mean yards; Classic's own on the other side in brackets): %s"
                     % (total / len(mine), "; ".join(
                         "%d %.0f%% %.2f (%.0f%% %.2f)" % (f, 100 * by[f][0] / total, by[f][1] / by[f][0],
                                                          100 * cby.get(f, [0, 0])[0] / ctotal,
                                                          cby[f][1] / cby[f][0] if f in cby else float("nan"))
                         for f in sorted(by) if f <= 5)))
        designed = D.MASS[D.STYLE_BY_KEY[style].code]
        lines.append("   designed mix: %s" % ", ".join("%d %d%%" % (f, p) for f, p in designed.items()))
        quarterback = sum(n for f, (n, _) in by.items() if f > 5)
        lines.append("   quarterback runs %.2f a game" % (quarterback / len(mine)))
    problems = [(g["style"], g["seed"], p) for g in results for p in g["problems"]]
    noise = sum(g["noise_net"] for g in results)
    lines.append("property problems: %d; play-noise safety net: %d" % (len(problems), noise))
    for style, seed, problem in problems[:20]:
        lines.append("  %s seed %d: %s" % (style, seed, problem))
    ok = ok and not problems and not noise
    lines.append("RESULT: %s" % ("PASS" if ok else "FAIL"))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(REPORTS, "calibrate_playbooks_sx7_%d.txt" % games), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text, end="")
    return 0 if ok else 1


if __name__ == "__main__":
    multiprocessing.freeze_support()
    sys.exit(main())
