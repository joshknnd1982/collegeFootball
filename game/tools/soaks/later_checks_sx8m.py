"""The checks of the market's later items in the 20-season simulation (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8m, research B3, B4, B6, F2, G; D-073).

`watch()` wraps the rules every caller uses (the program's stages 3, 4, 5 and 8, the fast run): `market.sign`, `comp.award`, `draft.Draft.create`,
`camp.apply` and `undrafted.run`. The checks keep THEIR OWN record (B-X67, B-X75): the moves of the market as they saw each signing happen, the compensatory picks
they worked out a year before, the waiting rookies and the class as they read them before the undrafted market, the points as they were before the camp. Every
rule is written again here from the numbers, never read from the program:

  CM1 the compensatory picks awarded at the end of free agency are the rule's, worked out again from the signings the checks saw (a compensatory free agent
      is one who signed with another team for FR_COMP_QUALIFY or more; each lost one offset by a gained one of an equal or higher value; at most the net loss
      and FR_COMP_TEAM_MAX a team; FR_COMP_TOTAL in the league, the highest values first; the round by FR_COMP_ROUNDS); the market's own record of its moves
      equals what the checks saw
  CM2 the next offseason's draft holds exactly the picks awarded a year before, at the end of rounds 3 to 7 in the order of value (equal values by the draft
      order); its class has one more prospect for each; every pick of the draft was made by the team the sequence names, a compensatory pick told as pick
      33 and on of its round
  CM3 no team has more than FR_COMP_TEAM_MAX compensatory picks in a draft, no draft more than FR_COMP_TOTAL, every one in rounds 3 to 7
  UD1 the undrafted signings are the rule's, worked out again (every team's offers by the draft's need rule and value, the prospects best first, the team that
      values him most, equal values by the market's tie rule, at most FR_UDFA_MAX a team)
  UD2 every undrafted signing is a prospect nobody drafted, signed once, waiting for the cut, never drafted, on the minimum salary of a rookie for
      FR_FILL_YEARS, his name no other active player's
  UD3 an undrafted rookie released at his first cut costs no dead money, every other release costs its dead money (the cut's dead money worked out again)
  CF1 every team's camp gave exactly its first FR_CAMP_PLAYERS candidates of the focus one point (the candidates worked out again), nobody else, nobody over
      FR_EXTRA_WORK_POINTS
  CF2 every computer team's focus is the rule's (the side furthest under the league's mean of that side, else young players), worked out again in fractions

    selftest() -> [(name, ok, text)]: every check fed a broken case must fail, every good case must pass.
"""
import statistics
from fractions import Fraction

STATE = {}


def fresh():
    STATE.clear()
    STATE.update(found=[], suspend=False, moves=[], awards={}, counts={"comp": [], "udfa": [], "udfa_kept": 0, "udfa_cut": 0, "camp": [], "comp_teams": []},
                 udfa_ids=set())


fresh()


def _T():
    from cfb.extras import tuning as T
    return T


def _D():
    from cfb.extras.franchise import data as D
    return D


def found(code, text):
    STATE["found"].append((code, text))


# ----- the rules written again from the numbers -----

def tie(team, number):
    """The market's tie rule, written again: the number picks a multiplier 1 to 36, the team times it modulo 37."""
    return (team * (1 + number % 36)) % 37


def oracle_award(moves, season):
    """The compensatory picks of the draft of `season` from the signings [player, from, to, salary]: rows [season, round, team, value]."""
    T, D = _T(), _D()
    earned = []
    for team in range(1, D.TEAMS + 1):
        lost = sorted((m[3] for m in moves if m[1] == team and m[2] != team and m[3] >= T.FR_COMP_QUALIFY), reverse=True)
        gained = sorted((m[3] for m in moves if m[2] == team and m[1] != team and m[3] >= T.FR_COMP_QUALIFY), reverse=True)
        left = list(lost)
        for g in gained:
            cands = [v for v in left if v <= g]
            if cands:
                left.remove(max(cands))
        net = len(lost) - len(gained)
        keep = sorted(left, reverse=True)[:max(0, min(net, T.FR_COMP_TEAM_MAX))]
        earned += [(v, team) for v in keep]
    earned.sort(key=lambda vt: (-vt[0], tie(vt[1], season)))
    rows = []
    for value, team in earned[:T.FR_COMP_TOTAL]:
        rnd = next(r for least, r in T.FR_COMP_ROUNDS if value >= least)
        rows.append([season, rnd, team, value])
    return sorted(rows, key=lambda r: (r[1], -r[3], tie(r[2], season)))


