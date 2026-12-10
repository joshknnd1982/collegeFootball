"""The staff's checks of the 20-season simulation (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8l, research B8, B9, G, D-072).

`watch()` wraps the staff's rules every caller uses (the program's stages 1, 9 and 6, the fast run): `staff.apply_verdicts`, `begin`, `offers`, `take_job`,
`hire_head_coaches`, `draw_candidates`, `finish`, `set_goals`, and for the whole-program run `todo.game_plan_item` and `PlaybookFlow.resolve`. The checks keep
THEIR OWN record (B-X67): a mirror of every head coach's job rating, seasons and goal worked out again from the numbers each season (the rules written again
here, never read from the program), the league's ranks from the players' ratings, the coordinators as they were when the stage began:

  JB1 no head coach is fired after a winning season (more than 8 wins of 16), the player's or a computer team's (research G)
  JB2 the jobs offered to a fired coach never include the team that fired him, and are the rule's: the open places best ranked first, then the teams whose
      coach had no winning season, the lowest job rating first, at most FR_OFFERS, listed by rank; the job taken is one of them
  JB3 the job rating, the seasons and the goals worked out again: every coach's new rating after the season, the coaches fired (the rating under
      FR_FIRE_BELOW, no winning season, past the grace), every team's goal by its rank at the season's start
  JB4 the staff whole after the stage: 32 head coaches, 64 coordinators with a style and a rating 40..99, no name twice in the league's staff
  JB5 the computer teams' staff in one code path, worked out again: every open head coach's place took the best rated coordinator of the league at that
      moment; every computer team replaced exactly its open places, both when its head coach is new, else the ones rated under FR_COORD_KEEP; it hired the
      best rated of its candidates; every candidate drawn in range (a style of the seven, the rating FR_COORD_RATING)
  JB6 the firings a league-season: the mean over all run-seasons and over the seasons from 11 on inside FR_FIRE_TARGET (the NFL's about seven a year), and
      the mean over the runs of no single season above it (the review of SX.8l: a new league's grace ending at once fired 13 in season 2)
  JB7 a fired coach is offered exactly FR_OFFERS jobs (research B9: three teams)
  JB8 (the whole-program run) the games follow the coordinators: the opponent plays its coordinators' styles, the player's "team" playbook his own, and the
      staff's game plan is his coordinators' (a coordinator rated FR_COORD_ADAPT or more answers the opponent's style by FR_GAME_PLAN, a lesser one his own)
  JB9 (the whole-program run) with the staff setting OFF the player's coordinators change only when he says so (the rig keeps them) or one is hired away

    selftest() -> [(name, ok, text)]: every check fed a broken case must fail, every good case must pass.
"""
import copy
import statistics

STATE = {}


def fresh():
    STATE.clear()
    STATE.update(found=[], mirror=None, wins=None, finish=None, fired={}, snapshot=None, ranks=None, player_before=None, lost=[], suspend=False,
                 games=0, plans=0, kept_off=0, offers_seen=0, adapt=0, own=0, own_fired=None, heads_before=None)


fresh()


def _T():
    from cfb.extras import tuning as T
    return T


def _D():
    from cfb.extras.franchise import data as D
    return D


# ----- the rules written again from the numbers -----

def own_ranks(league):
    """Team -> rank 1..32 by the weighted sum of the ratings in the places (design 4.4) worked out here, ties by team order."""
    D = _D()
    sums = {}
    for team in range(1, 33):
        total = 0
        for index, pid in enumerate(league.rosters[team - 1]):
            player = league.players.get(pid) if pid else None
            total += D.WEIGHT[D.POSITION_OF_PLACE[index]] * (player.rating if player is not None else D.RATING_MIN)
        sums[team] = total
    order = sorted(range(1, 33), key=lambda t: (-sums[t], t))
    return {team: n for n, team in enumerate(order, start=1)}


def oracle_goal(rank):
    for last, kind, number in _T().FR_GOALS:
        if rank <= last:
            return [kind, number]
    return ["wins", 0]


def oracle_met(goal, wins, finish):
    kind, number = goal
    return wins >= number if kind == "wins" else finish >= 1 if kind == "playoffs" else finish >= 3


