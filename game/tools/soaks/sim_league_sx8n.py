"""The fast run of the Franchise's league with THE PEOPLE (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8n, D-074).

It is game\\tools\\soaks\\sim_league_sx8l.py (the staff, injuries, trades) with the people's later items, in the order of the program's weekly preparation (`weekly.prepare`):
before the games of week n (2 to 16) the morale of every player moves by the week n - 1 (`people.after_week`, before that week's injuries are drawn), then the
injuries, then the week's trades (`trades.week`), then the trade demands (`people.demands_week`: a computer team takes the best offer it can accept); the
computer's games of the week read the week's sums with the morale (`people.week_sums`, as the program's `FranchiseHooks.place`); at stage 3 every team's
holdouts are settled by the staff's rule before the camp (`people.begin_holdouts`, as `people_flow.holdouts` does); at stage 6 the morale is halved
(`people.new_season`). The fast run has no player's team (team 0). SX8N_PEOPLE=0 leaves the items out (the same leagues without them: the personality is a rule
of the ID and the items draw nothing, so the two runs differ only by what the items do, B-P103).

    run_seed(seed, seasons, points=True) -> as sim_league_sx8l.run_seed, and in every season's dict "people" and "holdouts"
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
import sim_league_sx8l as base  # noqa: E402
from cfb.extras.franchise import data as D  # noqa: E402
from cfb.extras.franchise import injuries as INJ  # noqa: E402
from cfb.extras.franchise import people as P  # noqa: E402
from cfb.extras.franchise import trades as TR  # noqa: E402
from cfb.extras.franchise.strength import LeaguePlace  # noqa: E402
from cfb.game.playoffs import TeamRef, end_of_regular_season  # noqa: E402
from cfb.game.standings import Records  # noqa: E402


def people_on():
    return os.environ.get("SX8N_PEOPLE", "1") != "0"


def new_people_stats():
    return {"demands": 0, "demand_trades": 0, "demand_ended": 0, "goals_margin": 0, "goals_win": 0, "goals_close": 0, "met_margin": 0, "met_win": 0,
            "met_close": 0, "morale_mean": 0.0, "morale_abs": 0.0, "high": 0.0, "low": 0.0, "team_gain_abs": 0.0}


class Sim(base.Sim):
    def __init__(self, seed, points=True, trades=None, injuries=None, staff_on=None, people=None):
        super().__init__(seed, points, trades, injuries, staff_on)
        self.people_on = people_on() if people is None else people
        self.people_stats = new_people_stats()
        self.holdout_stats = {}

    def week_place(self, league, week):
        place = super().week_place(league, week)
        if not self.people_on or not P.has_morale(league):
            return place
        return LeaguePlace(league.sums, P.week_sums(league, week))

    def count_goals(self, league, week):
        stats = self.people_stats
        for row in self.week_results:
            if row[0] != 0 or row[1] != week:
                continue
            for team, other, own, theirs in ((row[2], row[3], row[4], row[5]), (row[3], row[2], row[5], row[4])):
                kind, n = P.goal_for(league.sums, team, other)
                stats["goals_" + kind] += 1
                stats["met_" + kind] += P.goal_met(kind, n, own, theirs)

    def play_season(self):
        """sim_league_sx8k's season (the injuries, the trades) with the people's weekly steps in the program's order."""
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
        people = self.people_stats = new_people_stats()
        records = Records()
        for week in range(1, 17):
            if week >= 2:
                if self.people_on:
                    self.count_goals(league, week - 1)
                    P.after_week(league, week - 1, self.week_results, True)
                if self.injuries_on:
                    done = INJ.after_games(league, week - 1, self.rng, kit.SURNAMES, played=())
                    hurt["new"] += len(done.new)
                    hurt["worse"] += len(done.worse)
                    for pid, _kind, _week in done.new:
                        position = league.players[pid].pos
                        hurt["by_position"][position] = hurt["by_position"].get(position, 0) + 1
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

    def settle_camp(self, league):
        """Stage 3: every team's holdouts by the staff's rule (the program's `people_flow.holdouts` with no player's team), then the camp."""
        self.holdout_stats = {}
        if self.people_on:
            rows = P.begin_holdouts(league, True)
            self.holdout_stats = {"held": len(rows), "paid": sum(r[3] == P.PAID for r in rows), "waited": sum(r[3] == P.WAITED for r in rows)}
        super().settle_camp(league)

    def offseason(self, wins, lost_round):
        super().offseason(wins, lost_round)
        if self.people_on:
            P.new_season(self.league)                             # stage 6


def run_seed(seed, seasons=20, points=True):
    """As sim_league_sx8l.run_seed with this Sim; every season's dict has "people" and "holdouts"."""
    sim = Sim(seed, points)
    out = []
    for s in range(1, seasons + 1):
        start = sim.snapshot()
        wins, lost_round = sim.play_season()
        order = sorted(range(32), key=lambda t: (-sim.sums[t], t))
        start.update({"season": s, "win_sd": statistics.pstdev(wins), "trades": dict(sim.trade_stats), "injuries": dict(sim.injury_stats),
                      "people": dict(sim.people_stats)})
        sim.offseason(wins, lost_round)
        start["staff"] = dict(sim.staff_stats)
        start["holdouts"] = dict(sim.holdout_stats)
        start["bottom_three"] = sorted(order[-3:])
        out.append(start)
    return out
