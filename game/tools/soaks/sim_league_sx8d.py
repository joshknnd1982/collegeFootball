"""The fast run of the Franchise's league with the REAL offseason (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 5.4 C-F1, 6.2 C-F4, 16 SX.8d).

20 seasons of a league on paper, the player's games decided like the computer's. Since SX.8d every stage of the offseason is the real code
of `extras\\franchise\\`: the retirements and the development (`aging.py`), the draft class, the order, every pick, the roster cut and the
fill (`draft.py` and `aging.fill_places`). The only stand-in left is the four weeks of extra work (SX.8e's weekly item: design 8.1 T1, every
team gives its first candidate a point in each of the weeks 2, 6, 10 and 14), switched on by default; with `points=False` (SX8D_POINTS=0)
nothing gives a development point, which is what the BUILD ALONE does until SX.8e (B-P75).

    run_seed(seed, seasons, points=True) -> a list of dicts, one per season 1..seasons, taken at the start of the season (the league as it
        plays it): the win spread, the league's mean rating and age, the spread of the strengths, the group means, the lowest mean of a
        team's group (I5), the retirements and the releases of the offseason that follows, and in the last dict the run's totals:
        careers of the players who left (C-F5), the drafted players' ratings at age 25 by round (C-F6) and the retirement table (I2).

Run directly it prints a summary of a few seeds. The calibration script is work\\calibrate_draft_sx8d.py.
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

import sim_league_sx8c as base  # noqa: E402  (the season play, the points, the snapshot)
from cfb.extras.franchise import aging  # noqa: E402
from cfb.extras.franchise import data as D  # noqa: E402
from cfb.extras.franchise import draft as DR  # noqa: E402

SURNAMES = base.SURNAMES


def later_on():
    """SX.8m's items (the camp, the undrafted free agents, the compensatory picks) are in the fast run unless SX8M_LATER=0 (the comparison with SX.8l)."""
    return os.environ.get("SX8M_LATER", "1") != "0"
SECOND_SEASON_OF_LEAGUE = 1