def oracle_approval(approval, goal, wins, finish):
    T = _T()
    met = oracle_met(goal, wins, finish)
    value = approval + (T.FR_APPROVAL_GOAL[0] if met else -T.FR_APPROVAL_GOAL[1]) + T.FR_APPROVAL_PER_WIN * (wins - 8) + T.FR_APPROVAL_FINISH[finish]
    return max(0, min(100, value))


def oracle_fired(entry, wins):
    T = _T()
    return entry["approval"] < T.FR_FIRE_BELOW and wins <= 8 and entry["seasons"] > T.FR_FIRE_GRACE


def mirror_of(league):
    """The first sight of a league: its coaches as they are (a new league's: every rating the start value, no season)."""
    return {team: {"approval": c["approval"], "seasons": c["seasons"], "goal": list(c["goal"])}
            for team, c in enumerate(league.staff["coaches"], start=1) if c is not None}


def found(code, text):
    STATE["found"].append((code, text))


# ----- the checks at each call -----

def after_verdicts(league, wins, finish):
    """JB3: every coach's rating and seasons after the season, from the mirror."""
    mirror = STATE["mirror"]
    for team in range(1, 33):
        entry = mirror[team]
        expected = oracle_approval(entry["approval"], entry["goal"], wins[team - 1], finish[team - 1])
        coach = league.staff["coaches"][team - 1]
        if coach["approval"] != expected or coach["seasons"] != entry["seasons"] + 1:
            found("JB3", "season %d: team %d's job rating %d (worked out %d), seasons %d (worked out %d)" % (
                league.season, team, coach["approval"], expected, coach["seasons"], entry["seasons"] + 1))
        entry["approval"], entry["seasons"] = expected, entry["seasons"] + 1
    STATE["wins"], STATE["finish"] = list(wins), list(finish)


def after_begin(league, state):
    """JB1 and JB3: who was fired."""
    wins = STATE["wins"]
    if wins is None:
        return
    for team in state["fired"]:
        if wins[team - 1] > 8:
            found("JB1", "season %d: team %d's head coach was fired after a winning season (%d wins)" % (league.season, team, wins[team - 1]))
    expected = sorted(team for team in range(1, 33) if oracle_fired(STATE["mirror"][team], wins[team - 1]))
    STATE["own_fired"] = expected                             # the checks' own list of the fired (the review: never the program's open places)
    if sorted(state["fired"]) != expected:
        found("JB3", "season %d: the fired are %s, worked out %s" % (league.season, sorted(state["fired"]), expected))
    STATE["fired"][league.season] = STATE["fired"].get(league.season, 0) + len(state["fired"])


def oracle_offers(league, team, ranks):
    """The offers worked out again: the open places are the checks' own list of the fired (at the start of the stage), the others the coaches without a
    winning season by the mirror, past their grace first, then the lowest rating."""
    T = _T()
    if STATE["own_fired"] is not None:
        fired = set(STATE["own_fired"])
    else:
        fired = {t for t in range(1, 33) if league.staff["coaches"][t - 1] is None}
    open_places = sorted((t for t in fired if t != team), key=lambda t: ranks[t])[:T.FR_OFFERS]
    if len(open_places) < T.FR_OFFERS:
        mirror = STATE["mirror"]
        others = sorted((t for t in range(1, 33) if t != team and t not in fired and (STATE["wins"] is None or STATE["wins"][t - 1] <= 8)),
                        key=lambda t: (mirror[t]["seasons"] <= T.FR_FIRE_GRACE, mirror[t]["approval"], t))
        open_places += others[:T.FR_OFFERS - len(open_places)]
    return sorted(open_places, key=lambda t: ranks[t])


def offers_problems(league, team, got):
    out = []
    if team in got:
        out.append(("JB2", "season %d: team %d offers its own fired coach a job" % (league.season, team)))
    if len(set(got)) != len(got):
        out.append(("JB2", "season %d: an offer twice: %s" % (league.season, got)))
    wins = STATE["wins"] or [0] * 32
    for t in got:
        if league.staff["coaches"][t - 1] is not None and wins[t - 1] > 8:
            out.append(("JB2", "season %d: team %d offers a job while its coach had a winning season" % (league.season, t)))
    if len(got) != _T().FR_OFFERS:
        out.append(("JB7", "season %d: team %d's fired coach is offered %d jobs, not %d" % (league.season, team, len(got), _T().FR_OFFERS)))
    expected = oracle_offers(league, team, own_ranks(league))
    if list(got) != expected:
        out.append(("JB2", "season %d: the offers to team %d's coach are %s, worked out %s" % (league.season, team, list(got), expected)))
    return out