def comp_count_problems(rows):
    """CM3: rows [round, team] of one draft."""
    T = _T()
    out = []
    if len(rows) > T.FR_COMP_TOTAL:
        out.append(("CM3", "%d compensatory picks in one draft" % len(rows)))
    per = {}
    for r, team in rows:
        per[team] = per.get(team, 0) + 1
        if not 3 <= r <= 7:
            out.append(("CM3", "a compensatory pick in round %d" % r))
    over = [t for t, c in per.items() if c > T.FR_COMP_TEAM_MAX]
    if over:
        out.append(("CM3", "teams %s have more than %d compensatory picks" % (over, T.FR_COMP_TEAM_MAX)))
    return out


def own_sequence(owners, comp):
    out = []
    for r in range(1, 8):
        out += [(r, k + 1, owners[(r - 1) * 32 + k]) for k in range(32)]
        out += [(r, 32 + i + 1, t) for i, t in enumerate([t for rr, t in comp if rr == r])]
    return out


def oracle_placement(rows, order):
    """CM2: the [round, team] of the draft from the awards of its season, by round, the higher value first, equal values by the draft order."""
    return [[r[1], r[2]] for r in sorted(rows, key=lambda r: (r[1], -r[3], order.index(r[2])))]


# the draft's need and value, written again (design 7.3, D-059)
def oracle_needs(league, team, waiting_middles):
    T, D = _T(), _D()
    roster = league.rosters[team - 1]
    out = {}
    for position in D.POSITIONS:
        places = D.PLACES_OF[position]
        known = [league.players[roster[i]].rating for i in places if roster[i]] + list(waiting_middles.get((team, position), []))
        is_open = len(known) < len(places) or (len(places) == 1 and max(known) < T.FR_DRAFT_WEAK)
        starters = sorted(known, reverse=True)[:len(places)]
        out[position] = (is_open, starters[-1] if starters else None)
    return out


def oracle_value(row, needs):
    T = _T()
    pos, _name, _true, potential, _age, low = row
    middle = low + 3
    points = middle + T.FR_DRAFT_POTENTIAL[potential]
    is_open, lowest = needs[pos]
    if is_open:
        points += T.FR_DRAFT_VALUE["need_quarterback" if pos == "QB" else "need"]
    elif pos in ("K", "P", "RET"):
        points += T.FR_DRAFT_VALUE["surplus"]
    if lowest is not None and middle > lowest:
        points += T.FR_DRAFT_VALUE["better"]
    return points


def oracle_udfa(league, data):
    """UD1: prospect index -> team, the undrafted market worked out again from the league and the draft record as they are before it (no player's offers)."""
    T = _T()
    rows = data["class"]
    taken = {p[1] for p in data["picks"]} | {p[1] for p in data["undrafted"]}
    middles = {}
    signed = {}
    for team, index, _pid in data["picks"] + data["undrafted"]:
        middles.setdefault((team, rows[index][0]), []).append(rows[index][5] + 3)
        if any(u[2] == _pid for u in data["undrafted"]):
            signed[team] = signed.get(team, 0) + 1
    pool = sorted((i for i in range(len(rows)) if i not in taken), key=lambda i: (-(rows[i][5] + 3 + T.FR_DRAFT_POTENTIAL[rows[i][3]]), i))

    def wants(team, i, needs):
        is_open, lowest = needs[rows[i][0]]
        return is_open or (lowest is not None and rows[i][5] + 3 > lowest)

    offers = {}
    for team in range(1, 33):
        if signed.get(team, 0) >= T.FR_UDFA_MAX:
            continue
        needs = oracle_needs(league, team, middles)
        chosen = sorted((i for i in pool if wants(team, i, needs)), key=lambda i: (-oracle_value(rows[i], needs), i))[:T.FR_UDFA_CHASE]
        for i in chosen:
            offers.setdefault(i, []).append(team)
    out = {}
    for i in pool:
        cands = []
        for team in offers.get(i, []):
            needs = oracle_needs(league, team, middles)
            if signed.get(team, 0) < T.FR_UDFA_MAX and wants(team, i, needs):
                cands.append((-oracle_value(rows[i], needs), tie(team, i + 1), team))
        if cands:
            team = min(cands)[2]
            out[i] = team
            signed[team] = signed.get(team, 0) + 1
            middles.setdefault((team, rows[i][0]), []).append(rows[i][5] + 3)
    return out


