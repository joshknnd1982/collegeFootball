"""The checks of the game's later items in the 20-season simulation (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 17 SX.8o, research B2, B7, B8, B11, G; D-076).

`watch()` wraps the rules every caller uses (the program's weekly preparation, stage 1, its games, and the fast run): `workload.count_games`,
`workload.new_season`, `injuries.after_games`, `honors.stage_one`, `honors.apply` and (the whole-program run) `injury_flow.GameInjuries.after_play` and
`commit`. The checks keep THEIR OWN record (B-X67, B-X75): the games each player played his own place, the backs' carries, the awards and the hall's members
as they saw them made. Every rule is written again from the numbers of the tuning file, never read from the program:

  AW1 the season's awards are the rule's, worked again from the checks' own games: the most valuable player from a play-off team by the position's weight,
      the other awards every position alike, the rookie in his first season and never a kicker or a punter, the coach of the year by his rank's expectation;
      a season has its awards once, and every award row names a player who played FR_AWARD_MIN_GAMES games
  AW2 after every count the games of the league are the checks' own (people's lineup written again: a player who plays his own place of the week's lineup),
      at most 16 a season, none after the season's end
  HF1 the hall's class is the rule's, worked again from the checks' own record of the awards and the hall (left FR_HOF_WAIT seasons or more before, a star or an
      award winner, the bar, the best first, at most FR_HOF_CLASS); every member stays in the league as a former player
  WL1 after the week's draws every back's carries are the checks' own: the teams the engine did not play gain FR_WORKLOAD_RUNS shared by the carry weights of
      the ratings the game read (written again), the others nothing; the workload's hits are backs past their free carries (from the checks' own count)
  WL2 (the whole-program run) a played game's carries are its backs' rushes as the checks saw the plays, and they join the season with the result

    selftest() -> [(name, ok, text)]: every check fed a broken case must fail, every good case must pass.
"""
import copy
import statistics

STATE = {}


def fresh():
    STATE.clear()
    STATE.update(found=[], suspend=False, games={}, carries={}, season=None, awards=[], hall=[], seen_awards=set(), game_rushes={},
                 counts={"awards": {}, "inducted": [], "workload_hits": 0, "weeks": 0, "seasons": 0, "played_carries": 0, "checked_games": 0,
                           "weighted_draws": 0, "moved_returns": 0})


fresh()


def _T():
    from cfb.extras import tuning as T
    return T


def _D():
    from cfb.extras.franchise import data as D
    return D


def found(code, text):
    STATE["found"].append((code, text))


# ----- the rules written again -----

