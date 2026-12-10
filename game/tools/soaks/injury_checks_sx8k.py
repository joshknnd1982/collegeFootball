"""The injuries' checks of the 20-season simulation (written for the NFL game's Franchise, kept for College Football; NFL_EXTRA_FEATURES INJ-6, NFL_FRANCHISE_DESIGN 17 SX.8k, D-071).

`watch()` wraps the injury rules every caller uses (the program's weekly preparation, a game's injuries, the fast run): `injuries.injure` (every injury,
from the week's draws and from a game), `end_of_season`, `after_games`, `lineup`, `effective_sums` and `trades.execute`. The checks keep THEIR OWN record of
every injury (a mirror built from the calls of `injure`: the player, the week of the game, the games he misses; B-X67), never the program's table, and
work out the statuses again from it:

  IJ1 the rate: the new injuries of a team in a regular season (an injury of a player who was fit for the next week) lie in the NFL's band FR_INJ_TARGET
      (31.3 to 38.0, the league's own injury reports of 2018 and 2019 scaled to the 34 places), the mean over every run-season and every season's mean
  IJ2 no team starved: after every week's draws no team has more than FR_INJ_TEAM_MAX players hurt for the next week, and the program's table of the
      injured is the mirror's (the same players with the same return)
  IJ3 an injured player's rating never counts: no lineup has a player who is out (by the mirror) or hurt in the game in progress, and no place is
      played above the rating of its own player or replacement level (an injury raises a team's strength only when a player under replacement level is hurt)
  IJ4 a healed player returns: every fit player plays his own place with his own rating
  IJ5 with nobody hurt the computer's games have the season's sums exactly
  IJ6 a hurt player is never traded
  IJ7 the computer teams follow the staff's rule: a questionable player plays below his rating, a doubtful one rests
  IJ8 (the whole-program run) with the staff setting OFF no doubtful or questionable player of the player's team is in his game's lineup unless he said so
      (`played_hurt_problems`, from the game's lineup and the record, not from the program's decisions)

    selftest() -> [(name, ok, text)]: every check fed a broken case must fail, every good case must pass.
"""
import statistics

STATE = {"mirror": {}, "found": [], "new": {}, "games": {}, "lineups": 0, "trades": 0, "suspend": False}
DONE = {}


def fresh():
    STATE.update(mirror={}, found=[], new={}, games={}, lineups=0, trades=0, suspend=False)


def _T():
    from cfb.extras import tuning as T
    return T


def mirror_status(back, week):
    """The status worked out again: the games still to miss when he rests from `week` on; the play-offs have only out."""
    from cfb.extras.franchise import data as D
    left = back - week
    if left <= 0:
        return "healthy"
    if week > D.REGULAR_WEEKS or left >= 3:
        return "out"
    return "doubtful" if left == 2 else "questionable"


def note_injury(league, pid, games, week):
    """The mirror of one call of `injure`: a NEW injury when he was fit for the game of `week` (a player who played hurt and is hurt worse is the
    same injury, as the league's injury reports count it: the review of SX.8k), else the later return of the two."""
    back = week + 1 + games
    old = STATE["mirror"].get(pid)
    if old is None or old <= week:
        team = league.players[pid].team
        key = (league.season, team)
        STATE["new"][key] = STATE["new"].get(key, 0) + 1
    STATE["mirror"][pid] = back if old is None or back > old else old


def hurt_for(league, team, week):
    return [pid for pid, back in STATE["mirror"].items() if back > week and pid in league.players and league.players[pid].team == team
            and league.players[pid].status == "active"]


def table_problems(league, week):
    """IJ2: the program's table (back of each injured player) is the mirror's for the players still hurt at `week`; no team over the limit."""
    out = []
    mine = {pid: back for pid, back in STATE["mirror"].items() if back > week}
    theirs = {row[0]: row[3] for row in league.injuries["hurt"] if row[3] > week}
    if mine != theirs:
        diff = sorted(set(mine.items()) ^ set(theirs.items()))[:3]
        out.append(("IJ2", "season %d week %d: the table of the injured is not the record of the injuries: %s" % (league.season, week, diff)))
    T = _T()
    for team in range(1, 33):
        count = len(hurt_for(league, team, week))
        if count > T.FR_INJ_TEAM_MAX:
            out.append(("IJ2", "season %d week %d: team %d has %d players hurt" % (league.season, week, team, count)))
    return out