def udfa_problems(league, data, before_ids, signed, expected=None):
    """UD1 and UD2: `signed` [(prospect index, team, player)] against the oracle (`expected`, None when the player's offers took part) and the invariants."""
    T, D = _T(), _D()
    out = []
    got = {i: team for i, team, _p in signed}
    if expected is not None and got != expected:
        diff = sorted(set(got.items()) ^ set(expected.items()))[:4]
        out.append(("UD1", "season %d: the undrafted signings differ from the rule's: %s" % (league.season, diff)))
    drafted = {p[1] for p in data["picks"]}
    per = {}
    names = {}
    for p in league.players.values():
        if p.status == "active":
            names[p.name] = names.get(p.name, 0) + 1
    from cfb.extras.franchise import contracts as CT
    for i, team, player in signed:
        per[team] = per.get(team, 0) + 1
        problems = []
        if i in drafted:
            problems.append("a drafted prospect")
        if player.id in before_ids:
            problems.append("signed twice")
        if player.place != -1 or player.status != "active" or player.drafted is not None or player.team != team:
            problems.append("not waiting for the cut")
        if (player.salary, player.years) != (T.FR_MIN_SALARY_BY_SEASONS[0][1], T.FR_FILL_YEARS):
            problems.append("contract %s" % ((player.salary, player.years),))
        if names.get(player.name, 0) > 1:
            problems.append("a name another active player has")
        if problems:
            out.append(("UD2", "season %d: undrafted prospect %d of team %d: %s" % (league.season, i, team, ", ".join(problems))))
    over = [t for t, c in per.items() if c > T.FR_UDFA_MAX]
    if over:
        out.append(("UD2", "season %d: teams %s signed more than %d undrafted" % (league.season, over, T.FR_UDFA_MAX)))
    return out


def cut_cost(releases, udfa_ids):
    """UD3: the dead money every team's releases cost, worked out here: nothing for an undrafted rookie of this offseason's market still waiting for his place."""
    cost = [0] * 32
    for team, players in releases.items():
        for p in players:
            free = p.id in udfa_ids and p.place < 0
            cost[team - 1] += 0 if free else (p.salary * p.years * _T().FR_DEAD_SHARE + 50) // 100
    return cost


def cut_problems(season, dead_before, dead_after, cost):
    moved = [a - b for a, b in zip(dead_after, dead_before)]
    if moved != cost:
        return [("UD3", "season %d: the cut charged %s of dead money, the releases cost %s" % (season, moved[:6], cost[:6]))]
    return []


def oracle_recommend(league, team):
    """CF2: the focus by the sides' weighted means, in fractions."""
    T, D = _T(), _D()

    def side_sum(t, side):
        total = weight = 0
        for pid in league.rosters[t - 1]:
            p = league.players.get(pid) if pid else None
            if p is not None and p.pos in T.FR_CAMP_SIDES[side]:
                total += D.WEIGHT[p.pos] * p.rating
                weight += D.WEIGHT[p.pos]
        return total, weight
    best = None
    for side in ("offense", "defense"):
        lt = lw = 0
        for t in range(1, 33):
            a, b = side_sum(t, side)
            lt += a
            lw += b
        a, b = side_sum(team, side)
        if not b:
            continue
        gap = Fraction(lt, lw) - Fraction(a, b)
        if gap > 0 and (best is None or gap > best[0]):
            best = (gap, side)
    return best[1] if best else "young"


