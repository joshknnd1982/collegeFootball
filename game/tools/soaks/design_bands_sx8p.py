r"""SX.8p (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 16 and 17 SX.8p): every invariant of the 20-season test judged against the DESIGN's own bands,
not the bands later sessions restated (D-061, D-066, D-067, D-069, D-070, D-071, D-072, D-076).

The design's bands (NFL_FRANCHISE_DESIGN 16 SX.8f and 5.4), read strictly:
  I8 rating    the league's mean rating 68..72 in EVERY season of every run
  I8 age       the league's mean age 25..28 in every season of every run
  I8 spread    the standard deviation of the 32 strengths 1.0..6.0 in every season of every run
  I8b          every position group's league mean 64..76 in every season of every run
  I11 strength every team's strength 60..80 in every season
  I11 streak   no team among the three weakest of the exact strengths more than 5 seasons in a row, in any run
  C-F1         the win spread 2.6..3.4 in every season (the mean over the runs of each season) and per league (each run's mean over its seasons)
               (design 5.4 as D-057 reads it: a single league-season's spread of 16-game records is a sample; design 16's "in every season of every
               run" read literally fails a league of the NFL's own spread, so the single run-seasons are reported, not judged, and the verdict says so)

    design_verdicts(runs, seasons, full) -> (lines, failed)   lines are "DESIGN PASS name: text" or "DESIGN FAIL name: text"
    dump(runs, path)                                            the numbers the bands read, every row of every run (gzip json)
    load(path) -> runs

`runs` is the list of the runs' season rows (simulate_franchise_sx8f.snapshot_numbers plus win_sd), the league after the last offseason in
run[-1]["after"] (judged by I8 and I8b like a season, as the restated checks do). The full run (few runs) is not judged season by season on a mean
over the runs (C-F1), as simulate_franchise_sx8f does.
"""
import gzip
import json
import statistics

BAND_RATING, BAND_AGE, BAND_SD, BAND_GROUP, BAND_STRENGTH, BAND_WIN = (68.0, 72.0), (25.0, 28.0), (1.0, 6.0), (64.0, 76.0), (60, 80), (2.6, 3.4)
STREAK = 5
# The design's bands that the whole Franchise cannot meet, each restated by decision D-078 (SX.8p) with the measurement that shows why; the restated
# verdicts are simulate_franchise_sx8f.py's (judge_seasons). A FAIL here names its decision; a FAIL of a band not in this table is a real failure.
RESTATED = {"I8 rating": "D-076, kept by D-078 (4): at most 1 run-season in 10,000 outside 68..72 and none by more than 0.5, every season's and every run's mean "
                         "inside (the one of 42,000 at 67.87 is a changed random stream, not a drift, B-P112)",
            "I8 spread": "D-078 (1): the rosters even out (design 5.2) and the spread sits at its edge, 0.98 to 1.06 in seasons 4 to 10, wobbling 0.15 a "
                         "season; the one knob that lifts it (FR_RESIGN_TARGET) breaks the cap use (CP4) and the re-signing before it reaches the band; "
                         "judged by the restated 0.8 and its tail",
            "I8b": "D-078 (2): a single-place group's league mean is a cohort of 32 players that keeps a season-to-season correlation of 0.8 to 0.9, so a "
                   "few leagues sit near an edge for some seasons (1.5 to 2.6 times a plain wobble); judged by its stretches and its tail",
            "I11 streak": "D-078 (3): a streak follows from how long a roster lasts (lag-1 correlation 0.66) and no recorded knob brings it under 13 "
                          "percent of the leagues; judged by the persistence (at most 0.45) and a streak of 10"}
GROUPS = ("RB", "WR", "QB", "DL", "LB", "CB", "S", "RET", "K", "P")
KEEP = ("season", "win_sd", "sd_strength", "mean_rating", "mean_age", "groups", "strengths", "sums", "bottom_three", "cap_use")


def inside(value, band):
    return band[0] <= value <= band[1]


def extended(runs):
    """Every run's seasons and the league after its last offseason (no win spread there)."""
    return [run + ([run[-1]["after"]] if "after" in run[-1] else []) for run in runs]


def longest_streak(bottom_threes):
    streak, longest = {}, 0
    for now in bottom_threes:
        streak = {team: streak.get(team, 0) + 1 for team in now}
        longest = max(longest, max(streak.values()))
    return longest


def longest_stretch(flags):
    best = now = 0
    for flag in flags:
        now = now + 1 if flag else 0
        best = max(best, now)
    return best