def step_of(x, per, cap):
    size = min(cap, abs(x) // per)
    return size if x > 0 else -size


def weight_of(rating):
    base, per, cap = _T().FR_CARRY_WEIGHT
    return base + step_of(rating - 70, per, cap)


def played_oracle(league, week, staff):
    """The players who played their own place in the game of `week`: the week's lineup (the injuries of earlier games) of every team."""
    from cfb.extras.franchise import injuries
    out = set()
    for team in range(1, 33):
        table = injuries.lineup(league, team, week, staff or team != league.team, hurt_before=week)
        roster = league.rosters[team - 1]
        out |= {entry[0] for index, entry in enumerate(table) if isinstance(entry[0], int) and entry[0] == roster[index]}
    return out


def rated(league, team, table):
    """The lineup with the morale of the players who play their own place (the people's rule, checked by MO3)."""
    from cfb.extras.franchise import people
    return people.with_morale(league, team, table) if people.has_morale(league) else table


def expected_oracle(table):
    D, T = _D(), _T()
    shares = [(table[i][0], weight_of(table[i][2])) for i in D.PLACES_OF["RB"]]
    total = sum(w for _i, w in shares)
    out = {}
    for identity, w in shares:
        if isinstance(identity, int):
            out[identity] = out.get(identity, 0) + (2 * T.FR_WORKLOAD_RUNS * w + total) // (2 * total)
    return out


def extra_oracle(league, pid):
    T = _T()
    player = league.players.get(pid)
    if player is None or player.pos != "RB":
        return 0
    over = STATE["carries"].get(pid, 0) - T.FR_WORKLOAD_FREE
    if over < T.FR_WORKLOAD_PER:
        return 0
    return min(T.FR_WORKLOAD_MAX, over // T.FR_WORKLOAD_PER * T.FR_WORKLOAD_PCT)


def awards_oracle(league, wins, finish, games):
    """The award rows of the season by the rule, from `games` (pid -> games)."""
    D, T = _D(), _T()
    pool = []
    weeks = max(games.values(), default=0)                       # the weeks counted (16 in a whole season)
    least = -(-T.FR_AWARD_MIN_GAMES * weeks // 16)
    for team in range(1, 33):
        for pid in league.rosters[team - 1]:
            p = league.players.get(pid) if pid else None
            if p is None or not weeks or games.get(pid, 0) < least:
                continue
            g = games[pid]
            over = max(0, p.rating - T.FR_AWARD_BASE)
            win = T.FR_AWARD_WIN * wins[team - 1]
            pool.append((D.WEIGHT[p.pos] * over * g // weeks + win, 2 * over * g // weeks + win, p))
    key = lambda v, p: (-v, -p.rating, p.id)                    # noqa: E731
    rows = []
    mvp = min([(v, p) for v, _u, p in pool if finish[p.team - 1] > 0], key=lambda item: key(*item), default=(None, None))[1]
    for award, ok in (("mvp", None), ("opoy", lambda p: p.pos in ("RB", "WR") and p is not mvp), ("dpoy", lambda p: p.pos in ("DL", "LB", "CB", "S") and p is not mvp),
                      ("roy", lambda p: p.seasons == 0 and p.pos not in ("K", "P"))):
        winner = mvp if award == "mvp" else min([(u, p) for _v, u, p in pool if ok(p)], key=lambda item: key(*item), default=(None, None))[1]
        if winner is not None:
            rows.append([league.season, award, winner.id, winner.name, winner.pos, winner.team])
    sums = league.sums
    ranked = sorted(range(1, 33), key=lambda t: (-sums[t - 1], t))
    rank = {t: i for i, t in enumerate(ranked, start=1)}
    expect = lambda t: T.FR_COACH_EXPECT[min(7, (rank[t] - 1) // 4)]      # noqa: E731
    team = min(range(1, 33), key=lambda t: (-(10 * wins[t - 1] - expect(t)), -wins[t - 1], t))
    name = league.coach if team == league.team else league.staff["coaches"][team - 1]["name"]
    rows.append([league.season, "coy", 0, name, "", team])
    return rows


def hall_oracle(league, awards, hall):
    """The class of this stage 1 by the rule, from the checks' own awards and hall."""
    D, T = _D(), _T()
    members = {row[0] for row in hall}
    points = {}
    for row in awards:
        points[row[2]] = points.get(row[2], 0) + T.FR_HOF_AWARD_POINTS.get(row[1], 0)
    winners = {row[2] for row in awards if row[2]}
    out = []
    for p in league.players.values():
        if p.status == "active" or p.left == 0 or league.season - p.left < T.FR_HOF_WAIT or p.id in members:
            continue
        if p.peak < D.STAR_PEAK and p.id not in winners:
            continue
        value = p.peak + p.seasons + points.get(p.id, 0)
        if value >= T.FR_HOF_BAR:
            out.append((-value, -p.peak, p.id))
    return [pid for _v, _p, pid in sorted(out)[:T.FR_HOF_CLASS]]


# ----- the pure checks (each fed broken cases in selftest) -----

def games_problems(league, want, label):
    got = {int(k): v for k, v in league.usage["games"].items()} if league.usage["season"] == league.season else {}
    if got != want:
        diff = sorted(set(got.items()) ^ set(want.items()))[:3]
        return [("AW2", "season %d %s: the games %s are not the checks' own" % (league.season, label, diff))]
    if any(v > 16 for v in got.values()):
        return [("AW2", "season %d %s: more than 16 games" % (league.season, label))]
    return []


def award_problems(league, rows, want, games):
    T = _T()
    out = []
    if [list(r) for r in rows] != want:
        out.append(("AW1", "season %d: the awards %s are not the rule's %s" % (league.season, [r[1:3] for r in rows], [r[1:3] for r in want])))
    weeks = max(games.values(), default=0)
    for r in rows:
        if r[1] != "coy" and games.get(r[2], 0) < -(-T.FR_AWARD_MIN_GAMES * weeks // 16):
            out.append(("AW1", "season %d: %s went to player %d of %d games" % (league.season, r[1], r[2], games.get(r[2], 0))))
    if league.season in STATE["seen_awards"]:
        out.append(("AW1", "season %d: the awards are given twice" % league.season))
    return out


def hall_problems(league, inducted_ids, want):
    out = []
    if list(inducted_ids) != want:
        out.append(("HF1", "season %d: the hall's class %s is not the rule's %s" % (league.season, list(inducted_ids), want)))
    return out


def members_problems(league, hall):
    out = []
    for pid, _season in hall:
        p = league.players.get(pid)
        if p is None or p.status == "active":
            out.append(("HF1", "season %d: the hall's member %d is not a former player of the league" % (league.season, pid)))
    return out


def carries_problems(league, want, label):
    got = {int(k): v for k, v in league.usage["carries"].items()} if league.usage["season"] == league.season else {}
    if got != want:
        diff = sorted(set(got.items()) ^ set(want.items()))[:3]
        return [("WL1", "season %d %s: the carries %s are not the checks' own" % (league.season, label, diff))]
    return []


def game_carries_problems(season, week, got, rushes):
    """WL2: a played game's carries (the game's record) are its backs' rushes as the checks saw the plays, ten tenths a rush."""
    if got != rushes:
        return [("WL2", "season %d week %d: the game's carries %s are not its rushes %s" % (season, week, sorted(got.items())[:3], sorted(rushes.items())[:3]))]
    return []


def weight_problems(program):
    """WL1: the program's carry weight agrees with the rule written again at every rating."""
    bad = [r for r in range(40, 100) if program(r) != weight_of(r)]
    return [("WL1", "the carry weights differ at ratings %s" % bad[:5])] if bad else []


def hit_problems(league, hits, heavy):
    out = []
    for pid in hits:
        if pid not in heavy:
            out.append(("WL1", "season %d: a workload hit of player %d, who was not past his free carries" % (league.season, pid)))
    return out


# ----- the watch -----

def _season_turn(league):
    if STATE["season"] != league.season:
        STATE["season"] = league.season
        STATE["games"], STATE["carries"] = {}, {}


def watch():
    from cfb.extras.franchise import honors, injuries, injury_flow, workload
    if getattr(workload, "_sx8o_watched", False):
        return
    real = {"count_games": workload.count_games, "new_season": workload.new_season, "after_games": injuries.after_games,
            "stage_one": honors.stage_one, "apply": honors.apply, "after_play": injury_flow.GameInjuries.after_play,
            "commit": injury_flow.GameInjuries.commit}

    def count_games(league, week, staff=True, *args, **kwargs):
        if STATE["suspend"] or not 1 <= week <= 16:
            return real["count_games"](league, week, staff, *args, **kwargs)
        _season_turn(league)
        for pid in played_oracle(league, week, staff):
            STATE["games"][pid] = STATE["games"].get(pid, 0) + 1
        out = real["count_games"](league, week, staff, *args, **kwargs)
        STATE["found"] += games_problems(league, STATE["games"], "week %d" % week)
        STATE["counts"]["weeks"] += 1
        return out

    def new_season(league, *args, **kwargs):
        out = real["new_season"](league, *args, **kwargs)
        if not STATE["suspend"]:
            STATE["games"], STATE["carries"] = {}, {}
            STATE["season"] = league.season
            if league.usage["games"] or league.usage["carries"]:
                found("AW2", "season %d: the counts are not empty at the new season" % league.season)
        return out

    def after_games(league, week, rnd, surnames, played=(), *args, **kwargs):
        T = _T()
        if STATE["suspend"] or not 1 <= week <= T.FR_INJ_LAST_WEEK:
            return real["after_games"](league, week, rnd, surnames, played, *args, **kwargs)
        _season_turn(league)
        expected, heavy = {}, set()
        for team in range(1, 33):
            if team in played:
                continue
            table = injuries.lineup(league, team, week, False, hurt_before=week)
            for pid, tenths in expected_oracle(rated(league, team, table)).items():
                expected[pid] = expected.get(pid, 0) + tenths
                if extra_oracle(league, pid):
                    heavy.add(pid)
        done = real["after_games"](league, week, rnd, surnames, played, *args, **kwargs)
        for pid, tenths in expected.items():
            STATE["carries"][pid] = STATE["carries"].get(pid, 0) + tenths
        STATE["found"] += carries_problems(league, {k: min(v, 20000) for k, v in STATE["carries"].items()}, "week %d" % week)
        STATE["found"] += hit_problems(league, getattr(done, "workload", []), heavy)
        STATE["counts"]["workload_hits"] += len(getattr(done, "workload", []))
        return done

    def stage_one(league, wins, finish, *args, **kwargs):
        rows, inducted = real["stage_one"](league, wins, finish, *args, **kwargs)
        if not STATE["suspend"]:
            _season_turn(league)
            STATE["found"] += award_problems(league, rows, awards_oracle(league, wins, finish, STATE["games"]), STATE["games"])
            STATE["found"] += hall_problems(league, [p.id for p in inducted], hall_oracle(league, STATE["awards"], STATE["hall"]))
            STATE["found"] += members_problems(league, STATE["hall"])
        return rows, inducted

    def apply(league, rows, inducted, *args, **kwargs):
        out = real["apply"](league, rows, inducted, *args, **kwargs)
        if not STATE["suspend"]:
            STATE["seen_awards"].add(league.season)
            STATE["awards"] += [list(r) for r in rows]
            STATE["hall"] += [[p.id, league.season] for p in inducted]
            for r in rows:
                STATE["counts"]["awards"].setdefault(r[1], {})
                key = r[4] or "coach"
                STATE["counts"]["awards"][r[1]][key] = STATE["counts"]["awards"][r[1]].get(key, 0) + 1
            STATE["counts"]["inducted"].append(len(inducted))
            STATE["counts"]["seasons"] += 1
        return out

    def after_play(self, state, outcome, *args, **kwargs):
        from cfb.game import outcome as O
        D = _D()
        if not STATE["suspend"] and self.exposed and self.state is not None and outcome.then is None and not outcome.two_point_try \
                and outcome.kind == O.RUN and not outcome.qb_run:
            identity = self.identity[outcome.offense][D.PLACES_OF["RB"][0] + outcome.carrier - 1]
            if isinstance(identity, int):
                rushes = STATE["game_rushes"].setdefault(id(self), {})
                rushes[identity] = rushes.get(identity, 0) + 10
        return real["after_play"](self, state, outcome, *args, **kwargs)

    def commit(self, *args, **kwargs):
        if STATE["suspend"] or self.state is None:
            return real["commit"](self, *args, **kwargs)
        rushes = STATE["game_rushes"].pop(id(self), {})
        got = {int(k): v for k, v in self.record.get("carries", {}).items()}
        STATE["found"] += game_carries_problems(self.league.season, self.week, got, rushes)
        _season_turn(self.league)
        out = real["commit"](self, *args, **kwargs)
        for pid, tenths in rushes.items():
            STATE["carries"][pid] = min(20000, STATE["carries"].get(pid, 0) + tenths)
        STATE["counts"]["played_carries"] += sum(rushes.values())
        STATE["counts"]["checked_games"] += 1
        return out

    from cfb.extras.franchise import ratings
    from cfb.extras.nfl_rules import NflRules
    real_draw, real_return = NflRules.draw_carrier, ratings.FranchiseModifiers.return_shortest

    def draw_carrier(self, state, rnd, *args, **kwargs):
        values = self.modifiers.carrier_weights(state) if hasattr(self.modifiers, "carrier_weights") else None
        if not STATE["suspend"] and values is not None and len(set(values)) > 1:
            STATE["counts"]["weighted_draws"] += 1
        return real_draw(self, state, rnd, *args, **kwargs)

    def return_shortest(self, side, returner, *args, **kwargs):
        out = real_return(self, side, returner, *args, **kwargs)
        if not STATE["suspend"] and out != 12:
            STATE["counts"]["moved_returns"] += 1
        return out
    NflRules.draw_carrier, ratings.FranchiseModifiers.return_shortest = draw_carrier, return_shortest
    workload.count_games, workload.new_season, injuries.after_games = count_games, new_season, after_games
    honors.stage_one, honors.apply = stage_one, apply
    injury_flow.GameInjuries.after_play, injury_flow.GameInjuries.commit = after_play, commit
    workload._sx8o_watched = True


def take_found():
    out, STATE["found"] = STATE["found"], []
    return out


def fit_oracle(league, team, week):
    """JB8 restated (SX.8o): the styles a team's coordinators play in a franchise game (every team, the player's "team" playbook too): their own, unless
    the team's lineup leans by FR_FIT_GAP (written again in floating point; the player's lineup by his own decisions about his hurt men)."""
    from cfb.extras.franchise import injuries
    D, T = _D(), _T()
    pair = league.staff["coordinators"][team - 1]
    own = (pair[0]["style"], pair[1]["style"])
    table = rated(league, team, injuries.lineup(league, team, week, team != league.team, hurt_before=week))
    rb = [(weight_of(table[i][2]), table[i][2]) for i in D.PLACES_OF["RB"]]
    wr = [(weight_of(table[i][2]), table[i][2]) for i in D.PLACES_OF["WR"]]
    run = sum(w * r for w, r in rb) / sum(w for w, _ in rb)
    passing = (2 * table[D.PLACES_OF["QB"][0]][2] + sum(w * r for w, r in wr) / sum(w for w, _ in wr)) / 3
    front = statistics.mean(table[i][2] for p in ("DL", "LB") for i in D.PLACES_OF[p])
    cover = statistics.mean(table[i][2] for p in ("CB", "S") for i in D.PLACES_OF[p])
    eps = 1e-9
    o = T.FR_FIT_STYLES["pass"] if passing - run >= T.FR_FIT_GAP - eps else T.FR_FIT_STYLES["run"] if run - passing >= T.FR_FIT_GAP - eps else own[0]
    d = T.FR_FIT_STYLES["rush"] if front - cover >= T.FR_FIT_GAP - eps else T.FR_FIT_STYLES["cover"] if cover - front >= T.FR_FIT_GAP - eps else own[1]
    return o, d


def summary(states):
    """Lines of the run's numbers from the runs' count records."""
    seasons = sum(s["seasons"] for s in states) or 1
    awards = {}
    for s in states:
        for award, table in s["awards"].items():
            for key, n in table.items():
                awards.setdefault(award, {})[key] = awards.setdefault(award, {}).get(key, 0) + n
    parts = []
    for award in ("mvp", "opoy", "dpoy", "roy"):
        table = awards.get(award, {})
        total = sum(table.values()) or 1
        parts.append("%s %s" % (award, ", ".join("%s %.0f%%" % (k, 100 * v / total) for k, v in sorted(table.items(), key=lambda kv: -kv[1])[:3])))
    inducted = [n for s in states for n in s["inducted"]]
    late = [n for s in states for n in s["inducted"][10:]]
    return ["awards by position: %s" % "; ".join(parts),
            "the hall of fame: %.2f inducted a season (%.2f from season 11 on); workload hits %.2f a league-season; played games checked %d" % (
                statistics.mean(inducted) if inducted else 0, statistics.mean(late) if late else 0,
                sum(s["workload_hits"] for s in states) / seasons, sum(s["checked_games"] for s in states))]


# ----- selftest -----

def selftest():
    """Every check fed a broken case must fail, every good case must pass (a check that cannot fail proves nothing)."""
    import random
    from drrig import SURNAMES
    from cfb.extras.franchise import honors as H
    from cfb.extras.franchise import injuries as INJ
    from cfb.extras.franchise import workload as W
    from cfb.extras.franchise.league import new_league
    from cfb.game.rnd import GameRandom
    D, T = _D(), _T()
    saved = {k: copy.deepcopy(v) for k, v in STATE.items()}
    out = []
    try:
        fresh()
        league = new_league(GameRandom(random.Random(31)), SURNAMES, "Kim", 5, "20260101-000000")
        league.sums = [league.strength_sum(t) for t in range(1, 33)]
        league.gtp = 3
        # AW2
        want = {pid: 1 for pid in played_oracle(league, 2, True)}
        league.usage = {"season": league.season, "games": {str(k): v for k, v in want.items()}, "carries": {}}
        out.append(("selftest AW2 holds", not games_problems(league, want, "x"), "the lineup's players counted once pass"))
        broken = dict(want)
        broken[next(iter(broken))] = 2
        out.append(("selftest AW2", bool(games_problems(league, broken, "x")), "a game counted twice is found"))
        # AW1
        games = {pid: 16 for roster in league.rosters for pid in roster if pid}
        wins, finish = [8] * 32, [0] * 32
        finish[3] = 2
        league.usage["games"] = {str(k): v for k, v in games.items()}
        rows = H.season_awards(league, wins, finish)
        oracle = awards_oracle(league, wins, finish, games)
        out.append(("selftest AW1 holds", not award_problems(league, rows, oracle, games), "the rule's awards pass"))
        best_qb = max((league.player_at(t, D.PLACES_OF["QB"][0]) for t in range(1, 33)), key=lambda p: (p.rating, -p.id))
        finish_out = [0] * 32
        finish_out[(best_qb.team % 32)] = 2                          # the best quarterback's team misses the play-offs
        oracle_out = awards_oracle(league, wins, finish_out, games)
        no_filter = [list(r) for r in oracle_out]
        no_filter[0] = [league.season, "mvp", best_qb.id, best_qb.name, "QB", best_qb.team]
        out.append(("selftest AW1", oracle_out[0][2] != best_qb.id and bool(award_problems(league, no_filter, oracle_out, games)),
                    "an mvp of a team out of the play-offs (the best quarterback of all) is found"))
        few = dict(games)
        few[rows[1][2]] = T.FR_AWARD_MIN_GAMES - 1
        out.append(("selftest AW1 games", bool(award_problems(league, rows, rows, few)), "an award to a player of too few games is found"))
        STATE["seen_awards"].add(league.season)
        out.append(("selftest AW1 twice", bool(award_problems(league, rows, rows, games)), "a season's awards given twice are found"))
        STATE["seen_awards"].clear()
        weighted = [list(r) for r in rows]
        roy_rows = [r for r in weighted if r[1] == "roy"]
        out.append(("selftest AW1 roy holds", all(league.players[r[2]].seasons == 0 for r in roy_rows), "the rookie is in his first season"))
        veteran = next(p for p in (league.player_at(t, D.PLACES_OF["WR"][0]) for t in range(1, 33)) if p.seasons > 0)
        old_roy = [list(r) for r in weighted]
        for r in old_roy:
            if r[1] == "roy":
                r[2:6] = [veteran.id, veteran.name, veteran.pos, veteran.team]
        out.append(("selftest AW1 roy", any(r[1] == "roy" for r in old_roy) and bool(award_problems(league, old_roy, oracle, games)),
                    "a rookie award to a veteran is found"))
        # HF1
        league.season = 12
        stars = [league.player_at(t, D.PLACES_OF["WR"][0]) for t in range(1, 6)]
        for k, p in enumerate(stars):
            p.status, p.left, p.place, p.peak, p.seasons = "retired", 3, -1, 90 + k, 12
            league.rosters[p.team - 1][league.rosters[p.team - 1].index(p.id)] = 0
        want_class = hall_oracle(league, [], [])
        got = [p.id for p in H.hall_class(league)]
        out.append(("selftest HF1 holds", not hall_problems(league, got, want_class), "the rule's class passes"))
        out.append(("selftest HF1", bool(hall_problems(league, list(reversed(got)), want_class)), "a class out of order is found"))
        out.append(("selftest HF1 size", bool(hall_problems(league, [p.id for p in stars], want_class)), "a class over FR_HOF_CLASS is found"))
        out.append(("selftest HF1 member", bool(members_problems(league, [[league.player_at(9, 0).id, 2]])), "an active player in the hall is found"))
        # WL1
        league.season = 1
        table = INJ.lineup(league, 7, 3, False, hurt_before=3)
        want_c = expected_oracle(table)
        league.usage = {"season": 1, "games": {}, "carries": {str(k): v for k, v in want_c.items()}}
        out.append(("selftest WL1 holds", not carries_problems(league, want_c, "x"), "the expected carries pass"))
        out.append(("selftest WL1", bool(carries_problems(league, {k: v + 1 for k, v in want_c.items()}, "x")), "a carry too many is found"))
        out.append(("selftest WL1 hit", bool(hit_problems(league, [next(iter(want_c))], set())), "a workload hit of a light back is found"))
        out.append(("selftest WL1 hit holds", not hit_problems(league, [7], {7}), "a heavy back's hit passes"))
        # the rule of the carry weights written again agrees with the program's
        out.append(("selftest WL1 weights holds", not weight_problems(W.carry_weight), "the carry weights agree"))
        out.append(("selftest WL1 weights", bool(weight_problems(lambda r: 4)), "flat carry weights are found"))
        out.append(("selftest WL2 holds", not game_carries_problems(1, 3, {7: 20}, {7: 20}), "a game's carries equal to its rushes pass"))
        out.append(("selftest WL2", bool(game_carries_problems(1, 3, {7: 30}, {7: 20})), "a carry too many in a game is found"))
        out.append(("selftest WL2 missing", bool(game_carries_problems(1, 3, {}, {7: 10})), "a rush not counted is found"))
    finally:
        STATE.clear()
        STATE.update(saved)
    return out
