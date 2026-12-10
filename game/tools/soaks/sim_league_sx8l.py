"""The fast run of the Franchise's league with THE STAFF (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8l).

It is game\\tools\\soaks\\sim_league_sx8k.py (injuries, trades) with the staff of every team: at the season's end the very functions the program's stage 1 calls
(`extras\\franchise\\staff.apply_verdicts`: the goal met or missed, the job rating), then stage 9 by the very steps `staff.settle` and the program take
when the staff handles every decision (`begin`, `hire_head_coaches`, `draw_candidates`, `finish`: the firings, the head coaches hired, the coordinators
replaced and their candidates drawn; no player, so no job is taken and no coach is let go), then the rest of the offseason, and
at the new season the goals (`staff.set_goals`, by the rank of the exact strengths, as stage 6 does). The fast run has no player's team (team 0): every
team is a computer team. For every fired head coach the run also asks `staff.offers` (the jobs he would be offered: the same rule the player's offers come
from), which the checks of game\\tools\\soaks\\staff_checks_sx8l.py judge. SX8L_STAFF=0 leaves the staff out (the league as SX.8k left it, for the comparison).

    run_seed(seed, seasons, points=True) -> as sim_league_sx8k.run_seed, and in every season's dict "staff" (what the staff stage of that season did)
"""
import os
import statistics
import sys

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")      # the reports go into the gitignored work folder
os.makedirs(REPORTS, exist_ok=True)
for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests"), HERE):
    if path not in sys.path:
        sys.path.insert(0, path)
sys.modules["numpy"] = None

import sim_league_sx8c as kit  # noqa: E402  (the surnames)
import sim_league_sx8k as base  # noqa: E402
from cfb.extras.franchise import data as D  # noqa: E402
from cfb.extras import tuning as T  # noqa: E402
from cfb.extras.franchise import staff as ST  # noqa: E402


def new_stats():
    return {"fired": 0, "met": 0, "teams": 0, "met_by_band": {}, "by_band": {}, "approval_mean": 0.0, "approval_low": 0, "hired": 0, "replaced": 0,
            "new_coordinators": 0, "fired_first": 0, "offers": 0, "fallback_offers": 0, "adapt": 0, "styles": {}}


class Sim(base.Sim):
    def __init__(self, seed, points=True, trades=None, injuries=None, staff_on=None):
        super().__init__(seed, points, trades, injuries)
        self.staff_on = os.environ.get("SX8L_STAFF", "1") != "0" if staff_on is None else staff_on
        self.staff_stats = new_stats()
        self.season_ranks = None

    def play_season(self):
        league = self.league
        sums = [league.strength_sum(t) for t in range(1, D.TEAMS + 1)]
        self.season_ranks = {team: rank for rank, team in enumerate(sorted(range(1, D.TEAMS + 1), key=lambda t: (-sums[t - 1], t)), start=1)}
        return super().play_season()

    def offseason(self, wins, lost_round):
        league = self.league
        stats = self.staff_stats = new_stats()
        if self.staff_on:
            finish = [lost_round.get(t, 0) for t in range(D.TEAMS)]
            for team in range(1, D.TEAMS + 1):
                coach = ST.coach_of(league, team)
                band = next(i for i, row in enumerate(base_goals()) if self.season_ranks[team] <= row[0])
                met = ST.goal_met(coach["goal"], wins[team - 1], finish[team - 1])
                stats["by_band"][band] = stats["by_band"].get(band, 0) + 1
                stats["met_by_band"][band] = stats["met_by_band"].get(band, 0) + met
                stats["met"] += met
                stats["teams"] += 1
            ST.apply_verdicts(league, wins, finish)                       # stage 1
            approvals = [ST.coach_of(league, t)["approval"] for t in range(1, D.TEAMS + 1)]
            stats["approval_mean"] = statistics.mean(approvals)
            stats["approval_low"] = sum(a < 40 for a in approvals)
            stats["fired_first"] = sum(1 for t in range(1, D.TEAMS + 1) if ST.is_fired(ST.coach_of(league, t)) and ST.coach_of(league, t)["seasons"] <= 2)
            state = ST.begin(league)                                       # stage 9, as staff.settle takes it (the offers asked for every fired coach)
            for team in state["fired"]:
                got = ST.offers(league, team)
                stats["offers"] += len(got)
                stats["fallback_offers"] += sum(1 for t in got if ST.coach_of(league, t) is not None)
            ST.hire_head_coaches(league, staff=True)
            ST.draw_candidates(league, self.rng, kit.SURNAMES, staff=True)
            ST.finish(league)
            stats["fired"] = len(state["fired"])
            stats["hired"] = len(state["hired"])
            stats["replaced"] = len(state["replaced"])
            stats["new_coordinators"] = len(state["new"])
            for pair in league.staff["coordinators"]:
                stats["adapt"] += sum(c["rating"] >= T.FR_COORD_ADAPT for c in pair)
                for c in pair:
                    stats["styles"][c["style"]] = stats["styles"].get(c["style"], 0) + 1
        super().offseason(wins, lost_round)
        if self.staff_on:
            ST.set_goals(league)                                           # stage 6: the goals of the coming season by the rank at its start


