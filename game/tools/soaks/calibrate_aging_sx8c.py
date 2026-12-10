"""Calibrate the Franchise's aging, retirement and progression (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 5.4 C-F1, 6, 16 SX.8c C-F4).

    fast SEEDS SEASONS [PROCESSES]   SEEDS leagues of SEASONS seasons (game\\tools\\soaks\\sim_league_sx8c.py: the real stages 2 and 3, stand-ins for
                                     the draft, the cut and the four weeks of extra work). For every season: C-F1, the win spread of
                                     the 32 teams (the mean over the leagues must lie in 2.6 to 3.4), and C-F4, the league's mean
                                     rating (68 to 72), its mean age (25 to 28) and every position group's league mean (64 to 76),
                                     as the mean over the leagues and as the worst single league. Report:
                                     calibrate_aging_sx8c_fast_<seeds>x<seasons>.txt
                                     The report also has the retirement rate by age band and rating band over all the leagues
                                     (invariant I2).

Values that move are set from the environment so a run can try them without editing the code (FR_GROWTH=(4,2,1) FR_DECLINE=... ); the
final values are written into extras\\tuning.py with their history. Set SX8C_TAG=name to add a suffix to the report's name.
Usage: <venv python> game\\tools\\soaks\\calibrate_aging_sx8c.py MODE ...
"""
import multiprocessing
import os
import statistics
import sys
import time

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")      # the reports go into the gitignored work folder
os.makedirs(REPORTS, exist_ok=True)
OVERRIDES = ("FR_RETIRE_PER_YEAR", "FR_RETIRE_PER_POINT", "FR_PEAK", "FR_GROWTH", "FR_IN_WINDOW", "FR_DECLINE", "FR_PROGRESS_NOISE",
             "FR_SHIFT_PER_SD", "FR_SHIFT_MAX", "FR_SPREAD_FLOOR", "FR_PLAYOFF_PER_SD", "FR_TEAM_LEVEL_LOW", "FR_TEAM_LEVEL_SPAN",
             "FR_FILL_RATING", "FR_FILL_RATING_SMALL", "FR_ROOKIE_POTENTIAL_SHARES")
BAND_WIN, BAND_RATING, BAND_AGE, BAND_GROUP = (2.6, 3.4), (68.0, 72.0), (25.0, 28.0), (64.0, 76.0)
GROUPS = ("RB", "WR", "QB", "DL", "LB", "CB", "S", "RET", "K", "P")


def _setup():
    for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests"), HERE):
        if path not in sys.path:
            sys.path.insert(0, path)
    sys.modules["numpy"] = None
    from cfb.extras import tuning
    for name in OVERRIDES:
        value = os.environ.get(name)
        if value is not None:
            setattr(tuning, name, eval(value))              # a number, a tuple or a dict written on the command line


def fast_batch(job):
    seeds, seasons = job
    _setup()
    import sim_league_sx8c as sim
    return [sim.run_seed(seed, seasons) for seed in seeds]


def inside(value, band):
    return band[0] <= value <= band[1]


