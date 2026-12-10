"""Calibrate the Franchise's ratings (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 5.4 C-F1 to C-F3, SX.8b).

Three runs, each over the real engine or the real hooks with a report in work\\:

    played  GAMES [PROCESSES]   C-F2, the played games: whole seeded games with both sides played by the computer (game/tests/nflrig.py
                                SimEngine, every extra on, the styles in use) between two teams of leagues made as design 4.5 makes
                                them, the stronger one by a gap of GAP rating points of weighted strength; the stronger team's
                                share of the wins at each gap. Report: calibrate_ratings_sx8b_played_<games>.txt
    centering GAMES [PROCESSES] C-F3 (B-P62): GAMES games between two rosters drawn as in 4.5 with team level 0 against the same
                                games with every rating 70, once with the Classic playbooks and once with the computer's styles on
                                both sides: mean points a game and mean yards a play. Report: calibrate_ratings_sx8b_centering_<games>.txt
    fast    SEEDS SEASONS [PROCESSES]   C-F1, the fast run: SEEDS leagues of SEASONS seasons (game\\tools\\soaks\\sim_league_sx8b.py, stand-ins for
                                the offseason): the win spread of the 32 teams by season, the league's spread and means.
                                Report: calibrate_ratings_sx8b_fast_<seeds>x<seasons>.txt

Values that move are set from the environment so a run can try them without editing the code (FR_SHIFT_PER_SD=4 FR_SHIFT_MAX=8 ...);
the final values are written into extras\\tuning.py with their history. Usage: <venv python> game\\tools\\soaks\\calibrate_ratings_sx8b.py MODE ...
"""
import bisect
import multiprocessing
import os
import random
import statistics
import sys
import tempfile
import time
from pathlib import Path

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")      # the reports go into the gitignored work folder
os.makedirs(REPORTS, exist_ok=True)
GAPS = (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0)          # rating points of weighted strength between the two teams
TOLERANCE = 0.2                                           # a pair's gap is within this many points of the bin
OVERRIDES = ("FR_SHIFT_PER_SD", "FR_SHIFT_MAX", "FR_SPREAD_FLOOR", "FR_PLAYOFF_PER_SD", "FR_YARD_STEP", "FR_SACK_STEP", "FR_COMP_STEP",
             "FR_FUM_STEP", "FR_KICK_STEP", "FR_PUNT_STEP", "FR_TEAM_EDGE", "FR_TEAM_LEVEL_LOW", "FR_TEAM_LEVEL_SPAN")


def _setup():
    for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests"), HERE):
        if path not in sys.path:
            sys.path.insert(0, path)
    sys.modules["numpy"] = None
    from cfb.extras import tuning
    for name in OVERRIDES:
        value = os.environ.get(name)
        if value is not None:
            setattr(tuning, name, eval(value))              # a number or a tuple written on the command line


def _pool(leagues):
    """(sum, team number, roster for a game) of every team of `leagues` new leagues, sorted by the sum."""
    import random as _random
    from cfb.extras.franchise.league import new_league
    from cfb.game.names import load_surnames
    from cfb.game.rnd import GameRandom
    surnames = load_surnames()
    teams = []
    for seed in range(leagues):
        league = new_league(GameRandom(_random.Random(900000 + seed)), surnames, "Kim", 1, "20260101-000000")
        for t in range(1, 33):
            teams.append((league.strength_sum(t), seed, t, league))
    teams.sort(key=lambda x: (x[0], x[1], x[2]))
    return teams


def _rules(styles):
    from nflrig import RecordingRules
    return RecordingRules(penalties_on=True, onside_on=True, qb_on=True, challenges_on=True, playbooks_on=styles)


def played_batch(job):
    gap, indices, leagues = job
    _setup()
    from nflrig import sim_game
    teams = _pool(leagues)
    sums = [x[0] for x in teams]
    results = []
    with tempfile.TemporaryDirectory() as tmp:
        for k in indices:
            rng = random.Random(1000 * int(gap * 100) + k)
            target = gap * 78
            for _ in range(10000):                              # a pair of teams at the gap, the stronger one chosen by the seed
                i = rng.randrange(len(teams))
                low = bisect.bisect_left(sums, sums[i] + target - TOLERANCE * 78)
                high = bisect.bisect_right(sums, sums[i] + target + TOLERANCE * 78)
                if low < high:
                    j = rng.randrange(low, high)
                    break
            else:
                raise RuntimeError("no pair at the gap %r" % gap)
            weak, strong = teams[i], teams[j]
            strong_first = k % 2 == 0
            r_strong, r_weak = strong[3].roster_for_game(strong[2]), weak[3].roster_for_game(weak[2])
            own, opponent = (r_strong, r_weak) if strong_first else (r_weak, r_strong)
            rig, engine, rules, result = sim_game(Path(tmp) / ("g%d" % k), 5000 + k, rules=_rules(True), own_names=own,
                                                  opponent_names=opponent, quarterbacks=(own.quarterback, opponent.quarterback))
            a, b = result.scores
            s, w = (a, b) if strong_first else (b, a)
            results.append((1.0 if s > w else 0.5 if s == w else 0.0, s, w, (strong[0] - weak[0]) / 78))
    return gap, results