def snapshot_coordinators(league):
    STATE["snapshot"] = copy.deepcopy(league.staff["coordinators"])


def oracle_promotions(coordinators, coaches):
    """The head coaches the open places take, worked out again: in team order, the best rated coordinator left (of equals the first in team order, the
    offensive one before the defensive one). Returns [(team, source, side, name)] and changes `coordinators`."""
    out = []
    for team in range(1, 33):
        if coaches[team - 1] is not None:
            continue
        best = None
        for source in range(1, 33):
            for side in (0, 1):
                c = coordinators[source - 1][side]
                if c is not None and (best is None or c["rating"] > best[0]):
                    best = (c["rating"], source, side)
        if best is None:
            break
        _, source, side = best
        out.append((team, source, side, coordinators[source - 1][side]["name"]))
        coordinators[source - 1][side] = None
    return out


def after_hire_coaches(league, staff_flag, coaches_before):
    """JB5: the promotions and the places every team opened."""
    T = _T()
    state = league.staff["stage"]
    coordinators = copy.deepcopy(STATE["snapshot"])
    expected = oracle_promotions(coordinators, coaches_before)
    got = [tuple(row) for row in state["hired"]]
    if got != expected:
        found("JB5", "season %d: the head coaches hired %s, worked out %s" % (league.season, got[:3], expected[:3]))
        return
    new_heads = {row[0] for row in expected}
    if state["old_team"] and league.team != state["old_team"]:
        new_heads.add(league.team)
    for team in range(1, 33):
        if team == league.team and not staff_flag:
            want = [c is None for c in coordinators[team - 1]]
        else:
            want = [c is None or team in new_heads or c["rating"] < T.FR_COORD_KEEP for c in coordinators[team - 1]]
        have = [c is None for c in league.staff["coordinators"][team - 1]]
        if want != have:
            found("JB5", "season %d: team %d opened the coordinator places %s, worked out %s" % (league.season, team, have, want))
    STATE["lost"] = [row for row in expected if row[1] == league.team]
    for team in new_heads:                                    # a new head coach: the start rating, no season (his goal comes at the season's start)
        STATE["mirror"][team] = {"approval": T.FR_APPROVAL_START, "seasons": 0, "goal": STATE["mirror"].get(team, {}).get("goal", ["wins", 8])}


def candidate_problems(league, staff_flag):
    """JB5 for the draws: the candidates in range and ranked; the computer teams (and the staff) took the best rated."""
    T = _T()
    from cfb.extras import playbook_data as PD
    out = []
    keys = {s.key for s in PD.STYLES}
    base, first, second = T.FR_COORD_RATING
    for key, rows in league.staff["stage"]["candidates"].items():
        team, side = (int(part) for part in key.split(":"))
        if len(rows) != T.FR_COORD_CANDIDATES or any(c["style"] not in keys or not base <= c["rating"] <= base + first + second - 2 for c in rows):
            out.append(("JB5", "season %d: the candidates of %s are out of range: %s" % (league.season, key, rows)))
        if [c["rating"] for c in rows] != sorted((c["rating"] for c in rows), reverse=True):
            out.append(("JB5", "season %d: the candidates of %s are not the best rated first" % (league.season, key)))
        taken = league.staff["coordinators"][team - 1][side]
        if (team != league.team or staff_flag) and (taken is None or taken != rows[0]):
            out.append(("JB5", "season %d: team %d did not hire the best rated candidate for side %d" % (league.season, team, side)))
    return out


def changed_problems(league, before, fired, let_go):
    """JB3 at the stage's end: every team of the checks' own list of the fired has another head coach, every other team the same (but the one that let its
    coach go for the player); `before` is the head coaches' names when the stage began."""
    out = []
    for team in range(1, 33):
        coach = league.staff["coaches"][team - 1]
        now = coach["name"] if coach is not None else None
        if (team in fired or team == let_go) and now == before[team - 1] and team != league.team:
            out.append(("JB3", "season %d: team %d's head coach was fired and is still in his place" % (league.season, team)))
        if team not in fired and team != let_go and now != before[team - 1] and team != league.team:
            out.append(("JB3", "season %d: team %d's head coach changed without being fired" % (league.season, team)))
    return out


