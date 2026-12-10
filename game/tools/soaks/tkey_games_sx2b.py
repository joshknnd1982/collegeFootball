"""10,000 whole seeded games in which the player's T key is pressed at random moments (written for the NFL game's Franchise, kept for College Football; owner rule 0.22, PX SX.2b).

The rig and the property check are game/tests/tkeyrig.py (the suite runs 12 of these games in tests/test_nx_tkey_games.py): the real engine with
every switch of the N. F. L. rules on (penalties, onside kicks, quarterback runs, challenges, playbooks), both sides played by the computer, on
the fast virtual clock, and before a pause of the play the "player" presses T with a small chance, posted the way the window thread posts a key.
Checked over every game: the limits of N1 (never more timeouts in a half or an overtime unit than the rules allow, never two by one team in one
dead-ball period), never a timeout granted while the ball is live, the clock never negative, every period at 0, a winner, no redraw runs out.
It reports how often T was pressed, granted, refused and kept, and how many plays were withdrawn.

Usage: <venv python> -I game\\tools\\soaks\\tkey_games_sx2b.py <games> [<processes>] [<first seed>] [<press chance in 1000>]
Writes its report to work\\soaks\\tkey_games_sx2b_<games>.txt and prints it. Run it alone: nothing else beside it (a simulation).
"""
import multiprocessing
import os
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


def play_batch(args):
    seeds, press = args
    _setup()
    from tkeyrig import properties, sim_t_game
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for seed in seeds:
            rig, engine, rules, result = sim_t_game(Path(tmp) / ("g%d" % seed), seed, press)
            counts = {}
            for entry in rules.results:
                counts[entry] = counts.get(entry, 0) + 1
            out.append({"seed": seed, "presses": engine.presses, "withdrawn": engine.withdrawn_plays, "results": counts,
                        "timeouts": len(rules.timeouts), "problems": properties(rig, engine, rules, result)})
    return out


def main() -> int:
    games = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    processes = int(sys.argv[2]) if len(sys.argv) > 2 else max(1, (os.cpu_count() or 2) - 1)
    first = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    press = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    seeds = list(range(first, first + games))
    chunks = [(seeds[i::processes], press) for i in range(processes)]
    with multiprocessing.Pool(processes) as pool:
        results = [game for batch in pool.map(play_batch, chunks) for game in batch]
    totals = {}
    for game in results:
        for key, n in game["results"].items():
            totals[key] = totals.get(key, 0) + n
    lines = ["# the T key over %d whole games, seeds %d to %d, press chance %d in 1000 before a pause" % (games, first, first + games - 1, press)]
    lines.append("T pressed %.2f times a game; reached the rules %.2f; plays withdrawn %.2f; charged timeouts per team per game %.2f"
                 % (sum(g["presses"] for g in results) / games, sum(sum(g["results"].values()) for g in results) / games,
                    sum(g["withdrawn"] for g in results) / games, sum(g["timeouts"] for g in results) / games / 2))
    for key in sorted(totals):
        lines.append("  %-14s %d" % (key, totals[key]))
    problems = [(g["seed"], p) for g in results for p in g["problems"]]
    lines.append("property problems: %d" % len(problems))
    for seed, problem in problems[:30]:
        lines.append("  seed %d: %s" % (seed, problem))
    ok = not problems and totals.get("granted", 0) > 0 and totals.get("live kept", 0) > 0 and totals.get("refused", 0) > 0
    lines.append("RESULT: " + ("PASS" if ok else "FAIL"))
    text = "\n".join(lines)
    print(text)
    Path(REPORTS, "tkey_games_sx2b_%d.txt" % games).write_text(text + "\n", encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    multiprocessing.freeze_support()
    raise SystemExit(main())
