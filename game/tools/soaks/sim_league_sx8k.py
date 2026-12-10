"""The fast run of the Franchise's league with INJURIES (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8k).

It is game\\tools\\soaks\\sim_league_sx8j.py (trades) with the injuries of the season: before the games of week n (2 to 16) the very function the program's weekly
preparation calls (`extras\\franchise\\injuries.after_games`, for the games of week n - 1, which in the program the preparation of week n draws) makes the
week's injuries, then the trades of the week (`trades.week`), then the computer's games of the week are decided with the teams' strengths as the injuries
leave them (`injuries.effective_sums` in the league's frame of the season's sums, `LeaguePlace(sums, effective)`: the program's `FranchiseHooks.place`
does the same); the play-off rounds (weeks 17 to 20) too. The fast run has no player's team (team 0): no game is played by the engine, so every team's
game injuries come from the weekly draw. SX8K_INJURIES=0 leaves the injuries out (the league as SX.8j left it, for the comparison of the as-built entry).

    run_seed(seed, seasons, points=True) -> as sim_league_sx8j.run_seed, and in every season's dict "injuries" (what the injuries of that season did)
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
import sim_league_sx8j as base  # noqa: E402
from cfb.extras.franchise import data as D  # noqa: E402
from cfb.extras.franchise import injuries as INJ  # noqa: E402
from cfb.extras.franchise import trades as TR  # noqa: E402
from cfb.extras.franchise.strength import LeaguePlace  # noqa: E402
from cfb.game.playoffs import TeamRef, end_of_regular_season  # noqa: E402
from cfb.game.standings import Records  # noqa: E402


def new_stats():
    return {"new": 0, "worse": 0, "by_position": {}, "out_weeks": 0, "not_playing": 0, "hurt_max": 0, "stand_in_weeks": 0, "qb_stand_in_weeks": 0,
            "loss": 0, "team_weeks": 0, "games": {}}


class Sim(base.Sim):
    def __init__(self, seed, points=True, trades=None, injuries=None):
        super().__init__(seed, points, trades)
        self.injuries_on = os.environ.get("SX8K_INJURIES", "1") != "0" if injuries is None else injuries
        self.injury_stats = new_stats()

    def week_place(self, league, week):
        """The place of the teams in the computer's games of `week`: the season's sums moved by the injuries of the week (the program's FranchiseHooks.place)."""
        if not self.injuries_on:
            return LeaguePlace(league.sums)
        effective = INJ.effective_sums(league, week)
        stats = self.injury_stats
        if week <= D.REGULAR_WEEKS:
            for team in range(1, D.TEAMS + 1):
                hurt = INJ.hurt_of(league, team, week)
                stats["hurt_max"] = max(stats["hurt_max"], len(hurt))
                table = INJ.lineup(league, team, week, staff=True)
                playing = {entry[0] for entry in table}
                stats["not_playing"] += sum(1 for player, _state in hurt if player.id not in playing)
                stats["out_weeks"] += sum(1 for _player, state in hurt if state == D.STATUS_OUT)
                stands = [entry for entry in table if not isinstance(entry[0], int)]
                stats["stand_in_weeks"] += 1 if stands else 0
                stats["qb_stand_in_weeks"] += 1 if not isinstance(table[D.PLACES_OF["QB"][0]][0], int) else 0
                stats["loss"] += league.sums[team - 1] - effective[team - 1]
                stats["team_weeks"] += 1
        return LeaguePlace(league.sums, effective)

    def play_season(self):
        """sim_league_sx8j's season with the injuries of each week before its trades and its games, and the play-off rounds with the injuries of their week."""
        league = self.league
        league.sums = [league.strength_sum(t) for t in range(1, D.TEAMS + 1)]
        self.sums = list(league.sums)
        self.week_no = 0
        self.week_results = []
        self.news_stats = {"weeks": 0, "lines": 0, "uncut": 0, "cut_weeks": 0, "events": {pool: 0 for pool in base.base.POOLS},
                           "upset_weeks": {gap: 0 for gap in base.base.UPSET_GAPS}, "points_given": 0}
        stats = self.trade_stats = {"trades": 0, "picks": 0, "by_position": {}, "by_week": {}, "rating_moved": 0, "age_moved": 0,
                                    "sd_before": statistics.pstdev(league.sums) / D.WEIGHT_SUM}
        hurt = self.injury_stats = new_stats()
        records = Records()
        for week in range(1, 17):
            if self.injuries_on and week >= 2:
                done = INJ.after_games(league, week - 1, self.rng, kit.SURNAMES, played=())
                hurt["new"] += len(done.new)
                hurt["worse"] += len(done.worse)
                for pid, _kind, _week in done.new:
                    position = league.players[pid].pos
                    hurt["by_position"][position] = hurt["by_position"].get(position, 0) + 1
            if self.trades_on:
                made, offers = TR.week(league, week, base.records_list(records))
                assert not offers, "the fast run has no player's team"
                for trade in made:
                    pa, pb = league.players[trade.give_a], league.players[trade.give_b]
                    stats["trades"] += 1
                    stats["picks"] += len(trade.picks_a) + len(trade.picks_b)
                    stats["by_position"][pa.pos] = stats["by_position"].get(pa.pos, 0) + 1
                    stats["by_week"][week] = stats["by_week"].get(week, 0) + 1
                    stats["rating_moved"] += abs(pa.rating - pb.rating)
                    stats["age_moved"] += abs(pa.age - pb.age)
            self.regular_week(records, self.week_place(league, week))
        stats["sd_after"] = statistics.pstdev(league.sums) / D.WEIGHT_SUM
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

    def offseason(self, wins, lost_round):
        INJ.end_of_season(self.league)                           # the program's offseason begins with it (offseason.run, before stage 1)
        super().offseason(wins, lost_round)


def run_seed(seed, seasons=20, points=True):
    """As sim_league_sx8j.run_seed with this Sim; every season's dict has "injuries"."""
    sim = Sim(seed, points)
    out = []
    for s in range(1, seasons + 1):
        start = sim.snapshot()
        wins, lost_round = sim.play_season()
        order = sorted(range(32), key=lambda t: (-sim.sums[t], t))
        start.update({"season": s, "win_sd": statistics.pstdev(wins), "trades": dict(sim.trade_stats), "injuries": dict(sim.injury_stats)})
        sim.offseason(wins, lost_round)
        start["bottom_three"] = sorted(order[-3:])
        out.append(start)
    return out


if __name__ == "__main__":
    seeds, seasons = int(sys.argv[1]), int(sys.argv[2])
    rows = [run_seed(seed, seasons) for seed in range(seeds)]
    flat = [row for run in rows for row in run]
    per_team = [r["injuries"]["new"] / D.TEAMS for r in flat]
    print("new injuries a team-season %.2f (sd %.2f over league-seasons), hurt worse %.2f, out player-weeks a team-season %.2f, not playing %.2f, most hurt "
          "at once %d, stand-in team-weeks %.2f a league-season (quarterback %.2f), strength lost a team-week %.2f rating points" % (
              statistics.mean(per_team), statistics.pstdev(per_team), statistics.mean(r["injuries"]["worse"] / D.TEAMS for r in flat),
              statistics.mean(r["injuries"]["out_weeks"] / D.TEAMS for r in flat), statistics.mean(r["injuries"]["not_playing"] / D.TEAMS for r in flat),
              max(r["injuries"]["hurt_max"] for r in flat), statistics.mean(r["injuries"]["stand_in_weeks"] for r in flat),
              statistics.mean(r["injuries"]["qb_stand_in_weeks"] for r in flat),
              sum(r["injuries"]["loss"] for r in flat) / max(1, sum(r["injuries"]["team_weeks"] for r in flat)) / D.WEIGHT_SUM))
    print("by position: %s" % {k: sum(r["injuries"]["by_position"].get(k, 0) for r in flat) for k in D.POSITIONS})
    for s in range(seasons):
        print("season %2d: win sd %.2f  strength sd %.2f  injuries a team %.1f" % (
            s + 1, statistics.mean(r[s]["win_sd"] for r in rows), statistics.mean(r[s]["sd_strength"] for r in rows),
            statistics.mean(r[s]["injuries"]["new"] / D.TEAMS for r in rows)))