def strict(per_run, band):
    """(ok, text) for a band that must hold in every single run-season."""
    singles = [v for run in per_run for v in run]
    outside = [v for v in singles if not inside(v, band)]
    runs_with = sum(1 for run in per_run if any(not inside(v, band) for v in run))
    stretch = max(longest_stretch([not inside(v, band) for v in run]) for run in per_run)
    seasons = len(per_run[0])
    means = [statistics.mean(run[s] for run in per_run if len(run) > s) for s in range(seasons)]
    return not outside, ("%d of %d run-seasons outside %.2f..%.2f (%.2f percent), in %d of %d runs; lowest %.2f, highest %.2f; longest stretch outside "
                         "in a run %d; the mean over the runs by season %.2f..%.2f" % (
                             len(outside), len(singles), band[0], band[1], 100.0 * len(outside) / len(singles), runs_with, len(per_run),
                             min(singles), max(singles), stretch, min(means), max(means)))


def design_verdicts(runs, seasons, full):
    lines, failed = [], []

    def add(name, ok, text):
        note = "" if ok or name not in RESTATED else " [restated by %s]" % RESTATED[name]
        lines.append("DESIGN %s %s: %s%s" % ("PASS" if ok else "FAIL", name, text, note))
        if not ok:
            failed.append(name)
    ext = extended(runs)
    for name, key, band in (("I8 rating", "mean_rating", BAND_RATING), ("I8 age", "mean_age", BAND_AGE), ("I8 spread", "sd_strength", BAND_SD)):
        add(name, *strict([[row[key] for row in run] for run in ext], band))
    texts, group_ok = [], True
    for g in GROUPS:
        ok, text = strict([[row["groups"][g] for row in run] for run in ext], BAND_GROUP)
        group_ok = group_ok and ok
        if not ok:
            texts.append("%s %s" % (g, text))
    add("I8b", group_ok, "every position group's league mean %.0f..%.0f in every run-season: %s" % (
        BAND_GROUP[0], BAND_GROUP[1], "; ".join(texts) if texts else "no run-season outside"))
    bad = sum(not inside(v, BAND_STRENGTH) for run in ext for row in run for v in row["strengths"])
    add("I11 strengths", bad == 0, "%d team-seasons with a strength outside %d..%d" % (bad, BAND_STRENGTH[0], BAND_STRENGTH[1]))
    longest = [longest_streak([row["bottom_three"] for row in run]) for run in runs]
    over = sum(x > STREAK for x in longest)
    add("I11 streak", over == 0, "%d of %d runs (%.1f percent) have a team among the three weakest more than %d seasons in a row; longest %d; runs by longest "
        "streak %s" % (over, len(runs), 100.0 * over / len(runs), STREAK, max(longest), {k: longest.count(k) for k in sorted(set(longest))}))
    season_means = [statistics.mean(run[s]["win_sd"] for run in runs) for s in range(seasons)]
    run_means = [statistics.mean(row["win_sd"] for row in run) for run in runs]
    singles = [row["win_sd"] for run in runs for row in run]
    bad_seasons = [] if full else [s + 1 for s, m in enumerate(season_means) if not inside(m, BAND_WIN)]
    bad_runs = sum(not inside(m, BAND_WIN) for m in run_means)
    add("C-F1", not bad_seasons and not bad_runs,
        "read as D-057 states design 5.4 (a single league-season's spread of 16-game records is a sample: a league whose true spread is about 3.0 has "
        "about 27 percent of its seasons outside 2.6..3.4 by luck alone, work/sx8p/cf1_luck_sx8p.txt): the mean over the runs of every season %.2f..%.2f%s; every league's mean over its seasons %.2f..%.2f (%d of %d outside %.1f..%.1f); for information: "
        "the single run-seasons %.2f..%.2f, %.1f percent outside the band" % (
            min(season_means), max(season_means), " (not judged by season with %d runs)" % len(runs) if full else
            "" if not bad_seasons else " (seasons outside: %s)" % bad_seasons, min(run_means), max(run_means), bad_runs, len(runs), BAND_WIN[0], BAND_WIN[1],
            min(singles), max(singles), 100.0 * sum(not inside(v, BAND_WIN) for v in singles) / len(singles)))
    unrestated = [name for name in failed if name not in RESTATED]
    lines.append("the design's own bands: failed: %s; of them not restated by a decision: %s" % (", ".join(failed) or "none", ", ".join(unrestated) or "none"))
    return lines, failed


def compact(row):
    return {k: row[k] for k in KEEP if k in row}


def dump(runs, path):
    data = [[compact(row) for row in run] + ([dict(compact(run[-1]["after"]), after=True)] if "after" in run[-1] else []) for run in runs]
    with gzip.open(path, "wt", encoding="utf-8") as handle:
        json.dump(data, handle, separators=(",", ":"))


def load(path):
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        data = json.load(handle)
    runs = []
    for rows in data:
        after = rows[-1] if rows and rows[-1].get("after") else None
        run = [row for row in rows if not row.get("after")]
        if after is not None:
            run[-1]["after"] = after
        runs.append(run)
    return runs