class Sim(base.FastLeague):
    def __init__(self, seed, points=True):
        super().__init__(seed)
        self.points = points
        self.first_new_id = self.league.next_id           # a player with this ID or more entered after the league was made
        self.leavers = []                                  # (seasons played, entered after the start) of every player who left
        self.tracked = {}                                  # pid -> [round, draft season, rating at 25 or None, the age he left at or None]
        self.last_released = 0
        self.last_resign_gone = 0
        self.picks_made = 0
        self.last_camp = self.last_udfa = self.last_comp = None
        self.last_moves = []

    def give_dev_points(self):
        if self.points:
            super().give_dev_points()

    def play_season(self):
        self.league.sums = [self.league.strength_sum(t) for t in range(1, D.TEAMS + 1)]
        return super().play_season()

    # ----- the real offseason -----

    def offseason(self, wins, lost_round):
        league, rng = self.league, self.rng
        league.history = [{"season": league.season, "wins": wins, "finish": [lost_round.get(t, 0) for t in range(D.TEAMS)]}]
        retiring = aging.plan_retirements(league, rng)
        self.last_retired = len(retiring)
        gone = {p.id for p in retiring}
        for p in aging.league_order(league):                      # invariant I2: the rate by age band and rating band (ages 30 to 39 draw)
            age = aging.aged(p)
            if 30 <= age < D.AGE_MAX:
                cell = self.ret_stats.setdefault((base.age_band(age), base.rating_band(p.rating)), [0, 0])
                cell[0] += 1
                cell[1] += p.id in gone
        aging.apply_aging(league, retiring)
        for p in retiring:
            self.leavers.append((p.seasons, p.id >= self.first_new_id))
            if p.id in self.tracked:
                self.tracked[p.id][3] = p.age                       # the age he had when he left (C-F6)
        self.settle_camp(league)                                 # SX.8m: every team's camp focus and points, before the progression is drawn
        aging.apply_development(aging.plan_development(league, rng))
        self.settle_contracts(league)                            # SX.8h: stage 7, the expiring contracts (every team is a computer team here)
        self.settle_market(league)                               # SX.8i: stage 8, free agency (the very rules the program calls)
        draft = DR.Draft.create(league, rng, SURNAMES)
        while not draft.done:
            _, _, team = draft.next_slot()
            draft.make_pick(team, draft.best_for(team))
        self.settle_undrafted(draft)                             # SX.8m: the undrafted free agents, right after the last pick
        for pid in (row[2] for row in draft.picks):
            self.tracked[pid] = [league.players[pid].drafted[1], league.season, None, None]
        waiting = DR.waiting_by_team(league)
        plans = {t: DR.staff_cut(league, t, waiting) for t in range(1, D.TEAMS + 1)}      # SX.8g: with the players let go for the cap
        self.watch_churn(plans)
        self.last_released = DR.apply_cut(league, plans, waiting)
        for released in plans.values():
            for p in released:
                self.leavers.append((p.seasons, p.id >= self.first_new_id))
                if p.id in self.tracked:
                    self.tracked[p.id][3] = p.age
        aging.fill_places(league, rng, SURNAMES)
        league.draft, league.pick_no = None, 0
        aging.drop_the_unkept(league)
        league.season += 1
        from cfb.extras.franchise import comp as CMP
        CMP.drop_past(league)                                    # SX.8m: as stage 6 (the fast run has no tag, so no pick is owed)

    def settle_contracts(self, league):
        """Stage 7 for every team, the very code the program runs (`resign.run_teams`). SX8H_RESIGN=0 puts the old stand-in back (everybody whose
        contract ran out is signed again at the market price, after the development), for the comparison the as-built entry of SX.8h makes."""
        from cfb.extras.franchise import contracts as CT
        from cfb.extras.franchise import resign
        self.last_resign_gone = 0
        self.resign_gone, self.resign_signed = [], set()
        if os.environ.get("SX8H_RESIGN", "1") == "0":
            for p in aging.league_order(league):
                if p.years == 0:
                    CT.sign(p, *CT.market_contract(p))
            return
        ending = {p.id for p in league.players.values() if p.status == "active" and p.years == 0}
        outcome = resign.run_teams(league)
        self.last_resign_gone = len(outcome.gone)
        self.resign_gone = list(outcome.gone)                    # SX.8i: they are free agents now; the ones nobody signs are the leavers (settle_market)
        self.resign_signed = {pid for pid in ending if league.players[pid].status == "active"}

    def leave_unsigned(self):
        for p in self.resign_gone:
            if p.status != "active":
                self.leavers.append((p.seasons, p.id >= self.first_new_id))
                if p.id in self.tracked:
                    self.tracked[p.id][3] = p.age

    def settle_market(self, league):
        """Stage 8 for every team: the very code the program runs (`market.run_market`). SX8I_MARKET=0 leaves it out (the league as SX.8h left it,
        for the comparison the as-built entry of SX.8i makes): the players let go simply leave."""
        from cfb.extras.franchise import market
        self.market_signed = set()
        self.last_market = None
        if os.environ.get("SX8I_MARKET", "1") != "0":
            pool = market.pool(league)
            empties = sum(count for team in range(1, D.TEAMS + 1) for _, count in market.open_places(league, team))
            rounds = market.run_market(league)
            signed = [(player, bid) for result in rounds for player, bid in result.signed]
            self.market_signed = {player.id for player, _ in signed}
            self.last_moves = [m for result in rounds for m in result.moves]
            if later_on():                                       # SX.8m: the compensatory picks of next year's draft, the very rule stage 8 calls
                from cfb.extras.franchise import comp as CMP
                self.last_comp = CMP.award(league, self.last_moves)
            self.last_market = {"pool": len(pool), "pool_rating": sum(p.rating for p in pool),
                                "pool_stars": sum(p.rating >= D.FREE_STAR_RATING for p in pool),
                                "empties": empties, "signed": len(signed), "signed_rating": sum(p.rating for p, _ in signed),
                                "signed_stars": sum(p.rating >= D.FREE_STAR_RATING for p, _ in signed),
                                "contested": sum(len(d.ranked) > 1 for r in rounds for d in r.decisions),
                                "passed": sum(len(d.passed) for r in rounds for d in r.decisions),
                                "signed_by_round": [len(r.signed) for r in rounds]}
        self.leave_unsigned()

    def settle_camp(self, league):
        """Stage 3's camp (SX.8m): every team takes the staff's focus (`camp.apply`, the very rule the program calls); SX8M_LATER=0 leaves it out."""
        self.last_camp = None
        if later_on():
            from cfb.extras.franchise import camp
            self.last_camp = camp.apply(league)

    def settle_undrafted(self, draft):
        """Stage 4's undrafted free agents (SX.8m): every team's offers judged together (`undrafted.run`), the very rule the program calls; SX8M_LATER=0
        leaves them out."""
        self.last_udfa = None
        if later_on():
            from cfb.extras.franchise import undrafted
            self.last_udfa = undrafted.run(draft)

    def watch_churn(self, plans):
        """The cut's releases of players signed in this offseason's market (information: the churn of signing a free agent a draft pick then displaces), and
        the dead money they cost (worked out from the contract before the release)."""
        from cfb.extras.franchise import contracts as CT
        released = [p for players in plans.values() for p in players]
        self.churn = {"released": len(released), "market": sum(p.id in self.market_signed for p in released),
                      "resigned": sum(p.id in self.resign_signed for p in released),
                      "dead": sum(CT.dead_money(p) for p in released),
                      "dead_market": sum(CT.dead_money(p) for p in released if p.id in self.market_signed),
                      "dead_resigned": sum(CT.dead_money(p) for p in released if p.id in self.resign_signed)}

    # ----- the numbers -----

    def snapshot(self):
        league = self.league
        out = super().snapshot()
        lowest = 99.0
        for team in range(1, D.TEAMS + 1):
            roster = league.rosters[team - 1]
            for position, places in D.PLACES_OF.items():
                if not places:
                    continue                                       # (D-149: OL and LS have no places)
                lowest = min(lowest, statistics.mean(league.players[roster[i]].rating for i in places))
        out["lowest_team_group"] = lowest
        for pid, row in self.tracked.items():                     # C-F6: the rating of a drafted player at 25
            player = league.players.get(pid)
            if row[2] is None and row[3] is None and player is not None and player.status == "active" and player.age == 25:
                row[2] = player.rating
        return out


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
                      "bottom_rank_wins": statistics.mean(wins[t] for t in order[-8:])})
        sim.offseason(wins, lost_round)
        start["retired_after"] = sim.last_retired
        start["released_after"] = sim.last_released
        start["bottom_three"] = sorted(order[-3:])
        out.append(start)
    final = sim.snapshot()                                          # the league after the last offseason (a record of C-F6's age-25 ratings)
    cohort = {}
    for pid, (round_no, season, at25, left_age) in sim.tracked.items():
        left_before_25 = at25 is None and left_age is not None and left_age < 25       # he left (retired or released) younger than 25
        cohort.setdefault(round_no, []).append((season, at25, left_before_25))
    out[-1].update({"scores": (sim.scores_total, sim.scores_51, sim.scores_0), "ret_stats": sim.ret_stats, "leavers": sim.leavers,
                    "cohort": cohort, "final": final})
    return out


if __name__ == "__main__":
    seeds, seasons = int(sys.argv[1]), int(sys.argv[2])
    points = os.environ.get("SX8D_POINTS", "1") != "0"
    rows = [run_seed(seed, seasons, points) for seed in range(seeds)]
    for s in range(seasons):
        print("season %2d: win sd %.2f  strength sd %.2f  mean rating %.1f  mean age %.1f  retired %.0f released %.0f  low group %.1f  QB %.1f K %.1f" % (
            s + 1, statistics.mean(r[s]["win_sd"] for r in rows), statistics.mean(r[s]["sd_strength"] for r in rows),
            statistics.mean(r[s]["mean_rating"] for r in rows), statistics.mean(r[s]["mean_age"] for r in rows),
            statistics.mean(r[s]["retired_after"] for r in rows), statistics.mean(r[s]["released_after"] for r in rows),
            statistics.mean(r[s]["lowest_team_group"] for r in rows), statistics.mean(r[s]["groups"]["QB"] for r in rows),
            statistics.mean(r[s]["groups"]["K"] for r in rows)))
