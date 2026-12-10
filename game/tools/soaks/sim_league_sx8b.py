"""The fast run of the Franchise's league (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 5.4 C-F1, 16 SX.8b): 20 seasons of a league on
paper, the player's games decided like the computer's, with STAND-INS for the offseason (aging, retirement, the draft, the roster cut
and the fill, the four weeks of extra work), until SX.8c to SX.8e build the real ones (SX.8f runs it again with them).

Adapted from the independent reviewer's simulation of SX.8 (work\\review_sx8_scratch\\sim_league.py, kept as written there): the rules of
design 4.5, 6, 7 and 8.1 as the design states them, with this session's change: the computer's results come from the REAL
`LeaguePlace` (extras/franchise/strength.py: the shift of the score index and the lean of the play-off coin by the team's place in
its league), the real score table and the engine's own draws (the free team drawn again while it has played, the index drawn
again while the scores are equal).

    run_seed(seed, seasons) -> list of dicts, one per season 1..seasons: the win spread, the league's mean rating and age, the spread
                               of the strengths, the group means, the champion's rank and the numbers C-F1 to C-F4 need

It is a library for the calibration scripts; running it prints a summary of a few seeds.
"""
import math
import os
import random
import statistics
import sys

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests")):
    if path not in sys.path:
        sys.path.insert(0, path)
sys.modules["numpy"] = None

from cfb.extras import tuning as T  # noqa: E402
from cfb.extras.franchise.strength import LeaguePlace  # noqa: E402
from cfb.game.playoffs import SCORE_TABLE, TeamRef, end_of_regular_season  # noqa: E402
from cfb.game.standings import Records  # noqa: E402

GROUPS = ["RB", "WR", "DL", "LB", "CB", "S", "RET", "K", "P", "QB"]
COUNT = {"RB": 6, "WR": 6, "DL": 6, "LB": 5, "CB": 4, "S": 2, "RET": 2, "K": 1, "P": 1, "QB": 1}
WEIGHT = {"RB": 2, "WR": 2, "DL": 2, "LB": 2, "CB": 2, "S": 2, "RET": 1, "K": 4, "P": 2, "QB": 12}
WINDOW = {"RB": (24, 27), "WR": (25, 29), "QB": (26, 32), "DL": (25, 29), "LB": (25, 29), "CB": (25, 28),
          "S": (25, 29), "RET": (24, 27), "K": (26, 34), "P": (26, 34)}
CLASS_WEIGHTS = [("RB", 6), ("WR", 6), ("QB", 2), ("DL", 6), ("LB", 5), ("CB", 4), ("S", 2), ("RET", 2), ("K", 1), ("P", 1)]
HIGH, AVG, LOW = 0, 1, 2
EXTRA_WORK_WEEKS = (2, 6, 10, 14)         # design 8.1 T1: every team gives its first candidate a point in these four weeks
assert sum(COUNT.values()) == 34 and sum(COUNT[g] * WEIGHT[g] for g in GROUPS) == 78


def T_(i):
    return SCORE_TABLE[i - 1]


class P:
    __slots__ = ("id", "pos", "rating", "pot", "age", "seasons", "peak", "dev", "team", "rnd", "season_drafted", "r25")

    def __init__(self, pid, pos, rating, pot, age, seasons):
        self.id, self.pos, self.rating, self.pot, self.age, self.seasons = pid, pos, rating, pot, age, seasons
        self.peak, self.dev, self.team, self.rnd, self.season_drafted, self.r25 = rating, 0, None, 0, 0, None


