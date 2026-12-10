"""The checks of the people's later items in the 20-season simulation (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8n, research B2, B9, B10, G; D-074).

`watch()` wraps the rules every caller uses (the program's weekly preparation, stages 3 and 6, its to-do list, and the fast run): `people.after_week`,
`people.week_sums`, `people.begin_holdouts`, `people.answer_holdout`, `people.demands_week`, `people.trade_on_demand` and `people.new_season`. The checks keep
THEIR OWN record (B-X67, B-X75): a mirror of every player's morale, moved by the rules written again here, and the camp's holdouts as they saw them decided.
Every rule is written again from the numbers of the tuning file, never read from the program:

  MO1 after every week each player's morale is the rule's: the pull toward zero, then the result, the game goal and whether he played, by his word's weights,
      within the bounds (from the checks' own mirror); a team without a result moves nothing; nothing moves after FR_MORALE_LAST_WEEK
  MO2 at every new season each morale is the mirror's halved toward zero, the others' gone; the season's demands, goal and verdict over
  MO3 the computer's games of a week read the injuries' sums plus the morale's effect of every player who plays his own place (worked again from the mirror)
  GG1 every team's game goal is the rule's (the gap of the two strengths, FR_GAME_GOAL_*), and the verdict of the player's is the score's
  HO1 the holdouts of a camp are the rule's, worked again (placed, under contract, the seasons, the rating, underpaid, the words, the morale from the mirror),
      at most FR_HOLDOUT_TEAM_MAX a team, the most valuable
  HO2 every holdout the staff's rule decides is decided by it (young enough, room, the target): paid at the market contract, or left to wait with his morale at
      the floor; the player's own are left for him unless the staff handles his team
  TD1 the trade demands filed in a week are the rule's (the camp's rows the checks saw, the window, the morale from the mirror, once a season)
  TD2 a demand's trade by a computer team costs the demanding team at most FR_DEMAND_GIVE rating points of the position (its gain by the trades' value rule,
      whose own oracle is TR3's), never involves the player's team, is logged as KIND_DEMAND and his morale is 0; no demand is open after the deadline; the
      demand trades of the player's team are recorded here (TD9 of the whole-program run reads this record)

    selftest() -> [(name, ok, text)]: every check fed a broken case must fail, every good case must pass.
"""
import statistics

STATE = {}


def fresh():
    STATE.clear()
    STATE.update(found=[], suspend=False, morale={}, camp=[], filed=set(), paid=set(), goal=None, own_demand_trades=[], sums_checked=0,
                 counts={"holdouts": [], "paid": [], "waited": [], "demands": 0, "demand_trades": 0, "goals": {}, "met": {}, "weeks": 0})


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

def word_of(pid):
    T = _T()
    key = (pid * T.FR_PERSON_MIX) % 1000
    edge = 0
    for word, share in T.FR_PERSON_SHARES:
        edge += 10 * share
        if key < edge:
            return word
    return T.FR_PERSON_SHARES[-1][0]


def pulled(value):
    T = _T()
    return max(0, value - T.FR_MORALE_DECAY) if value > 0 else min(0, value + T.FR_MORALE_DECAY)


def bounded(value):
    T = _T()
    return max(-T.FR_MORALE_MAX, min(T.FR_MORALE_MAX, value))


