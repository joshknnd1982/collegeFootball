"""The fast run of the Franchise's league with the REAL offseason and the REAL extra-work item (cfb only, rule 0.13;
NFL_FRANCHISE_DESIGN 5.4 C-F1, 6.2 C-F4, 8.1 T1 and 8.3, 16 SX.8e).

It is game\\tools\\soaks\\sim_league_sx8d.py with the last stand-in gone: the four weeks of extra work are `extras\\franchise\\todo.py`
`computer_extra_work`, called in the week it belongs to (2, 6, 10 and 14) for every team (the fast run has no player's team, so every
team is a computer team: C-F4 counts the points as the build gives them). The news is measured on the way: after each of the weeks 1 to
15 the events the rules of `extras\\franchise\\news.py` make from the results of the season so far (the scores are the score table's, the
strengths those of the start of the season), counted without the cut at FR_NEWS_MAX and with it, and the share of weeks with an upset
at the gaps 3, 4 and 5 rating points (design 8.3: FR_UPSET_GAP is 4).

    run_seed(seed, seasons, points=True) -> as sim_league_sx8d.run_seed, and in every season's dict "news" (the counts of that season)
"""
import os
import statistics
import sys
from types import SimpleNamespace

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")      # the reports go into the gitignored work folder
os.makedirs(REPORTS, exist_ok=True)
for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests"), HERE):
    if path not in sys.path:
        sys.path.insert(0, path)
sys.modules["numpy"] = None

import sim_league_sx8b as old  # noqa: E402  (its regular week: the score index, the redraw, the winner)
import sim_league_sx8d as base  # noqa: E402
from cfb.extras import tuning as T  # noqa: E402
from cfb.extras.franchise import data as D  # noqa: E402
from cfb.extras.franchise import news, todo  # noqa: E402

POOLS = D.NEWS_POOLS
T_ = old.T_
UPSET_GAPS = (3, 4, 5)


class Sim(base.Sim):
    def __init__(self, seed, points=True):
        super().__init__(seed, points)
        self.week_no = 0
        self.week_results = []
        self.news_stats = {}

    # ----- the season: the same week as the fast run's, with its results kept and the real extra work in its week -----

    def play_season(self):
        self.week_no = 0
        self.week_results = []
        self.news_stats = {"weeks": 0, "lines": 0, "uncut": 0, "cut_weeks": 0, "events": {pool: 0 for pool in POOLS},
                           "upset_weeks": {gap: 0 for gap in UPSET_GAPS}, "points_given": 0}
        return super().play_season()

    def give_dev_points(self):
        return None                                           # the real item runs inside the weeks (regular_week)

    def regular_week(self, records, place):
        self.week_no += 1
        week = self.week_no
        played = [False] * 32
        for _ in range(16):
            while True:
                a_team = self.below(32)
                if not played[a_team]:
                    break
            a = place.index(a_team + 1, self.rnd(32))
            played[a_team] = True
            while True:
                b_team = self.below(32)
                if not played[b_team]:
                    break
            played[b_team] = True
            while True:
                b = place.index(b_team + 1, self.rnd(32))
                if T_(b) != T_(a):
                    break
            w, l = (b_team, a_team) if a <= b else (a_team, b_team)
            records.win(w // 4 + 1, w % 4 + 1)
            records.loss(l // 4 + 1, l % 4 + 1)
            winner_score, loser_score = (T_(b), T_(a)) if a <= b else (T_(a), T_(b))
            self.week_results.append([0, week, w + 1, l + 1, winner_score, loser_score])
            for score in (T_(a), T_(b)):
                self.scores_total += 1
                self.scores_51 += score == 51
                self.scores_0 += score == 0
        if self.points:
            self.news_stats["points_given"] += todo.computer_extra_work(self.league, week)
        if week <= D.NEWS_LAST_WEEK:
            self.measure_news(week)

    def measure_news(self, week):
        view = SimpleNamespace(results=self.week_results, team=1, sums=self.sums, history=[])    # no earlier seasons: NWM counts one season's wins
        stats = self.news_stats
        cut = news.week_events(view, week)
        keep_max, keep_gap = T.FR_NEWS_MAX, T.FR_UPSET_GAP
        try:
            T.FR_NEWS_MAX = 99
            everything = news.week_events(view, week)
            for gap in UPSET_GAPS:
                T.FR_UPSET_GAP = gap
                stats["upset_weeks"][gap] += any(e.pool == "NWU" for e in news.week_events(view, week))
        finally:
            T.FR_NEWS_MAX, T.FR_UPSET_GAP = keep_max, keep_gap
        stats["weeks"] += 1
        stats["lines"] += len(cut)
        stats["uncut"] += len(everything)
        stats["cut_weeks"] += len(everything) > len(cut)
        for event in everything:
            stats["events"][event.pool] += 1


def run_seed(seed, seasons=20, points=True):
    sim = Sim(seed, points)
    out = []
    for s in range(1, seasons + 1):
        start = sim.snapshot()
        wins, lost_round = sim.play_season()
        champion = next(t for t, r in lost_round.items() if r == 5)
        order = sorted(range(32), key=lambda t: (-sim.sums[t], t))
        start.update({"season": s, "win_sd": statistics.pstdev(wins), "champion_rank": order.index(champion) + 1,
                      "best_wins": max(wins), "worst_wins": min(wins),
                      "top_rank_wins": statistics.mean(wins[t] for t in order[:8]),
                      "bottom_rank_wins": statistics.mean(wins[t] for t in order[-8:]), "news": sim.news_stats})
        sim.offseason(wins, lost_round)
        start["retired_after"] = sim.last_retired
        start["released_after"] = sim.last_released
        start["bottom_three"] = sorted(order[-3:])
        out.append(start)
    final = sim.snapshot()
    cohort = {}
    for pid, (round_no, season, at25, left_age) in sim.tracked.items():
        left_before_25 = at25 is None and left_age is not None and left_age < 25
        cohort.setdefault(round_no, []).append((season, at25, left_before_25))
    out[-1].update({"scores": (sim.scores_total, sim.scores_51, sim.scores_0), "ret_stats": sim.ret_stats, "leavers": sim.leavers,
                    "cohort": cohort, "final": final})
    return out


if __name__ == "__main__":
    seeds, seasons = int(sys.argv[1]), int(sys.argv[2])
    rows = [run_seed(seed, seasons, os.environ.get("SX8E_POINTS", "1") != "0") for seed in range(seeds)]
    for s in range(seasons):
        print("season %2d: win sd %.2f  mean rating %.1f  mean age %.1f  low group %.1f  QB %.1f  points given %.0f  news lines %.2f a week" % (
            s + 1, statistics.mean(r[s]["win_sd"] for r in rows), statistics.mean(r[s]["mean_rating"] for r in rows),
            statistics.mean(r[s]["mean_age"] for r in rows), statistics.mean(r[s]["lowest_team_group"] for r in rows),
            statistics.mean(r[s]["groups"]["QB"] for r in rows), statistics.mean(r[s]["news"]["points_given"] for r in rows),
            statistics.mean(r[s]["news"]["lines"] / r[s]["news"]["weeks"] for r in rows)))