def run_played(games, processes):
    leagues = 60
    gaps = tuple(float(x) for x in os.environ["SX8B_GAPS"].split(",")) if os.environ.get("SX8B_GAPS") else GAPS
    jobs = []
    chunk = 25
    for gap in gaps:
        for start in range(0, games, chunk):
            jobs.append((gap, list(range(start, min(games, start + chunk))), leagues))
    t0 = time.time()
    by_gap = {gap: [] for gap in gaps}
    with multiprocessing.Pool(processes) as pool:
        for gap, rows in pool.imap_unordered(played_batch, jobs):
            by_gap[gap].extend(rows)
    lines = ["C-F2 played games: the stronger team's share of the wins, %d games per gap, both sides by the computer, every extra on, the styles in use" % games,
             "gap is in rating points of weighted strength (a team's rating); share is wins + half the ties; error is one standard error"]
    shares = {}
    for gap in gaps:
        rows = by_gap[gap]
        share = statistics.mean(r[0] for r in rows)
        error = (share * (1 - share) / len(rows)) ** 0.5
        shares[gap] = share
        lines.append("gap %.1f (mean %.2f): share %.3f +- %.3f, points %.1f to %.1f" % (
            gap, statistics.mean(r[3] for r in rows), share, error, statistics.mean(r[1] for r in rows), statistics.mean(r[2] for r in rows)))
    lines.append("(%.0f seconds, %d processes)" % (time.time() - t0, processes))
    return lines


def centering_batch(job):
    mode, indices, styles = job
    _setup()
    from frratings import rated_roster
    from nflrig import sim_game
    results = []
    with tempfile.TemporaryDirectory() as tmp:
        for k in indices:
            rng = random.Random(77000 + k)
            from cfb.extras import tuning as T

            def one(prefix):
                roster = rated_roster(prefix, 70)
                if mode == "drawn":                               # design 4.5 with level 0: 58 + below(13) + below(13)
                    for key in roster.ratings:
                        roster.ratings[key] = max(40, min(99, T.FR_RATING_BASE + rng.randrange(T.FR_RATING_DRAW) + rng.randrange(T.FR_RATING_DRAW)))
                return roster
            own, opponent = one(""), one("O")
            rig, engine, rules, result = sim_game(Path(tmp) / ("g%d" % k), 8000 + k, rules=_rules(styles), own_names=own,
                                                  opponent_names=opponent, quarterbacks=("QS", "QW"))
            a, b = result.scores
            stats = [engine.s.stats[1], engine.s.stats[2]]
            yards = sum(x.running_yards + x.passing_yards for x in stats)
            plays = sum(x.running_plays + x.pass_attempts for x in stats)
            results.append((a + b, yards, plays))
    return mode, styles, results


def run_centering(games, processes):
    jobs = []
    chunk = 25
    for mode in ("seventy", "drawn"):
        for styles in (False, True):
            for start in range(0, games, chunk):
                jobs.append((mode, list(range(start, min(games, start + chunk))), styles))
    collected = {}
    t0 = time.time()
    with multiprocessing.Pool(processes) as pool:
        for mode, styles, rows in pool.imap_unordered(centering_batch, jobs):
            collected.setdefault((mode, styles), []).extend(rows)
    lines = ["C-F3 centering (B-P62): %d games per line, both sides by the computer, every extra on" % games,
             "points a game is both sides together; yards a play is (running + passing yards) / (runs + passes)"]
    for styles in (False, True):
        base = collected[("seventy", styles)]
        drawn = collected[("drawn", styles)]
        bp, dp = statistics.mean(r[0] for r in base), statistics.mean(r[0] for r in drawn)
        by, dy = sum(r[1] for r in base) / sum(r[2] for r in base), sum(r[1] for r in drawn) / sum(r[2] for r in drawn)
        lines.append("%s: every rating 70: %.2f points, %.3f yards a play; drawn at level 0: %.2f points (%+.2f%%), %.3f yards a play (%+.2f%%)" % (
            "styles in use" if styles else "Classic playbooks", bp, by, dp, 100 * (dp / bp - 1), dy, 100 * (dy / by - 1)))
    lines.append("(%.0f seconds, %d processes)" % (time.time() - t0, processes))
    return lines


