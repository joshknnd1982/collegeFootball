"""The fast run of the Franchise's league with THE GAME'S LATER ITEMS (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8o, D-076).

It is game\\tools\\soaks\\sim_league_sx8n.py with the items of SX.8o in the order of the program:
* the week (`weekly.prepare`): after the morale of week n - 1 (`people.after_week`) the games each player played his own place are counted
  (`workload.count_games`), then the injuries (`injuries.after_games`, which since SX.8o weighs the backs' and the receivers' places by their carry shares,
  draws the workload rule for a back past his free carries and adds the team's expected carries: the one code path of the program); week 16's games are
  counted at the season's end (the program: `offseason.run`, before the injuries end);
* stage 1 (`offseason.stage_review`): the season's awards and the hall's class (`honors.stage_one`, `honors.apply`), then the season's counts are over
  (`workload.new_season`; the program resets them at stage 6, nothing in between reads them).
The weighted ball carrier, the returners' rating and the computer teams' fitted playbooks act in games the engine plays only: the whole-program run
(game\\tools\\soaks\\full_sx8f.py) and the calibration of the played games measure them. SX8O_ITEMS=0 runs the same leagues without the items that touch the league (the
carry weights all equal, no workload; the awards and the hall change no player): the comparison of B-P103.

    run_seed(seed, seasons, points=True) -> as sim_league_sx8n.run_seed, and in every season's dict "honors" and "workload"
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
import sim_league_sx8j as tradesim  # noqa: E402  (records_list)
import sim_league_sx8k as injsim  # noqa: E402  (new_stats of the injuries)
import sim_league_sx8n as base  # noqa: E402
from cfb.extras import tuning as T  # noqa: E402
from cfb.extras.franchise import data as D  # noqa: E402
from cfb.extras.franchise import honors as H  # noqa: E402
from cfb.extras.franchise import injuries as INJ  # noqa: E402
from cfb.extras.franchise import people as P  # noqa: E402
from cfb.extras.franchise import trades as TR  # noqa: E402
from cfb.extras.franchise import workload as WL  # noqa: E402
from cfb.game.playoffs import TeamRef, end_of_regular_season  # noqa: E402
from cfb.game.standings import Records  # noqa: E402

ORIGINAL = {"FR_CARRY_WEIGHT": T.FR_CARRY_WEIGHT, "FR_WORKLOAD_PCT": T.FR_WORKLOAD_PCT}


def items_on():
    return os.environ.get("SX8O_ITEMS", "1") != "0"


def set_items(on: bool) -> None:
    """The items that touch the league on or off, from the file's values (a pool's worker runs several jobs, B-T62)."""
    T.FR_CARRY_WEIGHT = ORIGINAL["FR_CARRY_WEIGHT"] if on else (ORIGINAL["FR_CARRY_WEIGHT"][0], ORIGINAL["FR_CARRY_WEIGHT"][1], 0)
    T.FR_WORKLOAD_PCT = ORIGINAL["FR_WORKLOAD_PCT"] if on else 0


def new_workload_stats():
    return {"hits": 0, "backs": 0, "over_free": 0, "carries_max": 0, "carries_top_share": 0.0, "rb_injuries": 0}


class Sim(base.Sim):
    def __init__(self, seed, points=True, trades=None, injuries=None, staff_on=None, people=None, items=None):
        super().__init__(seed, points, trades, injuries, staff_on, people)
        self.items_on = items_on() if items is None else items
        set_items(self.items_on)
        self.workload_stats = new_workload_stats()
        self.honor_stats = {}

    def play_season(self):
        """sim_league_sx8n's season with SX.8o's weekly count in the program's order (the same steps otherwise)."""
        league = self.league
        sums = [league.strength_sum(t) for t in range(1, D.TEAMS + 1)]
        self.season_ranks = {team: rank for rank, team in enumerate(sorted(range(1, D.TEAMS + 1), key=lambda t: (-sums[t - 1], t)), start=1)}
        league.sums = list(sums)
        self.sums = list(league.sums)
        self.week_no = 0
        self.week_results = []
        self.news_stats = {"weeks": 0, "lines": 0, "uncut": 0, "cut_weeks": 0, "events": {pool: 0 for pool in tradesim.base.POOLS},
                           "upset_weeks": {gap: 0 for gap in tradesim.base.UPSET_GAPS}, "points_given": 0}
        stats = self.trade_stats = {"trades": 0, "picks": 0, "by_position": {}, "by_week": {}, "rating_moved": 0, "age_moved": 0,
                                    "sd_before": statistics.pstdev(league.sums) / D.WEIGHT_SUM}
        hurt = self.injury_stats = injsim.new_stats()
        people = self.people_stats = base.new_people_stats()
        work = self.workload_stats = new_workload_stats()
        records = Records()
        for week in range(1, 17):
            if week >= 2:
                if self.people_on:
                    self.count_goals(league, week - 1)
                    P.after_week(league, week - 1, self.week_results, True)
                WL.count_games(league, week - 1, True)                    # SX.8o (the program: weekly.prepare, right after the morale)
                if self.injuries_on:
                    done = INJ.after_games(league, week - 1, self.rng, kit.SURNAMES, played=())
                    hurt["new"] += len(done.new)
                    hurt["worse"] += len(done.worse)
                    work["hits"] += len(done.workload)
                    for pid, _kind, _week in done.new:
                        position = league.players[pid].pos
                        hurt["by_position"][position] = hurt["by_position"].get(position, 0) + 1
                        work["rb_injuries"] += position == "RB"
            if self.trades_on:
                made, offers = TR.week(league, week, tradesim.records_list(records))
                assert not offers, "the fast run has no player's team"
                for trade in made:
                    pa, pb = league.players[trade.give_a], league.players[trade.give_b]
                    stats["trades"] += 1
                    stats["picks"] += len(trade.picks_a) + len(trade.picks_b)
                    stats["by_position"][pa.pos] = stats["by_position"].get(pa.pos, 0) + 1
                    stats["by_week"][week] = stats["by_week"].get(week, 0) + 1
                    stats["rating_moved"] += abs(pa.rating - pb.rating)
                    stats["age_moved"] += abs(pa.age - pb.age)
            if self.people_on:
                made, own, filed = P.demands_week(league, week, tradesim.records_list(records))
                assert not own, "the fast run has no player's team"
                people["demands"] += len(filed)
                people["demand_trades"] += len(made)
            self.regular_week(records, self.week_place(league, week))
        WL.count_games(league, D.REGULAR_WEEKS, True)                     # SX.8o: week 16's games (the program: offseason.run, before the injuries end)
        self.count_carries(league)
        stats["sd_after"] = statistics.pstdev(league.sums) / D.WEIGHT_SUM
        if self.people_on:
            people["demand_ended"] = sum(1 for row in league.people["demands"] if row[3] != P.TRADED)
            values = [P.morale(league, pid) for roster in league.rosters for pid in roster if pid]
            people["morale_mean"] = statistics.mean(values)
            people["morale_abs"] = statistics.mean(abs(v) for v in values)
            people["high"] = sum(v >= 3 for v in values) / len(values)
            people["low"] = sum(v <= -3 for v in values) / len(values)
            people["team_gain_abs"] = statistics.mean(abs(P.gain_of(league, t, P.plain_table(league, t))) for t in range(1, D.TEAMS + 1))
        wins = [records.record(t // 4 + 1, t % 4 + 1)[0] for t in range(32)]
        res = end_of_regular_season(records, TeamRef(1, 1))
        idx = lambda ref: (ref.division - 1) * 4 + ref.place - 1      # noqa: E731
        lost_round = {}
        winners = []
        place = self.week_place(league, 17)
        for v, h in [(idx(a), idx(b)) for a, b in res.pairings]:
            w, lo = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[lo] = 1
        byes = [idx(b) for b in res.byes]
        div, winners = list(zip(winners, byes)), []
        place = self.week_place(league, 18)
        for v, h in div:
            w, lo = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[lo] = 2
        champ, winners = [(winners[0], winners[1]), (winners[2], winners[3])], []
        place = self.week_place(league, 19)
        for v, h in champ:
            w, lo = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[lo] = 3
        w, lo = self.playoff_game(winners[0], winners[1], self.week_place(league, 20))
        lost_round[lo] = 4
        lost_round[w] = 5
        return wins, lost_round

    def count_carries(self, league):
        work = self.workload_stats
        tops = []
        for team in range(1, D.TEAMS + 1):
            backs = [WL.carries_of(league, p.id) for p in league.group_of(team, "RB") if p is not None]
            if backs and sum(backs):
                tops.append(max(backs) / sum(backs))
            for c in backs:
                work["backs"] += 1
                work["over_free"] += c >= T.FR_WORKLOAD_FREE + T.FR_WORKLOAD_PER
                work["carries_max"] = max(work["carries_max"], c)
        work["carries_top_share"] = statistics.mean(tops) if tops else 0.0

    def offseason(self, wins, lost_round):
        league = self.league
        finish = [lost_round.get(t, 0) for t in range(D.TEAMS)]
        awards, inducted = H.stage_one(league, wins, finish)               # stage 1 (offseason.stage_review)
        H.apply(league, awards, inducted)
        self.honor_stats = {"awards": [list(row) for row in awards], "inducted": [(p.id, H.hall_value(league, p), p.pos, p.peak, p.seasons) for p in inducted],
                            "candidates": len(H.hall_candidates(league)), "mvp_finish": next((finish[row[5] - 1] for row in awards if row[1] == "mvp"), None),
                            "coy_gain": next((10 * wins[row[5] - 1] - H.expected_wins(self.season_ranks[row[5]]) for row in awards if row[1] == "coy"), None)}
        WL.new_season(league)                                              # the season's counts are over (the program: stage 6)
        super().offseason(wins, lost_round)


def run_seed(seed, seasons=20, points=True):
    """As sim_league_sx8n.run_seed with this Sim; every season's dict has "honors" and "workload"."""
    sim = Sim(seed, points)
    out = []
    for s in range(1, seasons + 1):
        start = sim.snapshot()
        wins, lost_round = sim.play_season()
        order = sorted(range(32), key=lambda t: (-sim.sums[t], t))
        start.update({"season": s, "win_sd": statistics.pstdev(wins), "trades": dict(sim.trade_stats), "injuries": dict(sim.injury_stats),
                      "people": dict(sim.people_stats), "workload": dict(sim.workload_stats),
                      "ranks": dict(sim.season_ranks), "wins": list(wins)})
        sim.offseason(wins, lost_round)
        start["staff"] = dict(sim.staff_stats)
        start["holdouts"] = dict(sim.holdout_stats)
        start["honors"] = dict(sim.honor_stats)
        start["bottom_three"] = sorted(order[-3:])
        out.append(start)
    return out