def run_fast(seeds, seasons, processes):
    t0 = time.time()
    jobs = [([seed], seasons) for seed in range(seeds)]
    rows = []
    with multiprocessing.Pool(processes) as pool:
        for batch in pool.imap_unordered(fast_batch, jobs):
            rows.extend(batch)
    lines = ["the fast run with the real stages 2 and 3: %d leagues x %d seasons (the draft, the cut and the extra work are stand-ins)" % (seeds, seasons),
             "bands: win sd %.1f to %.1f (mean over leagues), mean rating %.0f to %.0f, mean age %.0f to %.0f, each group's mean %.0f to %.0f" % (
                 BAND_WIN + BAND_RATING + BAND_AGE + BAND_GROUP),
             "season  win sd (mean, min..max)  strength sd  rating (mean, min..max)  age (mean, min..max)  groups lowest and highest (mean)  retired after the season  champion rank"]
    bad = {"win": [], "rating": [], "age": [], "group": []}
    worst_group_low, worst_group_high = 99.0, 0.0
    single = {"rating": 0, "age": 0, "group": 0}                  # league-seasons outside the bands
    for s in range(seasons):
        sds = [r[s]["win_sd"] for r in rows]
        ratings = [r[s]["mean_rating"] for r in rows]
        ages = [r[s]["mean_age"] for r in rows]
        group_means = {g: statistics.mean(r[s]["groups"][g] for r in rows) for g in GROUPS}
        low_g, high_g = min(group_means, key=group_means.get), max(group_means, key=group_means.get)
        if not inside(statistics.mean(sds), BAND_WIN):
            bad["win"].append(s + 1)
        if not inside(statistics.mean(ratings), BAND_RATING):
            bad["rating"].append(s + 1)
        if not inside(statistics.mean(ages), BAND_AGE):
            bad["age"].append(s + 1)
        if not (inside(group_means[low_g], BAND_GROUP) and inside(group_means[high_g], BAND_GROUP)):
            bad["group"].append(s + 1)
        worst_group_low = min(worst_group_low, group_means[low_g])
        worst_group_high = max(worst_group_high, group_means[high_g])
        single["rating"] += sum(not inside(x, BAND_RATING) for x in ratings)
        single["age"] += sum(not inside(x, BAND_AGE) for x in ages)
        single["group"] += sum(not all(inside(r[s]["groups"][g], BAND_GROUP) for g in GROUPS) for r in rows)
        lines.append("%3d     %.2f (%.2f..%.2f)  %.2f  %.2f (%.2f..%.2f)  %.2f (%.2f..%.2f)  %s %.1f, %s %.1f  %.0f  %.1f" % (
            s + 1, statistics.mean(sds), min(sds), max(sds), statistics.mean(r[s]["sd_strength"] for r in rows),
            statistics.mean(ratings), min(ratings), max(ratings), statistics.mean(ages), min(ages), max(ages),
            low_g, group_means[low_g], high_g, group_means[high_g], statistics.mean(r[s]["retired_after"] for r in rows),
            statistics.mean(r[s]["champion_rank"] for r in rows)))
    lines.append("seasons whose MEAN over the leagues is outside its band: win sd %s, rating %s, age %s, a group %s" % (
        bad["win"] or "none", bad["rating"] or "none", bad["age"] or "none", bad["group"] or "none"))
    total = seeds * seasons
    lines.append("single league-seasons outside the band (of %d): mean rating %d, mean age %d, a group mean %d (%.1f percent)" % (
        total, single["rating"], single["age"], single["group"], 100.0 * single["group"] / total))
    lines.append("each group's league mean over all seasons and leagues: mean, lowest and highest single league-season, league-seasons outside "
                 "the band")
    for g in GROUPS:
        values = [r[s]["groups"][g] for r in rows for s in range(seasons)]
        lines.append("  %-3s %.1f  %.1f .. %.1f  %d (%.1f percent)" % (
            g, statistics.mean(values), min(values), max(values), sum(not inside(v, BAND_GROUP) for v in values),
            100.0 * sum(not inside(v, BAND_GROUP) for v in values) / len(values)))
    cells = {}                                                  # invariant I2: the retirement rate by age band and rating band
    for r in rows:
        for key, (eligible, retired) in r[-1]["ret_stats"].items():
            cell = cells.setdefault(key, [0, 0])
            cell[0] += eligible
            cell[1] += retired
    lines.append("retirement rate by age band (rows: 30-32, 33-35, 36-39) and rating band (columns: 40-64, 65-74, 75-99), percent of the "
                 "eligible players (it must rise down each column and fall along each row):")
    for a in range(3):
        lines.append("  " + "  ".join("%5.1f (%d)" % (100.0 * cells[(a, b)][1] / max(1, cells[(a, b)][0]), cells[(a, b)][0])
                                      if (a, b) in cells else "  none" for b in range(3)))
    lines.append("the strengths: sd of the 32 teams' ratings over all seasons %.2f (min %.2f max %.2f); lowest team %.0f highest %.0f" % (
        statistics.mean(r[s]["sd_strength"] for r in rows for s in range(seasons)),
        min(r[s]["sd_strength"] for r in rows for s in range(seasons)), max(r[s]["sd_strength"] for r in rows for s in range(seasons)),
        min(r[s]["min_strength"] for r in rows for s in range(seasons)), max(r[s]["max_strength"] for r in rows for s in range(seasons))))
    total_scores = sum(r[-1]["scores"][0] for r in rows)
    lines.append("the scores the computer's regular games give: 51 points in %.1f percent of the team scores, 0 points in %.1f percent "
                 "(the original: 3.1 and 6.3 percent)" % (100 * sum(r[-1]["scores"][1] for r in rows) / total_scores,
                                                          100 * sum(r[-1]["scores"][2] for r in rows) / total_scores))
    lines.append("(%.0f seconds, %d processes)" % (time.time() - t0, processes))
    return lines


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    _setup()
    env = " ".join("%s=%s" % (n, os.environ[n]) for n in OVERRIDES if n in os.environ)
    if mode == "fast":
        seeds, seasons = int(sys.argv[2]), int(sys.argv[3])
        processes = int(sys.argv[4]) if len(sys.argv) > 4 else max(1, (os.cpu_count() or 2) - 1)
        lines = run_fast(seeds, seasons, processes)
        name = "calibrate_aging_sx8c_fast_%dx%d.txt" % (seeds, seasons)
    else:
        print(__doc__)
        return 2
    if env:
        lines.insert(0, "values tried: " + env)
    text = "\n".join(lines) + "\n"
    suffix = os.environ.get("SX8C_TAG")
    if suffix:
        name = name.replace(".txt", "_%s.txt" % suffix)
    with open(os.path.join(REPORTS, name), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    multiprocessing.freeze_support()
    sys.exit(main())