def lineup_problems(league, team, week, staff, out, table):
    """IJ3, IJ4, IJ7 for one lineup."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import data as D
    found = []
    ids = [entry[0] for entry in table]
    for pid in set(i for i in ids if isinstance(i, int)):
        back = STATE["mirror"].get(pid)
        if pid in out or (back is not None and mirror_status(back, week) == "out"):
            found.append(("IJ3", "season %d week %d: team %d plays player %d, who is out" % (league.season, week, team, pid)))
    for index in range(D.PLACE_COUNT):
        player = league.player_at(team, index)
        back = STATE["mirror"].get(player.id)
        state = "healthy" if back is None else mirror_status(back, week)
        from cfb.extras.franchise import injuries as I
        if table[index][2] > max(player.rating, I.stand_in_rating(player.pos)):
            found.append(("IJ3", "season %d week %d: team %d's place %d is played above its player's rating and replacement level (%d against %d)" % (
                league.season, week, team, index, table[index][2], player.rating)))
        if player.id in out:
            continue
        if state == "healthy" and table[index][:1] + table[index][2:] != (player.id, player.rating):
            found.append(("IJ4", "season %d week %d: team %d's fit player %d does not play his place %d as himself" % (league.season, week, team, player.id, index)))
        if team != league.team and state == "questionable" and table[index] != (player.id, player.name, max(D.RATING_MIN, player.rating - T.FR_INJ_HURT_PENALTY[state])):
            found.append(("IJ7", "season %d week %d: team %d's questionable player %d does not play below his rating" % (league.season, week, team, player.id)))
        if team != league.team and state == "doubtful" and player.id in ids:
            found.append(("IJ7", "season %d week %d: team %d's doubtful player %d plays" % (league.season, week, team, player.id)))
    return found


def sums_problems(league, week, sums):
    """IJ5: nobody hurt at `week` (by the record), so the computer's games have the season's sums exactly."""
    if not any(back > week for back in STATE["mirror"].values()) and list(sums) != list(league.sums):
        return [("IJ5", "season %d week %d: nobody is hurt and the computer's games have other sums" % (league.season, week))]
    return []


def trade_problems(league, trade, week):
    """IJ6: neither player of a trade is hurt (by the record)."""
    out = []
    for pid in (trade.give_a, trade.give_b):
        back = STATE["mirror"].get(pid)
        if back is not None and back > week:
            out.append(("IJ6", "season %d week %d: player %d is traded while he is hurt" % (league.season, week, pid)))
    return out


def played_hurt_problems(league, team, week, identities, said_play=frozenset()):
    """IJ8: the doubtful and questionable players (by the record) of the player's team who are in his game's lineup, other than those he said play."""
    out = []
    for pid in set(i for i in identities if isinstance(i, int)):
        back = STATE["mirror"].get(pid)
        if back is not None and mirror_status(back, week) in ("doubtful", "questionable") and pid not in said_play:
            out.append(("IJ8", "season %d week %d: player %d of the player's team plays hurt and nobody said so" % (league.season, week, pid)))
    return out


def watch():
    from cfb.extras.franchise import injuries as I
    from cfb.extras.franchise import trades as TR
    if getattr(I, "_sx8k_watched", False):
        return
    real_injure, real_end, real_after, real_lineup, real_sums, real_execute = I.injure, I.end_of_season, I.after_games, I.lineup, I.effective_sums, TR.execute

    def injure(league, pid, kind, games, offset, week):
        if not STATE["suspend"]:
            note_injury(league, pid, games, week)
        return real_injure(league, pid, kind, games, offset, week)

    def end_of_season(league):
        real_end(league)
        if not STATE["suspend"]:
            STATE["mirror"] = {}

    def after_games(league, week, rnd, surnames, played=()):
        done = real_after(league, week, rnd, surnames, played)
        if not STATE["suspend"] and 1 <= week:
            STATE["found"] += table_problems(league, week + 1)
        return done

    def lineup(league, team, week, staff, out=frozenset(), extra_stand_ins=(), make=None, hurt_before=None):
        table = real_lineup(league, team, week, staff, out, extra_stand_ins, make, hurt_before)
        if not STATE["suspend"] and hurt_before is None:        # (a lineup that leaves this week's game's injuries out is the computer games': IJ5)
            STATE["lineups"] += 1
            STATE["found"] += lineup_problems(league, team, week, staff, out, table)
        return table

    def effective_sums(league, week):
        sums = real_sums(league, week)
        if not STATE["suspend"]:
            STATE["found"] += sums_problems(league, week, sums)
        return sums

    def execute(league, trade, week_no, kind):
        if not STATE["suspend"]:
            STATE["trades"] += 1
            STATE["found"] += trade_problems(league, trade, week_no)
        return real_execute(league, trade, week_no, kind)

    I.injure, I.end_of_season, I.after_games, I.lineup, I.effective_sums, TR.execute = injure, end_of_season, after_games, lineup, effective_sums, execute
    I._sx8k_watched = True


def take_found():
    found, STATE["found"] = STATE["found"], []
    return found


def season_rate(league_season):
    """The new injuries of each team in the season (the mirror's count), 32 numbers."""
    return [STATE["new"].get((league_season, team), 0) for team in range(1, 33)]


def rate_verdict(per_run_season):
    """IJ1 over the runs: `per_run_season` is a list of runs, each a list of seasons, each the 32 teams' counts."""
    T = _T()
    low, high = T.FR_INJ_TARGET
    pooled = statistics.mean(c for run in per_run_season for season in run for c in season)
    seasons = len(per_run_season[0]) if per_run_season else 0
    season_means = [statistics.mean(c for run in per_run_season for c in run[s]) for s in range(seasons)]
    ok = low <= pooled <= high and all(low <= m <= high for m in season_means)
    text = "new injuries a team-season %.2f over %d team-seasons (the NFL's %.1f to %.1f scaled to 34 places); each season's mean %.2f to %.2f; a team-season %d to %d" % (
        pooled, sum(len(season) for run in per_run_season for season in run), low, high, min(season_means), max(season_means),
        min(c for run in per_run_season for season in run for c in season), max(c for run in per_run_season for season in run for c in season))
    return ok, text


def selftest():
    """Every check fed a broken case must fail, every good case must pass (a check that cannot fail proves nothing)."""
    import random
    from drrig import SURNAMES
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise import injuries as I
    from cfb.extras.franchise.league import new_league
    from cfb.game.rnd import GameRandom
    out = []
    STATE["suspend"] = True
    try:
        league = new_league(GameRandom(random.Random(5)), SURNAMES, "Kim", 0, "20260101-000000")
        league.team = 0
        fresh()
        STATE["suspend"] = True
        rb = league.player_at(1, D.PLACES_OF["RB"][0])
        note_injury(league, rb.id, 4, 2)
        I.injure(league, rb.id, "IJA", 4, 0, 2)
        out.append(("selftest IJ2 holds", not table_problems(league, 3), "the table and the record agree"))
        league.injuries["hurt"][0][3] += 1
        out.append(("selftest IJ2 table", bool(table_problems(league, 3)), "a return the record does not have is found"))
        league.injuries["hurt"][0][3] -= 1
        STATE["mirror"][999999] = 9                               # a player the league does not hold: ignored by the count, found by the table
        out.append(("selftest IJ2 missing", bool(table_problems(league, 3)), "an injury the program forgot is found"))
        del STATE["mirror"][999999]
        others = [p for p in league.active_of(2) if p.pos not in ("QB", "K", "P")][:13]
        for p in others:
            STATE["mirror"][p.id] = 9
        out.append(("selftest IJ2 limit", any("players hurt" in t for _c, t in table_problems(league, 3)), "13 hurt on one team is found"))
        for p in others:
            del STATE["mirror"][p.id]
        table = I.lineup(league, 1, 3, staff=False)
        out.append(("selftest IJ3 IJ4 hold", not lineup_problems(league, 1, 3, False, frozenset(), table), "the real lineup passes"))
        bad = list(table)
        bad[rb.place] = (rb.id, rb.name, rb.rating)               # the out player plays his place
        out.append(("selftest IJ3", any(c == "IJ3" for c, _t in lineup_problems(league, 1, 3, False, frozenset(), bad)), "an out player in the lineup is found"))
        fit = league.player_at(1, D.PLACES_OF["WR"][0])
        bad = list(table)
        bad[fit.place] = (fit.id, fit.name, fit.rating - 1)
        out.append(("selftest IJ4", any(c == "IJ4" for c, _t in lineup_problems(league, 1, 3, False, frozenset(), bad)), "a fit player below his rating is found"))
        out.append(("selftest IJ3 game", any(c == "IJ3" for c, _t in lineup_problems(league, 1, 3, False, frozenset({fit.id}), table)),
                    "a player hurt in the game who still plays is found"))
        q = league.player_at(3, D.PLACES_OF["RB"][1])
        note_injury(league, q.id, 1, 2)
        I.injure(league, q.id, "IJA", 1, 0, 2)                    # questionable at 3
        good = I.lineup(league, 3, 3, staff=False)
        bad = list(good)
        bad[q.place] = (q.id, q.name, q.rating)
        out.append(("selftest IJ7", any(c == "IJ7" for c, _t in lineup_problems(league, 3, 3, False, frozenset(), bad)) and
                    not lineup_problems(league, 3, 3, False, frozenset(), good), "a questionable player at his full rating is found; the real lineup passes"))
        d = league.player_at(4, D.PLACES_OF["RB"][1])
        note_injury(league, d.id, 2, 2)
        I.injure(league, d.id, "IJA", 2, 0, 2)                    # doubtful at 3
        bad = list(I.lineup(league, 4, 3, staff=False))
        bad[d.place] = (d.id, d.name, d.rating - 6)
        out.append(("selftest IJ7 doubtful", any(c == "IJ7" for c, _t in lineup_problems(league, 4, 3, False, frozenset(), bad)), "a doubtful player who plays is found"))
        STATE["new"] = {(1, team): 34 for team in range(1, 33)}
        out.append(("selftest IJ1 holds", rate_verdict([[season_rate(1)]])[0], "34 a team passes"))
        STATE["new"] = {(1, team): 20 for team in range(1, 33)}
        out.append(("selftest IJ1", not rate_verdict([[season_rate(1)]])[0], "20 a team is under the NFL's band"))
        STATE["new"] = {}
        before = dict(STATE["new"])
        note_injury(league, rb.id, 6, 3)                          # already hurt for week 4: a later return, not a new injury
        out.append(("selftest IJ1 count", STATE["new"] == before and STATE["mirror"][rb.id] == 10, "an injury of a player hurt anyway is not new and keeps the later return"))
        from cfb.extras.franchise import trades as TR
        healthy_a, healthy_b = league.player_at(9, D.PLACES_OF["WR"][0]), league.player_at(10, D.PLACES_OF["WR"][0])
        out.append(("selftest IJ6", bool(trade_problems(league, TR.Trade(1, 2, rb.id, healthy_b.id), 3))
                    and not trade_problems(league, TR.Trade(9, 10, healthy_a.id, healthy_b.id), 3), "a hurt player in a trade is found; two fit players pass"))
        saved = dict(STATE["mirror"])
        STATE["mirror"] = {}
        out.append(("selftest IJ5", bool(sums_problems(league, 3, [s + 1 for s in league.sums])) and not sums_problems(league, 3, list(league.sums)),
                    "nobody hurt and other sums is found; the season's sums pass"))
        STATE["mirror"] = saved
        out.append(("selftest IJ8", bool(played_hurt_problems(league, 3, 3, [q.id])) and not played_hurt_problems(league, 3, 3, [q.id], {q.id})
                    and not played_hurt_problems(league, 1, 3, [fit.id]), "a questionable player in the lineup nobody played is found; one the player said play, and a fit one, pass"))
        bad = list(I.lineup(league, 1, 3, staff=False))
        bad[rb.place] = (bad[rb.place][0], bad[rb.place][1], rb.rating + 5)
        out.append(("selftest IJ3 never higher", any("above its player's rating" in t for _c, t in lineup_problems(league, 1, 3, False, frozenset(), bad)),
                    "a place played above its own player's rating is found"))
        STATE["new"] = {}
        note_injury(league, q.id, 3, 3)                           # questionable at 3, played and hurt worse: the same injury
        out.append(("selftest IJ1 worse", STATE["new"] == {}, "a player who played hurt and is hurt worse is not a new injury"))
        STATE["new"] = {(1, team): 39 for team in range(1, 33)}
        out.append(("selftest IJ1 high", not rate_verdict([[season_rate(1)]])[0], "39 a team is over the NFL's band"))
        STATE["new"] = {}
        out.append(("selftest statuses", [mirror_status(6, w) for w in (3, 4, 5, 6)] == ["out", "doubtful", "questionable", "healthy"]
                    and mirror_status(18, 17) == "out", "the statuses worked out again"))
    finally:
        STATE["suspend"] = False
        fresh()
    return out


def lines(stats):
    """What the injuries did over all the leagues (information; the checks are IJ1 to IJ7)."""
    if not stats:
        return []
    keys = [k for k in stats[0] if isinstance(stats[0][k], (int, float))]
    total = {k: sum(s[k] for s in stats) for k in keys}
    return ["injuries: %d lineups checked, %d trades checked against the record of the injured" % (total.get("lineups", 0), total.get("trades", 0))]