def oracle_candidates(league, team, focus):
    T, D = _T(), _D()
    pool = []
    for pid in league.rosters[team - 1]:
        p = league.players.get(pid) if pid else None
        if p is None or p.points >= T.FR_EXTRA_WORK_POINTS:
            continue
        if (p.age <= T.FR_CAMP_YOUNG_AGE) if focus == "young" else (p.pos in T.FR_CAMP_SIDES[focus]):
            pool.append(p)
    pool.sort(key=lambda p: (D.POTENTIALS.index(p.potential), p.age, -p.rating, p.id))
    return [p.id for p in pool[:T.FR_CAMP_PLAYERS]]


def camp_problems(league, points_before, choices, result):
    """CF1 and CF2: `points_before` {player: points} taken before the camp; `result` the camp's team -> (focus, players)."""
    T = _T()
    out = []
    expected_ids = set()
    for team in range(1, 33):
        focus = choices.get(team) or oracle_recommend(league, team)
        if team in choices and result[team][0] != choices[team]:
            out.append(("CF1", "season %d: team %d chose %s, its camp is %s" % (league.season, team, choices[team], result[team][0])))
        if team not in choices and result[team][0] != focus:
            out.append(("CF2", "season %d: team %d's focus is %s, the rule's %s" % (league.season, team, result[team][0], focus)))
        expected = oracle_candidates_before(league, team, result[team][0], points_before)
        expected_ids |= set(expected)
        if [p.id for p in result[team][1]] != expected:
            out.append(("CF1", "season %d: team %d's camp points went to %s, the rule's %s" % (league.season, team, [p.id for p in result[team][1]], expected)))
    for pid, before in points_before.items():
        player = league.players.get(pid)
        after = player.points if player is not None else before
        if after != before + (pid in expected_ids) or after > T.FR_EXTRA_WORK_POINTS:
            out.append(("CF1", "season %d: player %d has %d points after the camp, %d before" % (league.season, pid, after, before)))
    return out


def oracle_candidates_before(league, team, focus, points_before):
    """The candidates as they were before the camp (the points read from the checks' own record)."""
    T, D = _T(), _D()
    pool = []
    for pid in league.rosters[team - 1]:
        p = league.players.get(pid) if pid else None
        if p is None or points_before.get(pid, 0) >= T.FR_EXTRA_WORK_POINTS:
            continue
        if (p.age <= T.FR_CAMP_YOUNG_AGE) if focus == "young" else (p.pos in T.FR_CAMP_SIDES[focus]):
            pool.append(p)
    pool.sort(key=lambda p: (D.POTENTIALS.index(p.potential), p.age, -p.rating, p.id))
    return [p.id for p in pool[:T.FR_CAMP_PLAYERS]]


# ----- the watch -----