def fast_batch(job):
    seeds, seasons = job
    _setup()
    import sim_league_sx8b as sim
    return [sim.run_seed(seed, seasons) for seed in seeds]


def run_fast(seeds, seasons, processes):
    t0 = time.time()
    jobs = [([seed], seasons) for seed in range(seeds)]
    rows = []
    with multiprocessing.Pool(processes) as pool:
        for batch in pool.imap_unordered(fast_batch, jobs):
            rows.extend(batch)
    lines = ["C-F1 the fast run: %d leagues x %d seasons, the player's games decided like the computer's, stand-ins for the offseason" % (seeds, seasons),
             "season  win sd (min..max over leagues)  strength sd  mean rating  mean age  champion rank  top 8 wins  bottom 8 wins"]
    bad = []
    for s in range(seasons):
        sds = [r[s]["win_sd"] for r in rows]
        mean_sd = statistics.mean(sds)
        if not 2.6 <= mean_sd <= 3.4:
            bad.append(s + 1)
        lines.append("%3d     %.2f (%.2f..%.2f)  %.2f  %.2f  %.2f  %.1f  %.1f  %.1f" % (
            s + 1, mean_sd, min(sds), max(sds), statistics.mean(r[s]["sd_strength"] for r in rows),
            statistics.mean(r[s]["mean_rating"] for r in rows), statistics.mean(r[s]["mean_age"] for r in rows),
            statistics.mean(r[s]["champion_rank"] for r in rows), statistics.mean(r[s]["top_rank_wins"] for r in rows),
            statistics.mean(r[s]["bottom_rank_wins"] for r in rows)))
    lines.append("seasons whose mean win sd is outside 2.6 to 3.4: %s" % (bad or "none"))
    total = sum(r[-1]["scores"][0] for r in rows)
    lines.append("the scores the computer's regular games give (the original's table has 51 once and 0 twice in its 32 entries): "
                 "51 points in %.1f percent of the team scores, 0 points in %.1f percent (the original: 3.1 and 6.3 percent)" % (
                     100 * sum(r[-1]["scores"][1] for r in rows) / total, 100 * sum(r[-1]["scores"][2] for r in rows) / total))
    groups = ("QB", "K", "P", "RB", "DL")
    lines.append("group means at the last season: " + " ".join("%s %.1f" % (g, statistics.mean(r[-1]["groups"][g] for r in rows)) for g in groups))
    lines.append("(%.0f seconds, %d processes)" % (time.time() - t0, processes))
    return lines


def main() -> int:
    mode = sys.argv[1]
    _setup()
    env = " ".join("%s=%s" % (n, os.environ[n]) for n in OVERRIDES if n in os.environ)
    if mode == "played":
        games = int(sys.argv[2])
        processes = int(sys.argv[3]) if len(sys.argv) > 3 else max(1, (os.cpu_count() or 2) - 1)
        lines = run_played(games, processes)
        name = "calibrate_ratings_sx8b_played_%d.txt" % games
    elif mode == "centering":
        games = int(sys.argv[2])
        processes = int(sys.argv[3]) if len(sys.argv) > 3 else max(1, (os.cpu_count() or 2) - 1)
        lines = run_centering(games, processes)
        name = "calibrate_ratings_sx8b_centering_%d.txt" % games
    elif mode == "fast":
        seeds, seasons = int(sys.argv[2]), int(sys.argv[3])
        processes = int(sys.argv[4]) if len(sys.argv) > 4 else max(1, (os.cpu_count() or 2) - 1)
        lines = run_fast(seeds, seasons, processes)
        name = "calibrate_ratings_sx8b_fast_%dx%d.txt" % (seeds, seasons)
    else:
        print(__doc__)
        return 2
    if env:
        lines.insert(0, "values tried: " + env)
    text = "\n".join(lines) + "\n"
    suffix = os.environ.get("SX8B_TAG")
    if suffix:
        name = name.replace(".txt", "_%s.txt" % suffix)
    with open(os.path.join(REPORTS, name), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    multiprocessing.freeze_support()
    sys.exit(main())