class League:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.next_id = 1
        self.players = {}
        self.teams = [{g: [] for g in GROUPS} for _ in range(32)]
        self.season = 1
        self.sums = []
        self.scores_total = self.scores_51 = self.scores_0 = 0
        for t in range(32):
            level = self.below(T.FR_TEAM_LEVEL_SPAN) + T.FR_TEAM_LEVEL_LOW
            for g in GROUPS:
                for _ in range(COUNT[g]):
                    rating = max(40, min(99, T.FR_RATING_BASE + self.below(T.FR_RATING_DRAW) + self.below(T.FR_RATING_DRAW) + level))
                    x = self.below(100)
                    high, average = T.FR_POTENTIAL_SHARES
                    pot = HIGH if x < high else AVG if x < average else LOW
                    base, a, b, c = T.FR_START_AGE
                    age = base + self.below(a) + self.below(b) + self.below(c)
                    if g in ("K", "P"):
                        age += self.below(T.FR_START_AGE_KICKER)
                    self.add(t, g, rating, pot, age, max(0, age - 22))

    def below(self, n):
        return min(int(self.r.random() * n), n - 1)

    def rnd(self, n):
        return self.below(n) + 1

    def add(self, t, g, rating, pot, age, seasons):
        p = P(self.next_id, g, rating, pot, age, seasons)
        self.next_id += 1
        p.team = t
        self.players[p.id] = p
        self.teams[t][g].append(p.id)
        return p

    def strength_sum(self, t):
        return sum(WEIGHT[g] * self.players[i].rating for g in GROUPS for i in self.teams[t][g])

    def strength(self, t):
        return (self.strength_sum(t) + 39) // 78

    # ----- the season -----

    def regular_week(self, records, place):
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
            for score in (T_(a), T_(b)):                          # the scores the player hears (the clamp piles draws on the ends)
                self.scores_total += 1
                self.scores_51 += score == 51
                self.scores_0 += score == 0

    def playoff_game(self, visitor, home, place):
        p = place.playoff_per_mille(visitor + 1, home + 1)
        return (visitor, home) if self.r.random() * 1000 < p else (home, visitor)

    def give_dev_points(self):
        """Design 8.1 T1 as the design states it: each of the four weeks every team gives its first candidate (the highest potential,
        then the lowest age, then the highest rating) a development point when it has two candidates (24 or younger, high or average
        potential, under 3 points)."""
        for t in range(32):
            for _ in EXTRA_WORK_WEEKS:
                cands = [self.players[i] for g in GROUPS for i in self.teams[t][g]]
                cands = [p for p in cands if p.age <= 24 and p.pot in (HIGH, AVG) and p.dev < 3]
                if len(cands) < 2:
                    continue
                cands.sort(key=lambda p: (p.pot, p.age, -p.rating, p.id))
                cands[0].dev += 1

    def play_season(self):
        self.sums = [self.strength_sum(t) for t in range(32)]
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

    # ----- the offseason (stand-ins for SX.8c and SX.8d) -----

    def offseason(self, wins, lost_round):
        for t in range(32):
            for g in GROUPS:
                for i in self.teams[t][g]:
                    p = self.players[i]
                    p.age += 1
                    p.seasons += 1
        for t in range(32):
            for g in GROUPS:
                keep = []
                for i in self.teams[t][g]:
                    p = self.players[i]
                    retire = False
                    if p.age >= 40:
                        retire = True
                    elif p.age >= 30:
                        risk = max(0, min(1000, (p.age - 29) * 110 - (p.rating - 70) * 6))
                        retire = self.below(1000) < risk
                    if retire:
                        del self.players[i]
                    else:
                        keep.append(i)
                self.teams[t][g] = keep
        for t in range(32):
            for g in GROUPS:
                for i in self.teams[t][g]:
                    p = self.players[i]
                    lo, hi = WINDOW[g]
                    if p.age < lo:
                        base = (5, 3, 1)[p.pot]
                    elif p.age <= hi:
                        base = (1, 0, 0)[p.pot]
                    else:
                        base = -min(6, 1 + p.age - hi)
                    p.rating = max(40, min(99, p.rating + base + self.below(5) - 2 + p.dev))
                    p.peak = max(p.peak, p.rating)
                    p.dev = 0
        cls = []
        total = sum(w for _, w in CLASS_WEIGHTS)
        for _ in range(260):
            x = self.below(total)
            for pos, w in CLASS_WEIGHTS:
                if x < w:
                    break
                x -= w
            true = 46 + self.below(15) + self.below(15)
            y = self.below(100)
            pot = HIGH if y < 25 else AVG if y < 75 else LOW
            age = 21 + self.below(3)
            off = self.below(7)
            cls.append([pos, true, pot, age, true - off + 3])
        strengths_now = [self.strength_partial(t) for t in range(32)]
        out = [t for t in range(32) if t not in lost_round]
        out.sort(key=lambda t: (wins[t], strengths_now[t], t))
        order = list(out)
        for rd in (1, 2, 3, 4, 5):
            grp = [t for t in range(32) if lost_round.get(t) == rd]
            grp.sort(key=lambda t: (wins[t], strengths_now[t], t))
            order += grp
        available = list(range(len(cls)))
        for rnd_no in range(1, 8):
            for t in order:
                best, best_v = None, None
                for k in available:
                    pos, true, pot, age, mid = cls[k]
                    v = mid + (5, 0, -4)[pot]
                    grp = self.teams[t][pos]
                    open_place = len(grp) < COUNT[pos]
                    if open_place:
                        v += 12 if pos == "QB" else 8
                    lowest = min((self.players[i].rating for i in grp), default=None)
                    if lowest is not None and mid > lowest and not open_place:
                        v += 3
                    if pos in ("K", "P", "RET") and not open_place:
                        v -= 10
                    if best_v is None or v > best_v:
                        best, best_v = k, v
                available.remove(best)
                pos, true, pot, age, mid = cls[best]
                p = self.add(t, pos, true, pot, age, 0)
                p.rnd, p.season_drafted = rnd_no, self.season
        for t in range(32):
            for g in GROUPS:
                grp = [self.players[i] for i in self.teams[t][g]]
                grp.sort(key=lambda p: (-(p.rating + ((4, 2, 0)[p.pot] if p.age <= 24 else 0)), p.age, p.id))
                keep, cut = grp[:COUNT[g]], grp[COUNT[g]:]
                for p in cut:
                    del self.players[p.id]
                while len(keep) < COUNT[g]:
                    x = self.below(100)
                    pot = HIGH if x < 25 else AVG if x < 75 else LOW
                    rating = (50 + self.below(11)) if COUNT[g] <= 2 else (45 + self.below(11))
                    p = P(self.next_id, g, rating, pot, 22, 0)
                    self.next_id += 1
                    p.team = t
                    self.players[p.id] = p
                    keep.append(p)
                keep.sort(key=lambda p: (-p.rating, p.id))
                self.teams[t][g] = [p.id for p in keep]
        self.season += 1

    def strength_partial(self, t):
        num = sum(WEIGHT[g] * self.players[i].rating for g in GROUPS for i in self.teams[t][g])
        den = sum(WEIGHT[g] for g in GROUPS for i in self.teams[t][g])
        return (num + den // 2) // den if den else 0

    def snapshot(self):
        ratings = [p.rating for p in self.players.values()]
        ages = [p.age for p in self.players.values()]
        strengths = [self.strength(t) for t in range(32)]
        by_group = {g: statistics.mean(p.rating for p in self.players.values() if p.pos == g) for g in GROUPS}
        return {"mean_rating": statistics.mean(ratings), "mean_age": statistics.mean(ages),
                "sd_strength": statistics.pstdev(strengths), "min_strength": min(strengths), "max_strength": max(strengths),
                "groups": by_group}


def run_seed(seed, seasons=20):
    """One league for `seasons` seasons: a list of dicts, one per season, taken at the start of the season (the league as it
    plays it) with the season's win spread and the rank of the champion."""
    league = League(seed)
    out = []
    for s in range(1, seasons + 1):
        start = league.snapshot()
        wins, lost_round = league.play_season()
        champion = next(t for t, r in lost_round.items() if r == 5)
        order = sorted(range(32), key=lambda t: (-league.sums[t], t))
        start.update({"season": s, "win_sd": statistics.pstdev(wins), "champion_rank": order.index(champion) + 1,
                      "best_wins": max(wins), "worst_wins": min(wins),
                      "top_rank_wins": statistics.mean(wins[t] for t in order[:8]),
                      "bottom_rank_wins": statistics.mean(wins[t] for t in order[-8:])})
        out.append(start)
        league.offseason(wins, lost_round)
    out[-1]["scores"] = (league.scores_total, league.scores_51, league.scores_0)       # of all the seasons of this league
    return out


if __name__ == "__main__":
    seeds, seasons = int(sys.argv[1]), int(sys.argv[2])
    rows = [run_seed(seed, seasons) for seed in range(seeds)]
    for s in range(seasons):
        print("season %2d: win sd %.2f  strength sd %.2f  mean rating %.1f  mean age %.1f" % (
            s + 1, statistics.mean(r[s]["win_sd"] for r in rows), statistics.mean(r[s]["sd_strength"] for r in rows),
            statistics.mean(r[s]["mean_rating"] for r in rows), statistics.mean(r[s]["mean_age"] for r in rows)))