def watch():
    from cfb.extras.franchise import camp, comp, draft, market, undrafted
    if getattr(comp, "_sx8m_watched", False):
        return
    real_sign, real_award, real_create, real_camp, real_run, real_cut = market.sign, comp.award, draft.Draft.create, camp.apply, undrafted.run, draft.apply_cut

    def sign(league, player, bid):
        if not STATE["suspend"]:
            STATE["moves"].append([player.id, player.team, bid.team, bid.salary])        # the team he left, as the checks see it before the signing
        return real_sign(league, player, bid)

    def award(league, moves):
        rows = real_award(league, moves)
        if not STATE["suspend"]:
            own = STATE["moves"]
            if sorted(map(list, moves)) != sorted(own):
                found("CM1", "season %d: the market's moves (%d) are not the signings the checks saw (%d)" % (league.season, len(moves), len(own)))
            expected = oracle_award(own, league.season + 1)
            if rows != expected:
                found("CM1", "season %d: the compensatory picks %s are not the rule's %s" % (league.season, rows[:3], expected[:3]))
            STATE["awards"][league.season + 1] = expected
            STATE["moves"] = []
            STATE["counts"]["comp"].append(len(expected))
            STATE["counts"]["comp_teams"].append(len({r[2] for r in expected}))
        return rows

    def create(cls, league, rnd, surnames):
        d = real_create.__func__(cls, league, rnd, surnames)
        if not STATE["suspend"]:
            data = league.draft
            expected = oracle_placement(STATE["awards"].pop(league.season, []), data["order"])
            if data["comp"] != expected:
                found("CM2", "season %d: the draft's compensatory picks %s are not the ones awarded %s" % (league.season, data["comp"][:3], expected[:3]))
            if len(data["class"]) != _T().FR_CLASS_SIZE + len(expected):
                found("CM2", "season %d: a class of %d prospects with %d compensatory picks" % (league.season, len(data["class"]), len(expected)))
            STATE["found"] += comp_count_problems(data["comp"])
        return d

    def apply_camp(league, choices=None):
        before = {p.id: p.points for p in league.players.values() if p.status == "active" and p.place >= 0}
        result = real_camp(league, choices)
        if not STATE["suspend"]:
            STATE["found"] += camp_problems(league, before, dict(choices or {}), result)
            STATE["counts"]["camp"].append(sum(len(players) for _f, players in result.values()))
        return result

    def run(d, extra=(), skip=(), own=()):
        league, data = d.league, d.data
        seq = own_sequence(data["owners"], data["comp"])
        if len(data["picks"]) != len(seq) or any(row[0] != slot[2] for row, slot in zip(data["picks"], seq)):
            found("CM2", "season %d: the picks were not made by the teams of the sequence (%d picks of %d)" % (league.season, len(data["picks"]), len(seq)))
        for row, slot in zip(data["picks"], seq):
            p = league.players.get(row[2])
            if p is not None and p.drafted != [league.season, slot[0], slot[1]]:
                found("CM2", "season %d: pick %r was told as %r" % (league.season, slot, p.drafted))
                break
        before_ids = {r[2] for r in data["undrafted"]}
        expected = oracle_udfa(league, data) if not extra and not skip else None
        result = real_run(d, extra, skip, own)
        if not STATE["suspend"]:
            signed = [(prospect.index, team, player) for prospect, team, player in result.signed]
            STATE["found"] += udfa_problems(league, data, before_ids, signed, expected)
            STATE["udfa_ids"] |= {player.id for _i, _t, player in signed}
            STATE["counts"]["udfa"].append(len(signed))
        return result

    def apply_cut(league, releases, waiting):
        dead_before = list(league.dead)
        cost = cut_cost(releases, STATE["udfa_ids"])
        if not STATE["suspend"]:
            STATE["counts"]["udfa_cut"] += sum(1 for players in releases.values() for p in players if p.id in STATE["udfa_ids"])
        count = real_cut(league, releases, waiting)
        if not STATE["suspend"]:
            STATE["found"] += cut_problems(league.season, dead_before, league.dead, cost)
            STATE["counts"]["udfa_kept"] += sum(1 for pid in STATE["udfa_ids"] if pid in league.players and league.players[pid].status == "active")
            STATE["udfa_ids"] = set()
        return count

    market.sign = sign
    comp.award = award
    draft.Draft.create = classmethod(create)
    camp.apply = apply_camp
    undrafted.run = run
    draft.apply_cut = apply_cut
    comp._sx8m_watched = True


def take_found():
    out, STATE["found"] = STATE["found"], []
    return out


def summary(states):
    """Lines of the run's numbers from the runs' count records."""
    def mean(key):
        values = [v for s in states for v in s[key]]
        return statistics.mean(values) if values else 0.0
    kept = sum(s["udfa_kept"] for s in states)
    cut = sum(s["udfa_cut"] for s in states)
    signed = sum(sum(s["udfa"]) for s in states)
    return ["compensatory picks a league-offseason %.2f (to %.1f teams); undrafted free agents signed %.2f a league-offseason, %d of %d kept at the cut, %d released "
            "at no cost; camp points %.1f a league-offseason" % (mean("comp"), mean("comp_teams"), mean("udfa"), kept, signed, cut, mean("camp"))]