def whole_problems(league):
    """JB4 after the stage."""
    from cfb.extras import playbook_data as PD
    out = []
    names = []
    for team in range(1, 33):
        coach = league.staff["coaches"][team - 1]
        if coach is None:
            out.append(("JB4", "season %d: team %d has no head coach after the stage" % (league.season, team)))
            continue
        if team != league.team:
            names.append(coach["name"])
        for c in league.staff["coordinators"][team - 1]:
            if c is None or c["style"] not in PD.BOOK_KEYS or not 40 <= c["rating"] <= 99:
                out.append(("JB4", "season %d: team %d has a coordinator %r" % (league.season, team, c)))
            else:
                names.append(c["name"])
    if len(set(names)) != len(names):
        out.append(("JB4", "season %d: a name twice in the league's staff" % league.season))
    return out


def goal_problems(league):
    """JB3: every team's goal by its rank at the season's start."""
    ranks = own_ranks(league)
    out = []
    for team in range(1, 33):
        coach = league.staff["coaches"][team - 1]
        if coach is not None and coach["goal"] != oracle_goal(ranks[team]):
            out.append(("JB3", "season %d: team %d's goal %s, worked out %s (rank %d)" % (league.season, team, coach["goal"], oracle_goal(ranks[team]), ranks[team])))
        if coach is not None and STATE["mirror"] is not None and team in STATE["mirror"]:
            STATE["mirror"][team]["goal"] = list(coach["goal"])
    return out


def plan_problems(league, item):
    """JB8: the staff's game plan is the player's coordinators' (worked out again)."""
    T = _T()
    out = []
    if item is None:
        return out
    theirs_o, theirs_d, ours_o, ours_d = item["styles"]
    for side, theirs, ours in ((0, theirs_d, ours_o), (1, theirs_o, ours_d)):
        if ours == "classic":
            continue
        c = league.staff["coordinators"][league.team - 1][side]
        import game_checks_sx8o as GC                      # SX.8o: a coordinator who keeps his own style plays it as his lineup fits
        own_fit = GC.fit_oracle(league, league.team, item["week"])[side]
        want = T.FR_GAME_PLAN["offense" if side == 0 else "defense"].get(theirs, "classic") if c["rating"] >= T.FR_COORD_ADAPT else own_fit
        STATE["adapt" if c["rating"] >= T.FR_COORD_ADAPT else "own"] += 1
        if ours != want:
            out.append(("JB8", "season %d week %d: the staff's plan for side %d is %s, the coordinators' %s" % (league.season, item["week"], side, ours, want)))
    return out


def books_problems(league, rules, own, opponent, x):
    """JB8: the books of a played game are the coordinators' styles (the opponent's when the computer plays books; the player's when he plays his team's).
    SX.8o restates it for the opponent: a computer team plays the styles its lineup fits (game_checks_sx8o.fit_oracle, the rule written again)."""
    out = []
    pairs = league.staff["coordinators"]
    if rules.playbooks_on:
        import game_checks_sx8o as GC
        want = list(GC.fit_oracle(league, opponent, league.gtp))
        if [x.offense_book[1], x.defense_book[1]] != want:
            out.append(("JB8", "season %d week %d: the opponent plays %s, its coordinators %s" % (league.season, league.gtp, [x.offense_book[1], x.defense_book[1]], want)))
    import game_checks_sx8o as GC
    own_fit = GC.fit_oracle(league, own, league.gtp)                # SX.8o: his "team" playbook is his coordinators' as his lineup fits
    for index, (choice, book) in enumerate(((rules.offense_book, x.offense_book[0]), (rules.defense_book, x.defense_book[0]))):
        if choice == "team" and book != own_fit[index]:
            out.append(("JB8", "season %d week %d: the player's team playbook is %s, his coordinators' as his lineup fits %s" % (league.season, league.gtp, book, own_fit[index])))
    return out


def kept_problems(league, before, lost):
    """JB9: with the staff setting off, the player's coordinators of before the stage are his after it, except the ones hired away."""
    out = []
    away = {row[2] for row in lost}
    for side in (0, 1):
        if before[side] is not None and side not in away and league.staff["coordinators"][league.team - 1][side]["name"] != before[side]:
            out.append(("JB9", "season %d: the player's coordinator of side %d changed with the staff setting off and nobody asked" % (league.season, side)))
    return out