def base_goals():
    from cfb.extras import tuning as T
    return T.FR_GOALS


def run_seed(seed, seasons=20, points=True):
    """As sim_league_sx8k.run_seed with this Sim; every season's dict has "staff"."""
    sim = Sim(seed, points)
    out = []
    for s in range(1, seasons + 1):
        start = sim.snapshot()
        wins, lost_round = sim.play_season()
        order = sorted(range(32), key=lambda t: (-sim.sums[t], t))
        start.update({"season": s, "win_sd": statistics.pstdev(wins), "trades": dict(sim.trade_stats), "injuries": dict(sim.injury_stats)})
        sim.offseason(wins, lost_round)
        start["staff"] = dict(sim.staff_stats)
        start["bottom_three"] = sorted(order[-3:])
        out.append(start)
    return out


if __name__ == "__main__":
    seeds, seasons = int(sys.argv[1]), int(sys.argv[2])
    rows = [run_seed(seed, seasons) for seed in range(seeds)]
    flat = [row["staff"] for run in rows for row in run]
    print("head coaches fired a league-season %.2f (sd %.2f; min %d, max %d); hired %.2f; coordinators replaced %.2f, new %.2f; offers a fired coach %.2f "
          "(from teams without an open place %.2f); goals met %.3f; mean job rating %.1f, under 40 %.2f; coordinators rated 75 or more %.1f of 64" % (
              statistics.mean(r["fired"] for r in flat), statistics.pstdev(r["fired"] for r in flat), min(r["fired"] for r in flat), max(r["fired"] for r in flat),
              statistics.mean(r["hired"] for r in flat), statistics.mean(r["replaced"] for r in flat), statistics.mean(r["new_coordinators"] for r in flat),
              sum(r["offers"] for r in flat) / max(1, sum(r["fired"] for r in flat)), sum(r["fallback_offers"] for r in flat) / max(1, sum(r["fired"] for r in flat)),
              sum(r["met"] for r in flat) / max(1, sum(r["teams"] for r in flat)), statistics.mean(r["approval_mean"] for r in flat),
              statistics.mean(r["approval_low"] for r in flat), statistics.mean(r["adapt"] for r in flat)))
    bands = sorted({b for r in flat for b in r["by_band"]})
    print("goals met by rank band (FR_GOALS rows): %s" % ", ".join("%s %.3f" % (base_goals()[b][:2], sum(r["met_by_band"].get(b, 0) for r in flat) /
                                                                              max(1, sum(r["by_band"].get(b, 0) for r in flat))) for b in bands))
    styles = {}
    for r in flat:
        for k, v in r["styles"].items():
            styles[k] = styles.get(k, 0) + v
    print("the coordinators' styles after the stage: %s" % dict(sorted(styles.items())))
    for s in range(seasons):
        print("season %2d: win sd %.2f  strength sd %.2f  fired %.2f  mean job rating %.1f" % (
            s + 1, statistics.mean(r[s]["win_sd"] for r in rows), statistics.mean(r[s]["sd_strength"] for r in rows),
            statistics.mean(r[s]["staff"]["fired"] for r in rows), statistics.mean(r[s]["staff"]["approval_mean"] for r in rows)))