# ----- the self-test -----

def selftest():
    """Every check fed a broken case must fail, every good case must pass (a check that cannot fail proves nothing)."""
    import copy
    import random
    from drrig import SURNAMES, draft_league
    from cfb.extras import tuning as T
    from cfb.extras.franchise import camp, comp, draft as DR, undrafted as UD
    from cfb.extras.franchise.league import new_league
    from cfb.game.rnd import GameRandom
    out = []
    saved = {k: (copy.copy(v) if isinstance(v, (list, dict, set)) else v) for k, v in STATE.items()}
    try:
        fresh()
        STATE["suspend"] = True
        # CM1: the offsetting, the net loss, the team's four, the total
        moves = [[1, 1, 2, 80], [2, 1, 3, 60], [3, 4, 1, 70], [4, 1, 5, 30], [5, 1, 6, 25], [6, 1, 7, 22], [7, 1, 8, 21], [8, 9, 10, 10]]
        rows = oracle_award(moves, 2)
        out.append(("selftest CM1 offset", [r[3] for r in rows if r[2] == 1] == [80, 30, 25, 22],
                    "team 1 lost 80, 60, 30, 25, 22, 21 and gained 70: the 60 is offset, the net loss of 5 is cut to the four highest left"))
        out.append(("selftest CM1 lower gain offsets nothing", [r[3] for r in oracle_award([[1, 1, 2, 80], [2, 3, 1, 50], [3, 1, 4, 60]], 2) if r[2] == 1] == [80],
                    "a gain of 50 does not offset a loss of 60 or 80, and the net loss of one keeps the 80"))
        out.append(("selftest CM1 qualify", oracle_award([[1, 1, 2, T.FR_COMP_QUALIFY - 1]], 2) == [], "a free agent under the qualifying salary is no compensatory free agent"))
        league = draft_league(seed=4)
        league.comp = []
        got = comp.award(league, moves)
        out.append(("selftest CM1 holds", got == oracle_award(moves, league.season + 1), "the program's award is the rule worked out again"))
        many = [[i, 1 + i % 16, 17 + i % 16, 40 + i] for i in range(1, 80)]
        out.append(("selftest CM1 total", len(oracle_award(many, 2)) <= T.FR_COMP_TOTAL and len(comp.award(league, many)) <= T.FR_COMP_TOTAL,
                    "never more than the league's limit"))
        # CM2 and CM3
        out.append(("selftest CM3", bool(comp_count_problems([[3, 5]] * 5)) and bool(comp_count_problems([[2, 5]])) and not comp_count_problems([[3, 5], [7, 6]]),
                    "a fifth pick of a team and a pick in round 2 are found; two good ones pass"))
        order = list(range(32, 0, -1))
        place = oracle_placement([[2, 5, 4, 60], [2, 4, 9, 70], [2, 4, 3, 70]], order)
        out.append(("selftest CM2 order", place == [[4, 9], [4, 3], [5, 4]], "by round, the higher value first, equal values by the draft order"))
        seq = own_sequence([1 + i % 32 for i in range(224)], [[3, 7], [3, 8], [7, 2]])
        out.append(("selftest CM2 sequence", len(seq) == 227 and seq[96] == (3, 33, 7) and seq[97] == (3, 34, 8) and seq[-1] == (7, 33, 2) and seq[98] == (4, 1, 1),
                    "two compensatory picks at the end of round 3, one at the end of round 7"))
        # UD1 and UD2: the real market against the oracle on a league after its draft, and broken signings
        def weak(lg):                                           # weak running backs and receivers on every second team, so the market has buyers
            for t in range(1, 33, 2):
                for i in list(range(0, 3)) + list(range(6, 9)):
                    lg.players[lg.rosters[t - 1][i]].rating = 41
        league = draft_league(seed=6, mutate=weak)
        rnd = GameRandom(random.Random(6))
        d = DR.Draft.create(league, rnd, SURNAMES)
        while not d.done:
            _, _, team = d.next_slot()
            d.make_pick(team, d.best_for(team))
        expected = oracle_udfa(league, d.data)
        before = set()
        result = UD.run(d)
        signed = [(p.index, t, pl) for p, t, pl in result.signed]
        out.append(("selftest UD1 holds", {i: t for i, t, _ in signed} == expected and not udfa_problems(league, d.data, before, signed, expected),
                    "the market's signings (%d) are the rule worked out again" % len(signed)))
        if signed:
            i, t, pl = signed[0]
            wrong = dict(expected)
            wrong[i] = 1 + t % 32
            out.append(("selftest UD1", any(c == "UD1" for c, _ in udfa_problems(league, d.data, before, signed, wrong)), "a signing with another team is found"))
            pl.salary += 1
            out.append(("selftest UD2 contract", any(c == "UD2" for c, _ in udfa_problems(league, d.data, before, signed, expected)), "a contract over the minimum is found"))
            pl.salary -= 1
            out.append(("selftest UD2 twice", any(c == "UD2" for c, _ in udfa_problems(league, d.data, {pl.id}, signed, expected)), "a player signed twice is found"))
            out.append(("selftest UD2 drafted", any(c == "UD2" for c, _ in udfa_problems(league, d.data, before, [(d.data["picks"][0][1], t, pl)], None)),
                        "a drafted prospect is found"))
        else:
            out.append(("selftest UD1", False, "no undrafted signing in the self-test league: the case cannot be built"))
        # UD3: the real cut releases an undrafted rookie for nothing; a cut that charges him is found
        if signed:
            i, t, pl = signed[0]
            waiting = DR.waiting_by_team(league)
            before_dead = list(league.dead)
            plans = {team: DR.staff_cut(league, team, waiting) for team in range(1, 33)}
            if pl not in plans[t]:
                plans[t] = plans[t] + [pl]
            ids = {u[2] for u in d.data["undrafted"]}
            cost = cut_cost(plans, ids)
            DR.apply_cut(league, plans, waiting)                # the real cut (the watch's wrapper is suspended here)
            out.append(("selftest UD3 holds", not cut_problems(1, before_dead, league.dead, cost) and pl.status == "released",
                        "the real cut charges what the releases cost, nothing for the undrafted rookie"))
            charged = list(league.dead)
            charged[t - 1] += 7
            out.append(("selftest UD3", bool(cut_problems(1, before_dead, charged, cost)), "a charge for an undrafted rookie's release is found"))
        # CF1 and CF2: the real camp against the oracle, and a broken one
        league = new_league(GameRandom(random.Random(7)), SURNAMES, "Kim", 3, "20260101-000000")
        before = {p.id: p.points for p in league.players.values() if p.status == "active" and p.place >= 0}
        result = camp.apply(league)
        out.append(("selftest CF holds", not camp_problems(league, before, {}, result), "the real camp is the rule worked out again"))
        league2 = new_league(GameRandom(random.Random(7)), SURNAMES, "Kim", 3, "20260101-000000")
        before2 = {p.id: p.points for p in league2.players.values() if p.status == "active" and p.place >= 0}
        result2 = camp.apply(league2)
        some = result2[5][1][0]
        some.points += 1
        out.append(("selftest CF1 extra point", any(c == "CF1" for c, _ in camp_problems(league2, before2, {}, result2)), "a second point is found"))
        some.points -= 1
        other = {"offense": "defense", "defense": "young", "young": "offense"}[result2[6][0]]
        bent = dict(result2)
        bent[6] = (other, result2[6][1])
        out.append(("selftest CF2", any(c == "CF2" for c, _ in camp_problems(league2, before2, {}, bent)), "a focus that is not the rule's is found"))
        out.append(("selftest CF2 choice", not any(c == "CF2" for c, _ in camp_problems(league2, before2, {6: result2[6][0]}, result2)),
                    "the player's own choice is never judged by the rule"))
        out.append(("selftest CF1 choice", any(c == "CF1" for c, _ in camp_problems(league2, before2, {6: other}, result2)),
                    "a camp that ignores the player's chosen focus is found"))
    finally:
        STATE.clear()
        STATE.update(saved)
    return out
