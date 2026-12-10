"""What one Franchise week and one Franchise season cost in computer time today (C0.3; college-04 CF-93; the baseline for C2.5).

The whole program on the Franchise test rig (tests\\frrig.py: the N. F. L. rules, a franchise in memory, the real season engine, the
weekly preparation with its news, trades, injuries and to-do list, the league's store), the player's game replaced by the rig's
stand-in score, as the tests of the weeks do. So the figures are the cost of the league's work; the player's own game is a whole
game of the engine and costs what measure_game_time.py `fast` says (about 0.2 s). Each call of `weekly.prepare` (the preparation of one
week: news, the computer teams' trades, injuries, the to-do list) is timed; the league's saves are timed too (FranchiseStore.save).

Usage (from the game folder, 64-bit environment, nothing else running):
    py -I tools\\soaks\\measure_week_time.py [<seasons>]
The report is written to work\\soaks\\measure_week_time.txt and printed.
"""
import os
import statistics
import sys
import tempfile
import time
from pathlib import Path

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")
os.makedirs(REPORTS, exist_ok=True)
for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests")):
    if path not in sys.path:
        sys.path.insert(0, path)
sys.modules["numpy"] = None

SEASONS = int(sys.argv[1]) if len(sys.argv) > 1 else 3


def main() -> None:
    scratch = Path(tempfile.mkdtemp(prefix="cfb-week-time-"))
    os.environ["CFB_DATA_DIR"] = str(scratch / "player")
    from frrig import COACH_AND_TEAM, WANT_FRANCHISE, enter_until, franchise_rig, run_until   # noqa: E402
    from drrig import at_stage                                                               # noqa: E402
    from cfb.extras.franchise import weekly                                                  # noqa: E402
    from cfb.extras.franchise.store import FranchiseStore                                    # noqa: E402

    prepares = []
    saves = []
    real_prepare = weekly.prepare
    real_save = FranchiseStore.save

    def timed_prepare(p, league, week):
        started = time.perf_counter()
        try:
            return real_prepare(p, league, week)
        finally:
            prepares.append((week, time.perf_counter() - started))

    def timed_save(self, *args, **kwargs):
        started = time.perf_counter()
        try:
            return real_save(self, *args, **kwargs)
        finally:
            saves.append(time.perf_counter() - started)

    weekly.prepare = timed_prepare
    FranchiseStore.save = timed_save
    rows = []
    for season in range(SEASONS):
        prepares.clear()
        saves.clear()
        folder = scratch / f"s{season}"
        folder.mkdir()
        started = time.perf_counter()
        rig = franchise_rig(folder, WANT_FRANCHISE + COACH_AND_TEAM, seed=season + 1,
                            policy=enter_until(lambda: at_stage(1)(rig)))
        built = time.perf_counter() - started
        run_until(rig)
        total = time.perf_counter() - started
        weeks = sorted(prepares)
        mean_prepare = statistics.mean(t for _, t in weeks) if weeks else 0.0
        worst = max(weeks, key=lambda wt: wt[1]) if weeks else (0, 0.0)
        rows.append((season + 1, built, total, len(weeks), mean_prepare, worst, len(saves),
                     statistics.mean(saves) if saves else 0.0))
    lines = [f"# measure_week_time, {SEASONS} seasons from seed 1 (the rig's stand-in for the player's game; the rig itself is part of the time)",
             "season  rig built  whole regular season  weeks prepared  mean prepare  slowest prepare  store saves  mean save"]
    for season, built, total, count, mean_prepare, worst, nsaves, mean_save in rows:
        lines.append(f"{season:>6}  {built:7.2f} s  {total:17.2f} s  {count:14}  {mean_prepare * 1000:9.1f} ms  "
                     f"week {worst[0]:>2} {worst[1] * 1000:7.1f} ms  {nsaves:11}  {mean_save * 1000:6.1f} ms")
    lines.append(f"one regular season of the league's work: mean {statistics.mean(r[2] for r in rows):.2f} s over {len(rows)} seasons "
                 f"(about {statistics.mean(r[2] for r in rows) / 16 * 1000:.0f} ms a week with the rig's overhead)")
    report = "\n".join(lines)
    print(report)
    with open(os.path.join(REPORTS, "measure_week_time.txt"), "w", encoding="utf-8") as handle:
        handle.write(report + "\n")


if __name__ == "__main__":
    main()
