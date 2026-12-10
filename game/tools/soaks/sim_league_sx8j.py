"""The fast run of the Franchise's league with TRADES (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8j).

It is game\\tools\\soaks\\sim_league_sx8e.py with the computer teams' trades of the season: before the games of each regular week the very function the program's weekly
preparation calls (`extras\\franchise\\trades.week`, with the records of the weeks played) makes the week's trades, and the league's place in the computer's
games (the score table's shift) follows the rosters as the trades leave them (the program's `FranchiseHooks.place` reads `league.sums`, which a trade brings
up to date). The fast run has no player's team (team 0), so every trade the search finds is made. SX8J_TRADES=0 leaves the trades out (the league as SX.8i
left it, for the comparison the as-built entry makes).

    run_seed(seed, seasons, points=True) -> as sim_league_sx8e.run_seed, and in every season's dict "trades" (what the trades of that season did)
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

import sim_league_sx8e as base  # noqa: E402
from cfb.extras.franchise import data as D  # noqa: E402
from cfb.extras.franchise import trades as TR  # noqa: E402
from cfb.extras.franchise.strength import LeaguePlace  # noqa: E402
from cfb.game.playoffs import TeamRef, end_of_regular_season  # noqa: E402
from cfb.game.standings import Records  # noqa: E402


def records_list(records):
    """The 64 values of footbal3.dat (wins, losses of team 1, then team 2 ...) from the season's Records, as the program's league.records holds them."""
    out = []
    for t in range(D.TEAMS):
        wins, losses = records.record(t // 4 + 1, t % 4 + 1)
        out += [wins, losses]
    return out


class Sim(base.Sim):
    def __init__(self, seed, points=True, trades=None):
        super().__init__(seed, points)
        self.trades_on = os.environ.get("SX8J_TRADES", "1") != "0" if trades is None else trades
        self.trade_stats = {}

    def play_season(self):
        """The season of sim_league_sx8c (sixteen regular weeks, the play-offs) with the trades of each week before its games."""
        league = self.league
        league.sums = [league.strength_sum(t) for t in range(1, D.TEAMS + 1)]
        self.sums = list(league.sums)                          # the strengths the season STARTED with (the report's order, the bottom three)
        self.week_no = 0
        self.week_results = []
        self.news_stats = {"weeks": 0, "lines": 0, "uncut": 0, "cut_weeks": 0, "events": {pool: 0 for pool in base.POOLS},
                           "upset_weeks": {gap: 0 for gap in base.UPSET_GAPS}, "points_given": 0}
        stats = self.trade_stats = {"trades": 0, "picks": 0, "by_position": {}, "by_week": {}, "rating_moved": 0, "age_moved": 0, "sd_before": statistics.pstdev(league.sums) / D.WEIGHT_SUM}
        records = Records()
        place = LeaguePlace(league.sums)
        for week in range(1, 17):
            if self.trades_on:
                standing = records_list(records)
                made, offers = TR.week(league, week, standing)
                assert not offers, "the fast run has no player's team"
                for trade in made:
                    pa, pb = league.players[trade.give_a], league.players[trade.give_b]
                    stats["trades"] += 1
                    stats["picks"] += len(trade.picks_a) + len(trade.picks_b)
                    stats["by_position"][pa.pos] = stats["by_position"].get(pa.pos, 0) + 1
                    stats["by_week"][week] = stats["by_week"].get(week, 0) + 1
                    stats["rating_moved"] += abs(pa.rating - pb.rating)
                    stats["age_moved"] += abs(pa.age - pb.age)
                if made:
                    place = LeaguePlace(league.sums)
            self.regular_week(records, place)
        stats["sd_after"] = statistics.pstdev(league.sums) / D.WEIGHT_SUM
        wins = [records.record(t // 4 + 1, t % 4 + 1)[0] for t in range(32)]
        res = end_of_regular_season(records, TeamRef(1, 1))
        idx = lambda ref: (ref.division - 1) * 4 + ref.place - 1      # noqa: E731
        lost_round = {}
        winners = []
        for v, h in [(idx(a), idx(b)) for a, b in res.pairings]:
            w, lo = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[lo] = 1
        byes = [idx(b) for b in res.byes]
        div, winners = list(zip(winners, byes)), []
        for v, h in div:
            w, lo = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[lo] = 2
        champ, winners = [(winners[0], winners[1]), (winners[2], winners[3])], []
        for v, h in champ:
            w, lo = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[lo] = 3
        w, lo = self.playoff_game(winners[0], winners[1], place)
        lost_round[lo] = 4
        lost_round[w] = 5
        return wins, lost_round

    def offseason(self, wins, lost_round):
        TR.new_season(self.league)                              # stage 6 of the program does it before the players it names may be dropped; here the log has done its work
        super().offseason(wins, lost_round)


def run_seed(seed, seasons=20, points=True):
    """As sim_league_sx8e.run_seed with this Sim; every season's dict has "trades"."""
    sim = Sim(seed, points)
    out = []
    for s in range(1, seasons + 1):
        start = sim.snapshot()
        wins, lost_round = sim.play_season()
        order = sorted(range(32), key=lambda t: (-sim.sums[t], t))
        start.update({"season": s, "win_sd": statistics.pstdev(wins), "trades": dict(sim.trade_stats)})
        sim.offseason(wins, lost_round)
        start["bottom_three"] = sorted(order[-3:])
        out.append(start)
    return out


if __name__ == "__main__":
    seeds, seasons = int(sys.argv[1]), int(sys.argv[2])
    rows = [run_seed(seed, seasons) for seed in range(seeds)]
    flat = [row for run in rows for row in run]
    print("trades a league-season %.2f, picks %.2f; by position %s; by week %s" % (
        statistics.mean(r["trades"]["trades"] for r in flat), statistics.mean(r["trades"]["picks"] for r in flat),
        {k: sum(r["trades"]["by_position"].get(k, 0) for r in flat) for k in D.POSITIONS},
        {w: sum(r["trades"]["by_week"].get(w, 0) for r in flat) for w in range(1, 17)}))
    for s in range(seasons):
        print("season %2d: win sd %.2f  strength sd %.2f  trades %.1f  sd in season %.2f to %.2f" % (
            s + 1, statistics.mean(r[s]["win_sd"] for r in rows), statistics.mean(r[s]["sd_strength"] for r in rows),
            statistics.mean(r[s]["trades"]["trades"] for r in rows), statistics.mean(r[s]["trades"]["sd_before"] for r in rows),
            statistics.mean(r[s]["trades"]["sd_after"] for r in rows)))
