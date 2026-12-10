"""The fast run of the Franchise's league with the REAL stages 2 and 3 (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 5.4 C-F1, 16 SX.8c
C-F4): 20 seasons of a league on paper, the player's games decided like the computer's, the league a real LeagueRecord made by
`new_league`, the retirements and the development the real `extras\\franchise\\aging.py` code, the computer's results the real
`LeagueRecord` sums and `LeaguePlace`. STAND-INS remain for what SX.8d and SX.8e build: the draft, the roster cut and the fill (ported
from game\\tools\\soaks\\sim_league_sx8b.py to the league record; the fill is the real `aging.fill_places`) and the four weeks of extra work (design
8.1 T1: every team gives its first candidate a point in each of the weeks 2, 6, 10 and 14).

    run_seed(seed, seasons) -> list of dicts, one per season 1..seasons, taken at the start of the season (the league as it plays it):
        the win spread, the league's mean rating and age, the spread of the strengths, the group means, the champion's rank, the
        retirements that offseason and everything C-F1 and C-F4 need

Run directly it prints a summary of a few seeds. The calibration script is game\\tools\\soaks\\calibrate_aging_sx8c.py.
"""
import os
import random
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

import sim_league_sx8b as old  # noqa: E402  (its season play: the regular week and the play-offs)
from cfb.extras import tuning as T  # noqa: E402
from cfb.extras.franchise import aging  # noqa: E402
from cfb.extras.franchise import data as D  # noqa: E402
from cfb.extras.franchise.league import Player, new_league  # noqa: E402
from cfb.extras.franchise.strength import LeaguePlace  # noqa: E402
from cfb.game.names import load_surnames  # noqa: E402
from cfb.game.playoffs import TeamRef, end_of_regular_season  # noqa: E402
from cfb.game.rnd import GameRandom  # noqa: E402
from cfb.game.standings import Records  # noqa: E402

SURNAMES = load_surnames()
EXTRA_WORK_WEEKS = (2, 6, 10, 14)
CLASS_WEIGHTS = [("RB", 6), ("WR", 6), ("QB", 2), ("DL", 6), ("LB", 5), ("CB", 4), ("S", 2), ("RET", 2), ("K", 1), ("P", 1)]
POT_BONUS = {"high": 5, "average": 0, "low": -4}
YOUTH = {"high": 4, "average": 2, "low": 0}


AGE_BANDS = ((30, 32), (33, 35), (36, 39))
RATING_BANDS = ((40, 64), (65, 74), (75, 99))


def age_band(age):
    return next(i for i, (low, high) in enumerate(AGE_BANDS) if low <= age <= high)


def rating_band(rating):
    return next(i for i, (low, high) in enumerate(RATING_BANDS) if low <= rating <= high)