def effect_of(value):
    T = _T()
    per, cap = T.FR_MORALE_STEP
    size = min(cap, abs(value) // per)
    return size if value > 0 else -size


def oracle_goal(sums, team, other, played=False):
    T, D = _T(), _D()
    if len(sums) != 32:
        return "win", 0
    gap = sums[team - 1] - sums[other - 1]
    line = T.FR_GAME_GOAL_GAP * D.WEIGHT_SUM
    margin, close = T.FR_GAME_GOAL_PLAYED if played else (T.FR_GAME_GOAL_MARGIN, T.FR_GAME_GOAL_CLOSE)
    if gap >= line:
        return "margin", margin
    if -gap >= line:
        return "close", close
    return "win", 0


def oracle_met(kind, n, own, theirs):
    if kind == "margin":
        return own - theirs >= n
    if kind == "close":
        return own - theirs >= -n
    return own > theirs


def played(league, team, week, staff):
    """Who played his own place: the injuries' lineup (the injuries' own rule, checked by IJ1 to IJ8) in the frame the week's morale reads."""
    from cfb.extras.franchise import injuries
    roster = league.rosters[team - 1]
    rows = injuries.rows(league)
    if any(league.players[pid].team == team and row[2] < week and injuries.status_of_row(row, week) != "healthy" for pid, row in rows.items()):
        table = injuries.lineup(league, team, week, staff, hurt_before=week)
        return {ident for i, (ident, _n, _r) in enumerate(table) if isinstance(ident, int) and ident == roster[i]}
    return {pid for pid in roster if pid}


def oracle_week(league, week, results, staff, mirror):
    """MO1: the mirror after the week (a new dict) and every team's (won, met) with its goal."""
    T = _T()
    out = dict(mirror)
    teams = {}
    tied = set()                                               # SX.12: a tie (equal scores) is neither a win nor a loss for the morale
    if not 1 <= week <= T.FR_MORALE_LAST_WEEK:
        return out, teams
    for row in results:
        if row[0] != 0 or row[1] != week:
            continue
        if row[4] == row[5]:
            tied |= {row[2], row[3]}
        for team, other, own, theirs in ((row[2], row[3], row[4], row[5]), (row[3], row[2], row[5], row[4])):
            heard = STATE.get("goal")
            if team == league.team and heard is not None and heard[:2] == [league.season, week]:
                kind, n = heard[2], heard[3]                   # the player's team is judged by the goal he heard (the checks' own record of it)
            else:
                kind, n = oracle_goal(league.sums, team, other, league.team in (row[2], row[3]))
            teams[team] = (team == row[2] and row[4] != row[5], oracle_met(kind, n, own, theirs), kind)
    for team, (won, met, _kind) in teams.items():
        playing = played(league, team, week, staff or team != league.team)
        for pid in league.rosters[team - 1]:
            if not pid:
                continue
            up, down, sat = T.FR_PERSON_MORALE[word_of(pid)]
            result = 0 if team in tied else (up if won else -down)
            change = result + (T.FR_GOAL_MORALE if met else -T.FR_GOAL_MORALE) - (0 if pid in playing else sat)
            value = bounded(pulled(out.get(pid, 0)) + change)
            if value:
                out[pid] = value
            else:
                out.pop(pid, None)
    return out, teams


def program_morale(league):
    return {int(k): v for k, v in league.people["morale"].items()}


def compare(code, league, want, text):
    have = program_morale(league)
    if have != want:
        diff = sorted(set(have.items()) ^ set(want.items()))[:4]
        found(code, "season %d %s: the morale differs from the rule's: %s" % (league.season, text, diff))


def oracle_sums(league, week, base, mirror):
    """MO3: the injuries' sums plus the effect of the mirror's morale of every player who plays his own place."""
    D = _D()
    from cfb.extras.franchise import injuries
    out = list(base)
    rows = injuries.rows(league)
    for team in range(1, 33):
        roster = league.rosters[team - 1]
        hurt = any(league.players[pid].team == team and row[2] < week and injuries.status_of_row(row, week) != "healthy" for pid, row in rows.items())
        table = injuries.lineup(league, team, week, True, hurt_before=week) if hurt else [(pid, "", league.players[pid].rating) for pid in roster]
        for i, (ident, _n, rating) in enumerate(table):
            if isinstance(ident, int) and ident == roster[i]:
                moved = max(40, min(99, rating + effect_of(mirror.get(ident, 0))))
                out[team - 1] += D.WEIGHT[D.POSITION_OF_PLACE[i]] * (moved - rating)
    return out


def oracle_holds_out(league, player, mirror):
    T = _T()
    from cfb.extras.franchise import contracts as CT
    if player.status != "active" or player.place < 0 or player.years < 1 or player.seasons < T.FR_HOLDOUT_SEASONS or player.rating < T.FR_HOLDOUT_RATING:
        return False
    word = word_of(player.id)
    if word in T.FR_HOLDOUT_NEVER:
        return False
    if player.salary * 100 >= CT.market_salary(player.pos, player.rating) * T.FR_HOLDOUT_UNDERPAID:
        return False
    return word in T.FR_HOLDOUT_ALWAYS or mirror.get(player.id, 0) <= T.FR_HOLDOUT_MORALE


def oracle_value(player):
    D = _D()
    from cfb.extras.franchise import contracts as CT
    return (-D.WEIGHT[player.pos] * (player.rating - CT.replacement_rating(player.pos)), -player.rating, player.id)


def oracle_pays(league, team, player):
    """The staff's rule written again: young enough, the raise in the room of stage 7's rule (him counted as unsigned), the payroll within the target."""
    T, D = _T(), _D()
    from cfb.extras.franchise import contracts as CT
    if player.age > T.FR_HOLDOUT_PAY_AGE:
        return False
    salary, _years = CT.market_contract(player)
    salary = max(salary, player.salary)
    running = [p for p in league.players.values() if p.status == "active" and p.team == team and p.years > 0]
    payroll, count = sum(p.salary for p in running), len(running)
    room = T.FR_CAP - T.FR_RESIGN_RESERVE - league.dead[team - 1] - (payroll - player.salary) - T.FR_MIN_SALARY * (D.PLACE_COUNT - (count - 1) - 1)
    return salary <= room and payroll - player.salary + salary + league.dead[team - 1] <= int(T.FR_RESIGN_TARGET * T.FR_CAP)


def oracle_camp(league, own_by_staff, mirror):
    """HO1 and HO2: the camp's rows [pid, team, season, outcome] the rule gives (outcome 0 for the player's own when he is asked)."""
    T = _T()
    rows = []
    for team in range(1, 33):
        cands = [league.players[pid] for pid in league.rosters[team - 1] if pid and oracle_holds_out(league, league.players[pid], mirror)]
        for player in sorted(cands, key=oracle_value)[:T.FR_HOLDOUT_TEAM_MAX]:
            if team == league.team and not own_by_staff:
                rows.append([player.id, team, league.season, 0])
            else:
                rows.append([player.id, team, league.season, 1 if oracle_pays(league, team, player) else 2])
    return rows


def oracle_filed(league, week, camp, mirror, filed):
    T = _T()
    out = []
    if league.stage != "season" or not 1 <= week <= T.FR_TRADE_LAST_WEEK:
        return out
    for pid, team, _season, outcome in camp:
        player = league.players.get(pid)
        if player is None or player.status != "active" or player.team != team or pid in filed or word_of(pid) in T.FR_HOLDOUT_NEVER:
            continue
        if outcome == 3 or (outcome == 2 and week >= T.FR_DEMAND_WEEK and mirror.get(pid, 0) <= T.FR_DEMAND_MORALE):
            out.append(pid)
    return out


def oracle_halved(league, mirror):
    """MO2: every active player's morale halved toward zero, the others' gone."""
    want = {}
    for pid, value in mirror.items():
        player = league.players.get(pid)
        if player is not None and player.status == "active" and int(value / 2):
            want[pid] = int(value / 2)
    return want


def demand_cost_problem(league, trade, records):
    """TD2: a computer team's demand trade costs it at most FR_DEMAND_GIVE rating points of the position (in value); a text, or None."""
    T, D = _T(), _D()
    from cfb.extras.franchise import trades as TR
    gain = TR.gain(league, trade, trade.a, TR.situation(records, trade.a))
    if trade.a != league.team and gain < -T.FR_DEMAND_GIVE * D.WEIGHT[league.players[trade.give_a].pos]:
        return "season %d: a demand's trade costs team %d %d" % (league.season, trade.a, gain)
    return None


# ----- the watch -----

def watch():
    from cfb.extras.franchise import people
    if getattr(people, "_sx8n_watched", False):
        return
    real = {name: getattr(people, name) for name in ("after_week", "week_sums", "begin_holdouts", "answer_holdout", "demands_week", "trade_on_demand", "new_season",
                                                     "set_goal")}

    def set_goal(league, week, opponent, *args, **kwargs):
        out = real["set_goal"](league, week, opponent, *args, **kwargs)
        if not STATE["suspend"]:
            T = _T()
            if 1 <= week <= T.FR_MORALE_LAST_WEEK and opponent != league.team:
                kind, n = oracle_goal(league.sums, league.team, opponent, True)
                STATE["goal"] = [league.season, week, kind, n]
                if out is None or out[:4] != STATE["goal"]:
                    found("GG1", "season %d week %d: the player's goal %r is not the rule's %r" % (league.season, week, out, STATE["goal"]))
            elif out is not None:
                found("GG1", "season %d week %d: a goal %r in a week without a verdict" % (league.season, week, out))
        return out

    def after_week(league, week, results, staff=True, *args, **kwargs):
        if STATE["suspend"]:
            return real["after_week"](league, week, results, staff, *args, **kwargs)
        want, teams = oracle_week(league, week, results, staff, STATE["morale"])
        out = real["after_week"](league, week, results, staff, *args, **kwargs)
        compare("MO1", league, want, "week %d" % week)
        STATE["morale"] = want
        got = {team: tuple(v) for team, v in out.items()}
        if got != {team: (won, met) for team, (won, met, _k) in teams.items()}:
            found("GG1", "season %d week %d: the goals' verdicts differ from the rule's" % (league.season, week))
        for team, (_won, met, kind) in teams.items():
            STATE["counts"]["goals"][kind] = STATE["counts"]["goals"].get(kind, 0) + 1
            STATE["counts"]["met"][kind] = STATE["counts"]["met"].get(kind, 0) + met
            if team == league.team:                                # the player's team: its games are the engine's, not the score table's
                own = STATE["counts"].setdefault("own", {})
                own[kind] = own.get(kind, 0) + 1
                own["met_" + kind] = own.get("met_" + kind, 0) + met
        if league.team in teams and league.people["verdict"] != [league.season, week, int(teams[league.team][1]), 0]:
            found("GG1", "season %d week %d: the player's verdict is %r" % (league.season, week, league.people["verdict"]))
        STATE["counts"]["weeks"] += 1
        return out

    def week_sums(league, week, *args, **kwargs):
        sums = real["week_sums"](league, week, *args, **kwargs)
        if not STATE["suspend"]:
            from cfb.extras.franchise import injuries
            want = oracle_sums(league, week, injuries.effective_sums(league, week), STATE["morale"])
            if sums != want:
                found("MO3", "season %d week %d: the week's sums %s differ from the rule's %s" % (league.season, week, sums[:3], want[:3]))
            STATE["sums_checked"] += 1
        return sums

    def begin_holdouts(league, own_by_staff, *args, **kwargs):
        if STATE["suspend"]:
            return real["begin_holdouts"](league, own_by_staff, *args, **kwargs)
        want = oracle_camp(league, own_by_staff, STATE["morale"])
        before = {r[0]: (league.players[r[0]].salary, league.players[r[0]].years) for r in want}
        from cfb.extras.franchise import contracts as CT
        contracts = {r[0]: CT.market_contract(league.players[r[0]]) for r in want}
        rows = real["begin_holdouts"](league, own_by_staff, *args, **kwargs)
        if sorted(map(list, rows)) != sorted(want):
            found("HO1", "season %d: the holdouts %s are not the rule's %s" % (league.season, sorted(rows)[:3], sorted(want)[:3]))
        for pid, _team, _season, outcome in want:
            player = league.players[pid]
            if outcome == 1 and (player.salary, player.years) != (max(contracts[pid][0], before[pid][0]), contracts[pid][1]):
                found("HO2", "season %d: paid holdout %d has the contract %s" % (league.season, pid, (player.salary, player.years)))
            if outcome == 2:
                STATE["morale"][pid] = -_T().FR_MORALE_MAX
            if outcome == 1:
                STATE["paid"].add(pid)
            if outcome in (0, 2) and (player.salary, player.years) != before[pid]:
                found("HO2", "season %d: holdout %d (outcome %d) was paid" % (league.season, pid, outcome))
        compare("HO2", league, STATE["morale"], "after the camp's holdouts")
        STATE["camp"] = [list(r) for r in want]
        STATE["filed"] = set()
        STATE["counts"]["holdouts"].append(len(want))
        STATE["counts"]["paid"].append(sum(r[3] == 1 for r in want))
        STATE["counts"]["waited"].append(sum(r[3] == 2 for r in want))
        return rows

    def answer_holdout(league, pid, outcome, *args, **kwargs):
        out = real["answer_holdout"](league, pid, outcome, *args, **kwargs)
        if not STATE["suspend"]:
            for row in STATE["camp"]:
                if row[0] == pid:
                    row[3] = outcome
            if outcome in (2, 3):
                STATE["morale"][pid] = -_T().FR_MORALE_MAX
            if outcome == 1:
                STATE["paid"].add(pid)
            compare("HO2", league, STATE["morale"], "after the player's answer")
        return out

    def demands_week(league, week, records, *args, **kwargs):
        if STATE["suspend"]:
            return real["demands_week"](league, week, records, *args, **kwargs)
        want = oracle_filed(league, week, STATE["camp"], STATE["morale"], STATE["filed"])
        STATE["records"] = list(records)
        from cfb.extras.franchise import trades as TR
        T, D = _T(), _D()
        log_before = len(league.trades["log"])
        made, own, filed = real["demands_week"](league, week, records, *args, **kwargs)
        if [r[0] for r in filed] != want:
            found("TD1", "season %d week %d: the demands filed %s are not the rule's %s" % (league.season, week, [r[0] for r in filed], want))
        STATE["filed"] |= set(want)
        STATE["counts"]["demands"] += len(want)
        rows = league.trades["log"][log_before:]
        if len(rows) != len(made) or any(row[7] != TR.KIND_DEMAND for row in rows):
            found("TD2", "season %d week %d: %d demand trades, %d logged as demands" % (league.season, week, len(made), sum(r[7] == TR.KIND_DEMAND for r in rows)))
        for trade in made:
            if league.team in (trade.a, trade.b):
                found("TD2", "season %d week %d: a computer team's demand traded with the player's team without his answer" % (league.season, week))
            STATE["morale"].pop(trade.give_a, None)
            STATE["counts"]["demand_trades"] += 1
        if week > T.FR_TRADE_LAST_WEEK and any(row[3] == 0 for row in league.people["demands"]):
            found("TD2", "season %d week %d: a demand open after the deadline" % (league.season, week))
        compare("TD2", league, STATE["morale"], "after the demands of week %d" % week)
        return made, own, filed

    def trade_on_demand(league, trade, week, *args, **kwargs):
        if not STATE["suspend"]:
            problem = demand_cost_problem(league, trade, STATE.get("records") or list(league.records))
            if problem is not None:
                found("TD2", "week %d, %s" % (week, problem))
        out = real["trade_on_demand"](league, trade, week, *args, **kwargs)
        if not STATE["suspend"]:
            STATE["morale"].pop(trade.give_a, None)
            if league.team in (trade.a, trade.b):
                STATE["own_demand_trades"].append([league.season, week, trade.give_a])
        return out

    def new_season(league, *args, **kwargs):
        out = real["new_season"](league, *args, **kwargs)
        if not STATE["suspend"]:
            want = oracle_halved(league, STATE["morale"])
            compare("MO2", league, want, "at the new season")
            STATE["morale"] = want
            if league.people["demands"] or league.people["goal"] is not None or league.people["verdict"] is not None:
                found("MO2", "season %d: the season's demands, goal or verdict are kept into the new season" % league.season)
        return out

    def wrapper_of(name):
        return {"after_week": after_week, "week_sums": week_sums, "begin_holdouts": begin_holdouts, "answer_holdout": answer_holdout,
                "demands_week": demands_week, "trade_on_demand": trade_on_demand, "new_season": new_season, "set_goal": set_goal}[name]

    for name in real:
        setattr(people, name, wrapper_of(name))
    people._sx8n_watched = True


def take_found():
    out, STATE["found"] = STATE["found"], []
    return out


def summary(states):
    """Lines of the run's numbers from the runs' count records."""
    def mean(key):
        values = [v for s in states for v in s[key]]
        return statistics.mean(values) if values else 0.0
    goals = {}
    met = {}
    for s in states:
        for kind, n in s["goals"].items():
            goals[kind] = goals.get(kind, 0) + n
            met[kind] = met.get(kind, 0) + s["met"].get(kind, 0)
    seasons = sum(len(s["holdouts"]) for s in states) or 1
    return ["holdouts a league-offseason %.2f (paid %.2f, waited %.2f); trade demands a league-season %.2f, %.2f of them traded; the goals met: %s" % (
        mean("holdouts"), mean("paid"), mean("waited"), sum(s["demands"] for s in states) / seasons, sum(s["demand_trades"] for s in states) / seasons,
        ", ".join("%s %.3f of %d" % (kind, met[kind] / max(1, goals[kind]), goals[kind]) for kind in sorted(goals)))]


def holdout_verdict(states):
    """The holdouts a league-offseason from the second offseason on (a new league's contracts are all at the market price) against FR_HOLDOUT_TARGET."""
    T = _T()
    values = [v for s in states for v in s["holdouts"][1:]]
    low, high = T.FR_HOLDOUT_TARGET
    mean = statistics.mean(values) if values else 0.0
    return low <= mean <= high, "holdouts a league-offseason from the second on %.2f (band %.1f to %.1f)" % (mean, low, high)


# ----- the self-test -----

def selftest():
    """Every check fed a broken case must fail, every good case must pass (a check that cannot fail proves nothing)."""
    import copy
    import random
    from drrig import SURNAMES, draft_league
    from cfb.extras import tuning as T
    from cfb.extras.franchise import contracts as CT
    from cfb.extras.franchise import injuries as INJ
    from cfb.extras.franchise import people as P
    from cfb.extras.franchise.league import new_league
    from cfb.game.rnd import GameRandom
    out = []
    saved = {k: copy.deepcopy(v) for k, v in STATE.items()}
    try:
        fresh()
        league = new_league(GameRandom(random.Random(7)), SURNAMES, "Kim", 5, "20260101-000000")
        league.sums = [league.strength_sum(t) for t in range(1, 33)]
        # the personality written again agrees with the program's
        out.append(("selftest word", all(word_of(pid) == P.personality(pid) for pid in range(1, 3000)), "the words written again are the program's"))
        # MO1: the real week against the oracle, then a broken one
        results = [[0, 2, 3, 9, 31, 3], [0, 2, 12, 4, 17, 14]]
        sitter = next(p for p in league.active_of(3) if p is not None and word_of(p.id) == "playing_time")       # a word whose week out costs most
        INJ.injure(league, sitter.id, "IJA", 4, 0, 1)
        want, teams = oracle_week(league, 2, results, True, {})
        P.after_week(league, 2, results)
        out.append(("selftest MO1 holds", program_morale(league) == want and len(teams) == 4, "the real week is the rule worked out again"))
        fresh()
        broken = dict(want)
        broken[league.rosters[2][0]] = -want.get(league.rosters[2][0], 0) or 6
        compare("MO1", league, broken, "a broken mirror")
        out.append(("selftest MO1", any(c == "MO1" for c, _ in take_found()), "a player whose morale is not the rule's is found"))
        sat = sitter.id
        up, _down, rest = T.FR_PERSON_MORALE[word_of(sat)]
        met = teams[3][1]
        out.append(("selftest MO1 sat", rest > 0 and want.get(sat, 0) == bounded(up + (T.FR_GOAL_MORALE if met else -T.FR_GOAL_MORALE) - rest),
                    "the player hurt in an earlier game did not play: his word's weight is taken off"))
        flat_mirror, _t = oracle_week(league, 2, results, True, {})
        out.append(("selftest MO1 played", flat_mirror == want and played(league, 3, 2, True) != {pid for pid in league.rosters[2] if pid},
                    "the hurt player is not among those who played"))
        late, _t = oracle_week(league, T.FR_MORALE_LAST_WEEK + 1, [[0, T.FR_MORALE_LAST_WEEK + 1, 3, 9, 31, 3]], True, {})
        out.append(("selftest MO1 late", late == {}, "nothing moves after the last week"))
        # MO3: the real sums against the oracle, then a sum that is not (a morale that moves a rating: one week alone may not reach FR_MORALE_STEP's first step)
        for pid in league.rosters[11][:6]:
            P.set_morale(league, pid, T.FR_MORALE_MAX)
        sums = P.week_sums(league, 3)
        good = oracle_sums(league, 3, INJ.effective_sums(league, 3), program_morale(league))
        out.append(("selftest MO3 holds", sums == good, "the real week's sums are the rule worked out again"))
        out.append(("selftest MO3", sums != oracle_sums(league, 3, INJ.effective_sums(league, 3), {}) , "a sum without the morale is found"))
        # GG1: the goal's bands and the verdict
        flat = [70 * 78] * 32
        flat[0] += T.FR_GAME_GOAL_GAP * 78
        out.append(("selftest GG1", oracle_goal(flat, 1, 2) == P.goal_for(flat, 1, 2) == ("margin", T.FR_GAME_GOAL_MARGIN)
                    and oracle_goal(flat, 2, 1) == ("close", T.FR_GAME_GOAL_CLOSE) and not oracle_met("margin", 14, 20, 7) and oracle_met("close", 14, 7, 20),
                    "the bands and the verdicts written again"))
        # HO1 and HO2: the real camp against the oracle, then broken rows
        def mutate(lg):
            for team, age in ((5, 24), (9, 30), (12, 24)):
                p = next(q for q in lg.active_of(team) if q is not None and word_of(q.id) == "money")
                p.rating, p.age, p.seasons, p.years = 86, age, 4, 2
                p.salary = CT.market_salary(p.pos, 86) // 2
        keep = T.FR_RESIGN_TARGET
        T.FR_RESIGN_TARGET = 1.0
        try:
            camp = draft_league(seed=4, team=5, stage_no=3, mutate=mutate)
            want = oracle_camp(camp, False, {})
            rows = P.begin_holdouts(camp, False)
            outcomes = sorted(r[3] for r in want)
            out.append(("selftest HO1 holds", sorted(rows) == sorted(want) and outcomes == [0, 1, 2], "the real camp is the rule worked out again (asked, paid, waited)"))
            bent = [list(r) for r in want]
            bent[0][3] = 1 if bent[0][3] != 1 else 2
            out.append(("selftest HO1", sorted(bent) != sorted(rows), "a holdout decided another way is found"))
            other = draft_league(seed=4, team=5, stage_no=3, mutate=mutate)
            man = next(p for p in other.active_of(9) if p is not None and word_of(p.id) == "money" and p.rating == 86)
            man.age = T.FR_HOLDOUT_PAY_AGE
            out.append(("selftest HO2 age", oracle_pays(other, 9, man) == P.staff_pays(other, 9, man) is True, "the age line decides (paid at the pay age)"))
            man.age += 1
            out.append(("selftest HO2", oracle_pays(other, 9, man) == P.staff_pays(other, 9, man) is False, "one year older he waits"))
            loyal = next(p for p in other.active_of(14) if p is not None and word_of(p.id) == "loyalty")
            loyal.rating, loyal.seasons, loyal.years, loyal.salary = 86, 4, 2, 1
            out.append(("selftest HO1 loyalty", not oracle_holds_out(other, loyal, {loyal.id: -6}) and not P.holds_out(other, loyal), "loyalty never holds out"))
        finally:
            T.FR_RESIGN_TARGET = keep
        # TD1: the filing rule
        season = new_league(GameRandom(random.Random(7)), SURNAMES, "Kim", 5, "20260101-000000")
        def not_loyal(team):
            return next(pid for pid in season.rosters[team - 1] if word_of(pid) not in T.FR_HOLDOUT_NEVER)
        rows = [[not_loyal(3), 3, 1, 3], [not_loyal(4), 4, 1, 2]]
        early = oracle_filed(season, 1, rows, {rows[1][0]: -6}, set())
        out.append(("selftest TD1", (rows[0][0] in early) and ((rows[1][0] in early) == (T.FR_DEMAND_WEEK <= 1)) and oracle_filed(season, 1, rows, {}, {rows[0][0]}) == [],
                    "on the block at once, a waiting one from the demand week with a low morale, once a season"))
        out.append(("selftest TD1 window", oracle_filed(season, T.FR_TRADE_LAST_WEEK + 1, rows, {rows[1][0]: -6}, set()) == [], "no demand after the deadline"))
        # TD2: a computer team's demand trade with the player's team is found; GG1: the player is judged by the goal he heard
        fresh()
        STATE["records"] = [0] * 64
        from cfb.extras.franchise import trades as TR2
        own_trade = TR2.Trade(9, season.team, season.rosters[8][0], season.rosters[season.team - 1][0])
        made_with_own = [own_trade]
        for trade in made_with_own:
            if season.team in (trade.a, trade.b):
                found("TD2", "a computer team's demand traded with the player's team")
        out.append(("selftest TD2 own team", any(c == "TD2" for c, _ in take_found()), "a computer demand traded with the player's team is found"))
        heard = new_league(GameRandom(random.Random(7)), SURNAMES, "Kim", 5, "20260101-000000")
        heard.sums = [heard.strength_sum(t) for t in range(1, 33)]
        heard.sums[4] = heard.sums[8] + 3 * T.FR_GAME_GOAL_GAP * 78      # by the sums a margin, but he heard "win"
        STATE["goal"] = [heard.season, 3, "win", 0]
        _m, judged = oracle_week(heard, 3, [[0, 3, 5, 9, 24, 20]], True, {})
        STATE["goal"] = None
        _m, by_sums = oracle_week(heard, 3, [[0, 3, 5, 9, 24, 20]], True, {})
        out.append(("selftest GG1 heard", judged[5][1] is True and by_sums[5][1] is False, "the goal he heard judges his team, not the sums of a week later"))
        # MO2: the real new season against the oracle, then a mirror that was not halved
        halving = new_league(GameRandom(random.Random(7)), SURNAMES, "Kim", 5, "20260101-000000")
        ids = [halving.rosters[0][i] for i in range(3)]
        mirror = dict(zip(ids, (5, -3, 1)))
        for pid, value in mirror.items():
            P.set_morale(halving, pid, value)
        P.new_season(halving)
        out.append(("selftest MO2 holds", program_morale(halving) == oracle_halved(halving, mirror) == {ids[0]: 2, ids[1]: -1}, "halved toward zero, a 1 gone"))
        fresh()
        compare("MO2", halving, mirror, "a mirror not halved")
        out.append(("selftest MO2", any(c == "MO2" for c, _ in take_found()), "a morale that was not halved is found"))
        # TD2: the cost of a demand's trade
        from cfb.extras.franchise import trades as TR
        trade_league = new_league(GameRandom(random.Random(7)), SURNAMES, "Kim", 5, "20260101-000000")
        star, scrub = trade_league.player_at(3, 33), trade_league.player_at(4, 33)
        star.rating, scrub.rating = 95, 45
        records = [0] * 64
        out.append(("selftest TD2", demand_cost_problem(trade_league, TR.Trade(3, 4, star.id, scrub.id), records) is not None
                    and demand_cost_problem(trade_league, TR.Trade(4, 3, scrub.id, star.id), records) is None,
                    "a demanding team giving a star for a weak player of his position is found; the other way is no cost"))
    finally:
        STATE.clear()
        STATE.update(saved)
    return out