def fired_verdict(per_run_season):
    """JB6: `per_run_season` is a list of runs, each a list of the firings of its seasons."""
    T = _T()
    low, high = T.FR_FIRE_TARGET
    flat = [c for run in per_run_season for c in run]
    late = [c for run in per_run_season for c in run[10:]]
    pooled = statistics.mean(flat)
    late_mean = statistics.mean(late) if late else pooled
    seasons = min(len(run) for run in per_run_season)
    season_means = [statistics.mean(run[k] for run in per_run_season) for k in range(seasons)]
    ok = low <= pooled <= high and low <= late_mean <= high and (len(per_run_season) < 100 or max(season_means) <= high)
    return ok, ("head coaches fired a league-season %.2f over %d run-seasons (from season 11 on %.2f; the NFL's about seven, band %.1f to %.1f); a run-season %d to "
                "%d; the mean over the runs by season %.2f..%.2f%s" % (pooled, len(flat), late_mean, low, high, min(flat), max(flat), min(season_means),
                                                                       max(season_means), "" if len(per_run_season) >= 100 else " (not judged by season with %d runs)"
                                                                       % len(per_run_season)))


# ----- the wrappers -----

def watch():
    from cfb.extras import playbook_flow as PF
    from cfb.extras.franchise import staff as S
    from cfb.extras.franchise import todo as TD
    if getattr(S, "_sx8l_watched", False):
        return
    real = {name: getattr(S, name) for name in ("apply_verdicts", "begin", "offers", "take_job", "hire_head_coaches", "draw_candidates", "finish", "set_goals")}
    real_plan, real_resolve = TD.game_plan_item, PF.PlaybookFlow.resolve

    def apply_verdicts(league, wins, finish):
        if not STATE["suspend"] and STATE["mirror"] is None:
            STATE["mirror"] = mirror_of(league)
        result = real["apply_verdicts"](league, wins, finish)
        if not STATE["suspend"]:
            after_verdicts(league, wins, finish)
        return result

    def begin(league):
        player = league.team
        before = [c["name"] if c is not None else None for c in league.staff["coordinators"][player - 1]] if 1 <= player <= 32 else None
        heads = [c["name"] if c is not None else None for c in league.staff["coaches"]]
        state = real["begin"](league)
        if not STATE["suspend"]:
            STATE["heads_before"] = heads
            STATE["player_before"] = before
            STATE["player_team"] = player
            snapshot_coordinators(league)
            after_begin(league, state)
        return state

    def offers(league, team):
        got = real["offers"](league, team)
        if not STATE["suspend"]:
            STATE["offers_seen"] += 1
            STATE["found"] += offers_problems(league, team, got)
        return got

    def take_job(league, team):
        state = league.staff["stage"]
        if not STATE["suspend"] and state is not None and (team == state["old_team"] or team not in state["offers"]):
            found("JB2", "season %d: the player took the job of team %d, not one of his offers %s" % (league.season, team, state["offers"]))
        return real["take_job"](league, team)

    def hire_head_coaches(league, staff):
        coaches_before = list(league.staff["coaches"])
        result = real["hire_head_coaches"](league, staff)
        if not STATE["suspend"] and STATE["snapshot"] is not None:
            after_hire_coaches(league, staff, coaches_before)
        return result

    def draw_candidates(league, rnd, surnames, staff):
        result = real["draw_candidates"](league, rnd, surnames, staff)
        if not STATE["suspend"]:
            STATE["found"] += candidate_problems(league, staff)
        return result

    def finish(league):
        let_go = league.staff["stage"]["let_go"] if league.staff["stage"] is not None else 0
        result = real["finish"](league)
        if not STATE["suspend"]:
            STATE["found"] += whole_problems(league)
            if STATE["heads_before"] is not None and STATE["own_fired"] is not None:
                STATE["found"] += changed_problems(league, STATE["heads_before"], set(STATE["own_fired"]), let_go)
            STATE["own_fired"] = STATE["heads_before"] = None
        return result

    def set_goals(league):
        result = real["set_goals"](league)
        if not STATE["suspend"] and league.staff is not None:
            STATE["found"] += goal_problems(league)
        return result

    def game_plan_item(league, week, their_offense, their_defense, offense_book, defense_book, styles, recommend=None):
        item = real_plan(league, week, their_offense, their_defense, offense_book, defense_book, styles, recommend)
        if not STATE["suspend"] and recommend is not None and item is not None and league.staff is not None:
            STATE["plans"] += 1
            STATE["found"] += plan_problems(league, item)
        return item

    def resolve(self, game, state):
        real_resolve(self, game, state)
        source = getattr(game, "franchise_styles", None)
        store = getattr(game, "_franchise_store", None)
        league = getattr(store, "league", None) if store is not None else None
        if not STATE["suspend"] and source is not None and league is not None and league.staff is not None and league.staff["stage"] is None:
            from cfb.extras.franchise.league import team_index
            STATE["games"] += 1
            STATE["found"] += books_problems(league, self.rules, team_index(game.season.tn1, game.season.tn2), team_index(game.season.tn3, game.season.tn4),
                                             state.extras)

    for name, fn in (("apply_verdicts", apply_verdicts), ("begin", begin), ("offers", offers), ("take_job", take_job),
                     ("hire_head_coaches", hire_head_coaches), ("draw_candidates", draw_candidates), ("finish", finish), ("set_goals", set_goals)):
        setattr(S, name, fn)
    TD.game_plan_item = game_plan_item
    PF.PlaybookFlow.resolve = resolve
    S._sx8l_watched = True