class FastLeague:
    # the borrowed season play of the SX.8b fast run (a regular week, a play-off game): they use self.below, self.rnd, self.r and
    # the counters of the scores
    regular_week = old.League.regular_week
    playoff_game = old.League.playoff_game

    def __init__(self, seed):
        self.r = random.Random(seed)
        self.rng = GameRandom(self.r)
        self.league = new_league(self.rng, SURNAMES, "Kim", 1, "20260101-000000")
        self.league.team = 0                         # no team of the player's: every released player may be dropped
        self.scores_total = self.scores_51 = self.scores_0 = 0
        self.last_retired = 0
        self.ret_stats = {}                          # (age band, rating band) -> [eligible, retired], all the offseasons of the league

    def below(self, n):
        return self.rng.below(n)

    def rnd(self, n):
        return self.rng.below(n) + 1

    # ----- the season -----

    def give_dev_points(self):
        """Design 8.1 T1: each of the four weeks every team gives its first candidate (the highest potential, then the lowest age,
        then the highest rating) a point when it has two candidates (24 or younger, high or average potential, under 3 points)."""
        league = self.league
        for team in range(1, D.TEAMS + 1):
            players = [p for p in league.active_of(team) if p is not None]
            for _ in EXTRA_WORK_WEEKS:
                cands = [p for p in players if p.age <= 24 and p.potential != "low" and p.points < 3]
                if len(cands) < 2:
                    continue
                cands.sort(key=lambda p: (D.POTENTIALS.index(p.potential), p.age, -p.rating, p.id))
                cands[0].points += 1

    def play_season(self):
        league = self.league
        self.sums = [league.strength_sum(t) for t in range(1, D.TEAMS + 1)]
        place = LeaguePlace(self.sums)
        records = Records()
        for _ in range(16):
            self.regular_week(records, place)
        self.give_dev_points()
        wins = [records.record(t // 4 + 1, t % 4 + 1)[0] for t in range(32)]
        res = end_of_regular_season(records, TeamRef(1, 1))
        idx = lambda ref: (ref.division - 1) * 4 + ref.place - 1
        lost_round = {}
        winners = []
        for v, h in [(idx(a), idx(b)) for a, b in res.pairings]:
            w, l = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[l] = 1
        byes = [idx(b) for b in res.byes]
        div, winners = list(zip(winners, byes)), []
        for v, h in div:
            w, l = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[l] = 2
        champ, winners = [(winners[0], winners[1]), (winners[2], winners[3])], []
        for v, h in champ:
            w, l = self.playoff_game(v, h, place)
            winners.append(w)
            lost_round[l] = 3
        w, l = self.playoff_game(winners[0], winners[1], place)
        lost_round[l] = 4
        lost_round[w] = 5
        return wins, lost_round

    # ----- the offseason: stages 2 and 3 are the real ones; the draft, the cut and the fill are stand-ins -----

    def offseason(self, wins, lost_round):
        league, rng = self.league, self.rng
        retiring = aging.plan_retirements(league, rng)
        self.last_retired = len(retiring)
        gone = {p.id for p in retiring}
        for p in aging.league_order(league):                      # invariant I2: the rate by age band and rating band (ages 30 to 39 draw)
            age = aging.aged(p)
            if 30 <= age < D.AGE_MAX:
                cell = self.ret_stats.setdefault((age_band(age), rating_band(p.rating)), [0, 0])
                cell[0] += 1
                cell[1] += p.id in gone
        aging.apply_aging(league, retiring)
        aging.apply_development(aging.plan_development(league, rng))
        self.standin_draft(wins, lost_round)
        self.standin_cut_and_fill()
        aging.drop_the_unkept(league)
        league.season += 1

    def partial_strength(self, team):
        num = den = 0
        for index, pid in enumerate(self.league.rosters[team - 1]):
            if pid:
                weight = D.WEIGHT[D.POSITION_OF_PLACE[index]]
                num += weight * self.league.players[pid].rating
                den += weight
        return (num + den // 2) // den if den else 0

    def standin_draft(self, wins, lost_round):
        league, rng = self.league, self.rng
        total = sum(w for _, w in CLASS_WEIGHTS)
        high, average = T.FR_ROOKIE_POTENTIAL_SHARES
        cls = []
        for _ in range(260):
            x = rng.below(total)
            for pos, w in CLASS_WEIGHTS:
                if x < w:
                    break
                x -= w
            true = 46 + rng.below(15) + rng.below(15)
            y = rng.below(100)
            pot = "high" if y < high else "average" if y < average else "low"
            age = 21 + rng.below(3)
            off = rng.below(7)
            cls.append([pos, true, pot, age, true - off + 3])
        strengths = [self.partial_strength(t) for t in range(1, 33)]
        out = [t for t in range(32) if t not in lost_round]
        out.sort(key=lambda t: (wins[t], strengths[t], t))
        order = list(out)
        for rd in (1, 2, 3, 4, 5):
            grp = [t for t in range(32) if lost_round.get(t) == rd]
            grp.sort(key=lambda t: (wins[t], strengths[t], t))
            order += grp
        # what each team has in each position (placed players and the rookies it drafts)
        present = [{pos: [] for pos in D.POSITIONS} for _ in range(32)]
        for t in range(32):
            for p in league.active_of(t + 1):
                if p is not None:
                    present[t][p.pos].append(p.rating)
        self.rookies = [[] for _ in range(32)]
        available = list(range(len(cls)))
        for rd in range(1, 8):
            for pick, t in enumerate(order, start=1):
                stats = {}
                for pos in D.POSITIONS:
                    ratings = present[t][pos]
                    stats[pos] = (len(ratings) < D.GROUP_SIZE[pos], min(ratings) if ratings else None)
                best, best_v = None, None
                for k in available:
                    pos, true, pot, age, mid = cls[k]
                    open_place, lowest = stats[pos]
                    v = mid + POT_BONUS[pot]
                    if open_place:
                        v += 12 if pos == "QB" else 8
                    elif lowest is not None and mid > lowest:
                        v += 3
                    if pos in ("K", "P", "RET") and not open_place:
                        v -= 10
                    if best_v is None or v > best_v:
                        best, best_v = k, v
                available.remove(best)
                pos, true, pot, age, mid = cls[best]
                player = Player(league.next_id, "R%d" % league.next_id, pos, true, pot, age, 0, true, [league.season, rd, pick], 0,
                                "active", 0, t + 1, -1)
                league.next_id += 1
                league.players[player.id] = player
                self.rookies[t].append(player)
                present[t][pos].append(true)

    def standin_cut_and_fill(self):
        league = self.league
        for t in range(1, D.TEAMS + 1):
            roster = league.rosters[t - 1]
            for position, places in D.PLACES_OF.items():
                group = [league.players[roster[i]] for i in places if roster[i]]
                group += [p for p in self.rookies[t - 1] if p.pos == position]
                group.sort(key=lambda p: (-(p.rating + (YOUTH[p.potential] if p.age <= 24 else 0)), p.age, p.id))
                keep, cut = group[:len(places)], group[len(places):]
                for p in cut:
                    p.status, p.place, p.left = "released", -1, league.season
                for i in places:
                    roster[i] = 0
                for i, p in zip(places, keep):
                    roster[i] = p.id
                    p.place = i
        aging.fill_places(league, self.rng, SURNAMES)

    # ----- the numbers -----

    def snapshot(self):
        league = self.league
        active = [p for p in league.players.values() if p.status == "active"]
        strengths = [league.strength(t) for t in range(1, D.TEAMS + 1)]
        groups = {g: statistics.mean(p.rating for p in active if p.pos == g) for g in D.POSITIONS}
        return {"mean_rating": statistics.mean(p.rating for p in active), "mean_age": statistics.mean(p.age for p in active),
                "sd_strength": statistics.pstdev(strengths), "min_strength": min(strengths), "max_strength": max(strengths),
                "groups": groups, "active": len(active)}


def run_seed(seed, seasons=20):
    """One league for `seasons` seasons: a list of dicts, one per season, taken at the start of the season with the season's win
    spread and the rank of the champion."""
    sim = FastLeague(seed)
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
        start["retired_after"] = sim.last_retired                # the retirements of the offseason that FOLLOWS this season
        out.append(start)
    out[-1]["scores"] = (sim.scores_total, sim.scores_51, sim.scores_0)       # of all the seasons of this league
    out[-1]["ret_stats"] = sim.ret_stats
    return out


if __name__ == "__main__":
    seeds, seasons = int(sys.argv[1]), int(sys.argv[2])
    rows = [run_seed(seed, seasons) for seed in range(seeds)]
    for s in range(seasons):
        print("season %2d: win sd %.2f  strength sd %.2f  mean rating %.1f  mean age %.1f  retired after %.0f  QB %.1f K %.1f" % (
            s + 1, statistics.mean(r[s]["win_sd"] for r in rows), statistics.mean(r[s]["sd_strength"] for r in rows),
            statistics.mean(r[s]["mean_rating"] for r in rows), statistics.mean(r[s]["mean_age"] for r in rows),
            statistics.mean(r[s]["retired_after"] for r in rows), statistics.mean(r[s]["groups"]["QB"] for r in rows),
            statistics.mean(r[s]["groups"]["K"] for r in rows)))