def take_found():
    out, STATE["found"] = STATE["found"], []
    return out


def season_fired(season):
    return STATE["fired"].get(season, 0)


# ----- the self-test -----

def selftest():
    """Every check fed a broken case must fail, every good case must pass (a check that cannot fail proves nothing)."""
    import random
    from drrig import SURNAMES
    from cfb.extras import tuning as T
    from cfb.extras.franchise import staff as S
    from cfb.extras.franchise.league import new_league
    from cfb.game.rnd import GameRandom
    out = []
    saved = dict(STATE)
    try:
        fresh()
        STATE["suspend"] = True
        league = new_league(GameRandom(random.Random(5)), SURNAMES, "Kim", 3, "20260101-000000")
        STATE["mirror"] = mirror_of(league)
        out.append(("selftest JB3 goals hold", not goal_problems(league), "a new league's goals are the rule's"))
        league.staff["coaches"][4]["goal"] = ["wins", 16]
        out.append(("selftest JB3 goals", any(c == "JB3" for c, _t in goal_problems(league)), "a goal not of the rule is found"))
        S.set_goals(league)
        goal_problems(league)                                   # the mirror takes the goals again (the broken one above was kept in it)
        wins = [8] * 32
        finish = [0] * 32
        wins[0], wins[1], finish[1] = 3, 12, 1
        S.apply_verdicts(league, wins, finish)
        STATE["found"] = []
        after_verdicts(league, wins, finish)
        out.append(("selftest JB3 ratings hold", not take_found(), "the real verdicts are the worked-out ones"))
        STATE["mirror"] = mirror_of(league)
        for entry in STATE["mirror"].values():
            entry["approval"], entry["seasons"] = 50, 1
        S.apply_verdicts(league, wins, finish)
        league.staff["coaches"][1]["approval"] += 1
        after_verdicts(league, wins, finish)
        out.append(("selftest JB3 ratings", any(c == "JB3" for c, _t in take_found()), "a rating off by one is found"))
        # JB1: a fired coach with 12 wins; and a set of the fired that is not the rule's
        STATE["mirror"] = {team: {"approval": 30, "seasons": 3, "goal": ["wins", 8]} for team in range(1, 33)}
        STATE["wins"] = wins
        after_begin(league, {"fired": [2]})
        got = take_found()
        out.append(("selftest JB1", any(c == "JB1" for c, _t in got) and any(c == "JB3" for c, _t in got),
                    "a coach fired after a winning season is found, and the fired set that is not the rule's"))
        expected = [t for t in range(1, 33) if wins[t - 1] <= 8]
        after_begin(league, {"fired": expected})
        out.append(("selftest JB1 holds", not take_found(), "the rule's fired set passes"))
        STATE["mirror"][2]["seasons"] = 1
        out.append(("selftest JB3 grace", not oracle_fired(STATE["mirror"][2], 3) and oracle_fired(STATE["mirror"][3], 8) and not oracle_fired(STATE["mirror"][4], 9),
                    "the grace, the winning season and the rating each decide"))
        # JB2: offers
        for team in (5, 6, 7, 8):
            league.staff["coaches"][team - 1] = None
        ranks = own_ranks(league)
        good = oracle_offers(league, 5, ranks)
        out.append(("selftest JB2 holds", not offers_problems(league, 5, good) and 5 not in good and len(good) == T.FR_OFFERS, "the rule's offers pass"))
        out.append(("selftest JB2 own team", any("its own" in t for _c, t in offers_problems(league, 5, [5] + good[:2])), "the team that fired him is found"))
        out.append(("selftest JB2 order", bool(offers_problems(league, 5, list(reversed(good)))), "offers not by rank are found"))
        for team in (6, 7, 8):
            league.staff["coaches"][team - 1] = S.new_coach("X%d" % team)
        others = oracle_offers(league, 5, ranks)
        out.append(("selftest JB2 fallback", all(wins[t - 1] <= 8 and t != 5 for t in others) and len(others) == T.FR_OFFERS,
                    "with no open place the offers are teams without a winning season"))
        winner = 2
        out.append(("selftest JB2 winner", any("winning season" in t for _c, t in offers_problems(league, 5, [winner] + others[:2])),
                    "an offer of a team whose coach had a winning season is found"))
        STATE["own_fired"] = [5, 6, 7, 8]
        out.append(("selftest JB7 holds", not any(c == "JB7" for c, _t in offers_problems(league, 5, good)), "three offers pass"))
        out.append(("selftest JB7", any(c == "JB7" for c, _t in offers_problems(league, 5, good[:2])), "two offers are found"))
        STATE["own_fired"] = None
        # JB3 at the stage's end: the fired are gone, the others stay
        league5 = new_league(GameRandom(random.Random(9)), SURNAMES, "Kim", 3, "20260101-000000")
        before = [c["name"] for c in league5.staff["coaches"]]
        out.append(("selftest JB3 changed holds", not changed_problems(league5, before, set(), 0), "nobody fired, nobody changed passes"))
        out.append(("selftest JB3 still there", any("still in his place" in t for _c, t in changed_problems(league5, before, {9}, 0)),
                    "a fired coach still in his place is found (the program's own list is not trusted)"))
        league5.staff["coaches"][10]["name"] = "Changed"
        out.append(("selftest JB3 changed", any("without being fired" in t for _c, t in changed_problems(league5, before, set(), 0)),
                    "a coach who changed without being fired is found"))
        # JB5: promotions and the places opened
        league2 = new_league(GameRandom(random.Random(6)), SURNAMES, "Kim", 3, "20260101-000000")
        coaches = list(league2.staff["coaches"])
        coaches[9] = None
        snap = copy.deepcopy(league2.staff["coordinators"])
        promoted = oracle_promotions(copy.deepcopy(snap), coaches)
        best = max(((c["rating"], -t, -s) for t, pair in enumerate(snap, start=1) for s, c in enumerate(pair)))     # the first in team order, then the offense
        out.append(("selftest JB5 promotion", promoted[0][3] == snap[-best[1] - 1][-best[2]]["name"] and len(promoted) == 1,
                    "the open place takes the best rated coordinator"))
        league2.staff["coaches"][9] = None
        league2.staff["stage"] = {"step": "coaches", "fired": [10], "old_team": 0, "approval": 0, "offers": [], "let_go": 0, "hired": [], "lost": [],
                                  "replaced": [], "candidates": {}, "new": []}
        league2.stage, league2.stage_no = "offseason", 9
        STATE["snapshot"] = copy.deepcopy(league2.staff["coordinators"])
        STATE["mirror"] = mirror_of(league2)
        before = list(league2.staff["coaches"])
        S.hire_head_coaches(league2, False)
        after_hire_coaches(league2, False, before)
        out.append(("selftest JB5 holds", not take_found(), "the real hires and the places opened pass"))
        keep = next(t for t in range(1, 33) if t != 10 and t != league2.team
                    and all(c is not None and c["rating"] >= T.FR_COORD_KEEP for c in league2.staff["coordinators"][t - 1]))
        league2.staff["coordinators"][keep - 1][0] = None
        after_hire_coaches(league2, False, before)
        out.append(("selftest JB5 opened", any("opened" in t for _c, t in take_found()), "a computer team that opens a place the rule keeps is found"))
        league2.staff["stage"]["hired"][0][3] = "Nobody"
        after_hire_coaches(league2, False, before)
        out.append(("selftest JB5 hired", any("head coaches hired" in t for _c, t in take_found()), "a head coach the rule did not hire is found"))
        league2.staff["stage"]["step"] = "draw"
        S.draw_candidates(league2, GameRandom(random.Random(1)), SURNAMES, False)
        out.append(("selftest JB5 candidates hold", not candidate_problems(league2, False), "the real draws pass"))
        key = next(k for k in league2.staff["stage"]["candidates"] if int(k.split(":")[0]) != league2.team)
        rows = league2.staff["stage"]["candidates"][key]
        team, side = (int(p) for p in key.split(":"))
        league2.staff["coordinators"][team - 1][side] = dict(rows[-1], rating=rows[-1]["rating"] - 1)
        out.append(("selftest JB5 best", any("best rated candidate" in t for _c, t in candidate_problems(league2, False)), "a team that did not take the best is found"))
        rows[0]["rating"] = 99
        out.append(("selftest JB5 range", any("out of range" in t for _c, t in candidate_problems(league2, False)), "a candidate out of range is found"))
        # JB4
        league3 = new_league(GameRandom(random.Random(7)), SURNAMES, "Kim", 3, "20260101-000000")
        out.append(("selftest JB4 holds", not whole_problems(league3), "a new league's staff is whole"))
        league3.staff["coordinators"][4][1] = dict(league3.staff["coordinators"][5][0])
        out.append(("selftest JB4 twice", any("twice" in t for _c, t in whole_problems(league3)), "a name twice is found"))
        league3.staff["coaches"][6] = None
        out.append(("selftest JB4 open", any("no head coach" in t for _c, t in whole_problems(league3)), "an open head coach's place is found"))
        # JB6
        out.append(("selftest JB6 holds", fired_verdict([[7] * 20])[0], "seven a season passes"))
        out.append(("selftest JB6 low", not fired_verdict([[2] * 20])[0], "two a season is under the band"))
        out.append(("selftest JB6 late", not fired_verdict([[12] * 10 + [3] * 10])[0], "a band met only by the first seasons fails"))
        out.append(("selftest JB6 season", not fired_verdict([[0, 13] + [7] * 18] * 100)[0] and fired_verdict([[3, 6] + [7] * 18] * 100)[0],
                    "a season whose mean over 100 runs is over the band fails; a gentle start passes"))
        # JB8: the plan and the books
        league4 = new_league(GameRandom(random.Random(8)), SURNAMES, "Kim", 3, "20260101-000000")
        pair = league4.staff["coordinators"][2]
        pair[0].update(rating=80)
        pair[1].update(rating=60, style="air")
        good_item = {"week": 1, "styles": ["pro", "zone", T.FR_GAME_PLAN["offense"]["zone"], "air"]}
        out.append(("selftest JB8 plan holds", not plan_problems(league4, good_item), "the coordinators' plan passes"))
        bad_item = {"week": 1, "styles": ["pro", "zone", T.FR_GAME_PLAN["offense"]["zone"], T.FR_GAME_PLAN["defense"]["pro"]]}
        assert T.FR_GAME_PLAN["defense"]["pro"] != "air"
        out.append(("selftest JB8 plan", bool(plan_problems(league4, bad_item)),
                    "a lesser coordinator's plan that is not his own style is found"))

        class Rules:
            playbooks_on, offense_book, defense_book = True, "team", "classic"

        class X:
            offense_book = [pair[0]["style"], league4.staff["coordinators"][9][0]["style"]]
            defense_book = ["classic", league4.staff["coordinators"][9][1]["style"]]
        out.append(("selftest JB8 books hold", not books_problems(league4, Rules, 3, 10, X), "the coordinators' books pass"))
        X.offense_book = [pair[0]["style"], "classic" if X.offense_book[1] != "classic" else "pro"]
        out.append(("selftest JB8 books", bool(books_problems(league4, Rules, 3, 10, X)), "an opponent not on its coordinator's style is found"))
        # JB9
        before = [c["name"] for c in league4.staff["coordinators"][2]]
        out.append(("selftest JB9 holds", not kept_problems(league4, before, []), "the same coordinators pass"))
        league4.staff["coordinators"][2][1] = dict(league4.staff["coordinators"][2][1], name="Other")
        out.append(("selftest JB9", bool(kept_problems(league4, before, [])) and not kept_problems(league4, before, [(7, 3, 1, before[1])]),
                    "a coordinator changed without a question is found; one hired away is not"))
    finally:
        STATE.clear()
        STATE.update(saved)
    return out
