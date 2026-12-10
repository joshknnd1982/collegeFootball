r"""The full run of the core's 20-season simulation (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 16 SX.8f): the WHOLE PROGRAM on the rig of
`game\tests\frrig.py`, the player's games played by the real engine with both sides by the computer. Called by simulate_franchise_sx8f.py.

What runs for real: the season engine (pog, finplay17, the Super Bowl), the weekly preparation, news and to-do list, the stages 1 to 6 of the
offseason with the draft and the roster cut asking their questions, the store with its writes of league.sav, the H14 and H15 hooks and the
league's rosters and ratings handed to the game. What stands in: the rig's keys (the key Enter at every question: the staff's list in the draft) with the staff
setting ON (nx_fr_auto, since SX.8i): the player's team is handled by the staff in the expiring contracts, in free agency and in the cut by the very rules the other 31 teams
use (the asked flows are tested in test_fr_resign_flow.py and test_fr_market_flow.py) and the player's game, which is a whole game of `nflrig.SimEngine` (both sides by the computer,
the N. F. L. rules, FranchiseModifiers on the league's ratings) in place of the one a person plays.

SX.8j: the computer teams' trades are made in the weekly preparation (the real `trades.week`) and checked as they are made (TR1 to TR8, the wrappers of
simulate_franchise_sx8f.py); an offer to the player's team is accepted by the staff in the runs of even seeds (the setting ON) and answered "later" by the rig in the
others, so that it is declined at the kick-off (TR9: with the setting OFF nothing is traded for the player).
SX.8k: the injuries are drawn in the weekly preparation (the real `injuries.after_games`) and in the player's games by the real engine (the game's injuries, Game.game_injuries,
as the program hands them), checked by work\injury_checks_sx8k.py (IJ1 to IJ7); with the staff setting OFF the rig answers an injury's question "later", so that the player
rests at the kick-off (IJ8: nothing decided for him), with it ON the staff plays a questionable player.
SX.8l: the staff (stage 1's verdict, stage 9, the goals at stage 6) is checked by game/tools/soaks/staff_checks_sx8l.py (JB1 to JB6); the player plays his team's playbooks
(the F9 settings "team" on offense and defense, so the game plan item comes every regular week), and every played game's playbooks and every game plan are the
coordinators' (JB8); with the staff setting OFF the rig keeps the coordinators at the stage's question, and they change only when one is hired away (JB9).
After every stage: I10 (league.sav loads equal to the league in memory; and, in some seasons, a write cut at every step leaves a usable file).
After stage 2: I1. After stages 5 and 6: I3, I4, I5 (and the league record's own whole-file check on every save, strict). After stage 4: I7
(the draft replayed by the staff alone gives the picks the menu made). At the end of a run: I9 (the history, one champion a season, the
coach's wins and losses against the games played). I12 by running the first seed twice.
"""
import hashlib
import os
import pathlib
import statistics
import tempfile
import time


PEER_RANKS = 3            # the teams of the same strength: within this many places of the player's team in the order of the exact strengths
PLAYED_VS_COMPUTER = 0.8  # C-F2 in the whole program: the player's team's wins a season within this many of its peers' (5 points of win share: 0.8 of 16)
VARIANT_SEASONS = (1, 8, 15)   # I7: the drafts of these seasons are made again from the league at the start of stage 4 in the other ways
CUT_STEPS = 6             # the cut-write scenarios of a stage end (see crash_scenarios)


class Cut(Exception):
    """A write that stops where a crash would."""


class Recorder:
    def __init__(self):
        self.rows = []                    # one dict per season, as the fast run makes them
        self.games = []                   # (gtp, own score, opponent score) of every game of the player
        self.extra = []                   # (code, text) of I7, I9 and I10: the problems the full run alone checks
        self.pre_draft = None
        self.digest = []
        self.crash_checks = 0
        self.crash_expected = 0
        self.roundtrips = 0
        self.replays = 0
        self.variants = 0                 # drafts made again in another way (item 7, item 8, the told settings)
        self.swapped = 0                  # games played with the player's roster as side 2
        self.stage_times = {}

    def add_problem(self, code, text):
        self.extra.append((code, text))


def run_full(S, seeds, seasons):
    import logging
    logging.disable(logging.CRITICAL)                # the healing of a torn file logs its traceback: expected in the cut-write scenarios
    t0 = time.time()
    S._setup()
    S.watch_retirements()
    S.watch_contracts()
    S.watch_resign()
    S.watch_market()
    S.watch_trades()
    import injury_checks_sx8k as IC
    IC.watch()
    import staff_checks_sx8l as SC
    SC.watch()
    import later_checks_sx8m as LC                   # SX.8m: the market's later items (CM1 to CM3, UD1 to UD3, CF1, CF2)
    LC.watch()
    import people_checks_sx8n as PC                  # SX.8n: the people's later items (MO1 to MO3, GG1, HO1, HO2, TD1, TD2)
    PC.watch()
    import game_checks_sx8o as GC                    # SX.8o: the game's later items (AW1, AW2, HF1, WL1, WL2)
    GC.watch()
    S.TRADES.update(S.TRADES_ZERO, found=[], by_position={}, by_week={})
    S.RESIGN.update(found=[], expiring=0, signed=0, gone=0, gone_rating=0, gone_worth=0, stars=0, tags=0)
    S.MARKET.update(S.MARKET_ZERO, found=[], signed_by_round=list(S.MARKET_ZERO["signed_by_round"]))
    verdicts = S.Verdicts()
    runs, recorders = [], []
    for seed in range(1, seeds + 1):
        t1 = time.time()
        rec = full_one(S, seed, seasons)
        recorders.append(rec)
        runs.append(rec.rows)
        print("seed %d: %d seasons, %.0f seconds" % (seed, len(rec.rows), time.time() - t1), flush=True)
    S.judge_seasons(runs, seasons, verdicts, "full", True)
    nine = [t for run in runs for row in run for code, t in row["problems"] if code == "FA9"]
    off_runs = [rec for rec in recorders if not rec.staff]
    on_signed = sum(getattr(rec, "staff_signings", 0) for rec in recorders if rec.staff)
    verdicts.add("FA9", not nine and bool(off_runs) and on_signed > 0,
                 "with the staff setting OFF (%d of the %d runs) nobody joined the player's team in the market in any of its offseasons (%d problems%s); with the setting ON "
                 "(the other runs) the staff signed %d players for it" % (len(off_runs), len(recorders), len(nine), ": " + "; ".join(nine[:2]) if nine else "", on_signed))
    nine_tr = [t for run in runs for row in run for code, t in row["problems"] if code == "TR9"]
    off_offers = sum(rec.offers for rec in recorders if not rec.staff)
    on_trades = sum(rec.staff_trades for rec in recorders if rec.staff)
    verdicts.add("TR9", not nine_tr and off_offers > 0 and on_trades > 0,
                 "with the staff setting OFF %d offers came to the player's team and none was traded for him (%d problems%s); with the setting ON the staff accepted %d "
                 "trades for it" % (off_offers, len(nine_tr), ": " + "; ".join(nine_tr[:2]) if nine_tr else "", on_trades))
    eight = [t for run in runs for row in run for code, t in row["problems"] if code == "IJ8"]
    off_hurt = sum(rec.hurt_asked for rec in recorders if not rec.staff)
    on_played = sum(rec.hurt_played for rec in recorders if rec.staff)
    in_game = sum(rec.game_hurt for rec in recorders)
    verdicts.add("IJ8", not eight and off_hurt > 0 and on_played > 0 and in_game > 0,
                 "with the staff setting OFF %d questions about a hurt player were answered later and none of them played hurt (%d problems%s); with the setting ON the staff "
                 "played %d questionable players; %d players were hurt in the player's games by the real engine" % (
                     off_hurt, len(eight), ": " + "; ".join(eight[:2]) if eight else "", on_played, in_game))
    import staff_checks_sx8l as SC
    eight_jb = [t for run in runs for row in run for code, t in row["problems"] if code == "JB8"]
    games, plans = sum(rec.jb_games for rec in recorders), sum(rec.jb_plans for rec in recorders)
    adapt, own = sum(rec.jb_adapt for rec in recorders), sum(rec.jb_own for rec in recorders)
    verdicts.add("JB8", not eight_jb and games > 0 and plans > 0 and adapt > 0 and own > 0,
                 "%d played games had the coordinators' playbooks and %d game plans were the coordinators' (%d sides by a coordinator who reads the opponent, "
                 "%d by one who keeps his own style; %d problems%s)" % (games, plans, adapt, own, len(eight_jb), ": " + "; ".join(eight_jb[:2]) if eight_jb else ""))
    nine_jb = [t for run in runs for row in run for code, t in row["problems"] if code == "JB9"]
    kept = sum(rec.kept_asked for rec in recorders if not rec.staff)
    verdicts.add("JB9", not nine_jb and kept > 0,
                 "with the staff setting OFF the player was asked about his coordinators %d times, the rig kept them, and none changed but by a hire away (%d problems%s); "
                 "the player was fired %d times and took a job of another team" % (kept, len(nine_jb), ": " + "; ".join(nine_jb[:2]) if nine_jb else "",
                                                                                    sum(rec.moves for rec in recorders)))
    nine_ho = [t for run in runs for row in run for code, t in row["problems"] if code == "HO9"]
    asked = sum(rec.holdouts_asked for rec in recorders if not rec.staff)
    by_staff = sum(rec.holdouts_by_staff for rec in recorders if rec.staff)
    verdicts.add("HO9", not nine_ho and asked > 0 and by_staff > 0,
                 "with the staff setting OFF the player was asked about each of his %d holdouts and nothing was decided for him (%d problems%s); with it ON the staff "
                 "decided %d" % (asked, len(nine_ho), ": " + "; ".join(nine_ho[:2]) if nine_ho else "", by_staff))
    checked_sums = sum(rec.sums_checked for rec in recorders)
    verdicts.add("MO3 program", checked_sums > 0, "the program's computer games read the week's sums with the morale (people.week_sums) %d times, each checked" % checked_sums)
    nine_td = [t for run in runs for row in run for code, t in row["problems"] if code == "TD9"]
    demand_items = sum(rec.demands_asked for rec in recorders if not rec.staff)
    verdicts.add("TD9", not nine_td and not nine_tr and demand_items > 0,
                 "with the staff setting OFF %d questions about a player who asked to be traded were answered later and he was never traded (TR9 holds; %d problems%s); "
                 "with it ON the staff made %d such trades" % (demand_items, len(nine_td), ": " + "; ".join(nine_td[:2]) if nine_td else "",
                                                               sum(rec.demand_trades for rec in recorders if rec.staff)))
    two = [t for run in runs for row in run for code, t in row["problems"] if code == "WL2"]
    counts = [getattr(rec, "game_counts", {}) for rec in recorders]
    checked_games = sum(c.get("checked_games", 0) for c in counts)
    weighted = sum(c.get("weighted_draws", 0) for c in counts)
    moved = sum(c.get("moved_returns", 0) for c in counts)
    verdicts.add("WL2", not two and checked_games > 0 and weighted > 0 and moved > 0,
                 "%d played games' carries were their backs' rushes as the checks saw them (%d problems%s); the program's games drew %d carriers by unequal weights "
                 "and moved %d kick-off returns by the returner's rating (the checked calls are more than 0, B-X91)" % (
                     checked_games, len(two), ": " + "; ".join(two[:2]) if two else "", weighted, moved))
    import game_checks_sx8o as GC
    lines_game = GC.summary(counts)
    function_problems = S.retirement_function_check()
    verdicts.add("I2", not function_problems, "the function: %s (the leagues' table is the fast run's: the full run's retirements are the same "
                 "code)" % (function_problems[:2] or "holds"))
    # I7, I9, I10 are recorded by the hooks
    seven = [p for rec in recorders for p in rec.extra if p[0] == "I7"]
    wanted_variants = seeds * sum(1 for season in VARIANT_SEASONS if season <= seasons) * len(DRAFT_VARIANTS)
    verdicts.add("I7", not seven and all(rec.replays == seasons for rec in recorders) and sum(rec.variants for rec in recorders) == wanted_variants,
                 "%d drafts replayed by the staff alone (%d expected); %d drafts made again from the saved league through the menu in other "
                 "ways (the staff's pick, the staff's other picks, the picks told: only yours, every pick; %d expected) and compared with the "
                 "league the first item gives; %d differences%s" % (
                     sum(rec.replays for rec in recorders), seeds * seasons, sum(rec.variants for rec in recorders), wanted_variants, len(seven),
                     ": " + "; ".join(t for _, t in seven[:3]) if seven else ""))
    nine = [p for rec in recorders for p in rec.extra if p[0] == "I9"]
    verdicts.add("I9 history", not nine, "%d problems: %s" % (len(nine), "; ".join(t for _, t in nine[:3]) or "the history has every season, one champion and one runner-up each, "
                 "and the coach's wins and losses equal the games the player's team played"))
    ten = [p for rec in recorders for p in rec.extra if p[0] == "I10"]
    checks, expected = sum(rec.crash_checks for rec in recorders), sum(rec.crash_expected for rec in recorders)
    verdicts.add("I10 files", not ten and checks == expected and expected > 0,
                 "%d stage ends loaded equal to the league in memory; %d of %d cut-write scenarios (the real save cut at each of its steps) "
                 "left a usable file; %d problems%s" % (sum(rec.roundtrips for rec in recorders), checks, expected,
                                                         len(ten), ": " + "; ".join(t for _, t in ten[:3]) if ten else ""))
    # I12: the first seed again
    again = full_one(S, 1, seasons)
    same = again.digest == recorders[0].digest and len(again.digest) == seasons
    verdicts.add("I12", same, "seed 1 played again: %d of %d stage-6 digests equal (the league and the player's games' scores after every offseason)" % (
        sum(a == b for a, b in zip(again.digest, recorders[0].digest)), seasons))
    # C-F2 in the whole program: the games the player plays are the same league as the results he hears about
    own_rows = [row for rec in recorders for row in rec.rows if "own_wins" in row]
    differences = [row["own_wins"] - row["peer_wins"] for row in own_rows]
    mean_difference = statistics.mean(differences)
    error = statistics.pstdev(differences) / len(differences) ** 0.5
    verdicts.add("C-F2 whole program", abs(mean_difference) <= PLAYED_VS_COMPUTER,
                 "the player's team won %.2f regular-season games a season, its peers (the teams within %d places of it in strength, the computer's "
                 "games) %.2f: a difference of %+.2f wins (standard error %.2f, %d team-seasons; allowed %.1f); its mean rank %.1f of 32" % (
                     statistics.mean(row["own_wins"] for row in own_rows), PEER_RANKS, statistics.mean(row["peer_wins"] for row in own_rows),
                     mean_difference, error, len(own_rows), PLAYED_VS_COMPUTER, statistics.mean(row["own_rank"] for row in own_rows)))
    design_lines = S.design_part(runs, seasons, True, verdicts)            # SX.8p: the design's own bands, beside the restated ones
    lines = ["Full run: %d seeds x %d seasons through the whole program (the real engine plays the player's games, both sides by the computer; "
             "the staff setting ON in the runs of even seeds (the staff handles the player's team in the contracts, the market and the cut) and OFF in the others (the rig's first "
             "answer; the market's round ends without an offer); the first answer in the draft)" % (seeds, seasons)]
    lines += ["bands: win sd %.1f..%.1f (pooled and per run), mean rating %.0f..%.0f, mean age %.0f..%.0f, sd of the strengths %.1f..%.1f, group means "
              "%.0f..%.0f, strength %d..%d, streak at most %d" % (S.BAND_WIN + S.BAND_RATING + S.BAND_AGE + S.BAND_SD + S.BAND_GROUP
                                                                  + S.BAND_STRENGTH + (S.STREAK_MAX,))]
    lines += verdicts.lines
    lines.append("failed: %s" % (", ".join(verdicts.failed) or "none"))
    lines += design_lines
    lines += S.season_table(runs, seasons)
    played = [g for rec in recorders for g in rec.games]
    lines.append("the player's games: %d, mean points a game %.1f for and %.1f against; the player's team won %.1f percent" % (
        len(played), statistics.mean(g[1] for g in played), statistics.mean(g[2] for g in played),
        100.0 * sum(g[1] > g[2] for g in played) / len(played)))
    wins = [sum(1 for g in rec.games if g[0] <= 16 and g[1] > g[2]) / max(1, seasons) for rec in recorders]
    lines.append("the player's team's regular-season wins a season, by run: %s" % ", ".join("%.1f" % w for w in wins))
    lines.append("the cap rule of the roster cut: %d of %d team-offseasons were over the cap after the cut and the fill and released %d players for it" % (
        S.CAPFIX["teams"], S.CAPFIX["offseasons"], S.CAPFIX["players"]))
    lines += S.resign_lines([{k: v for k, v in S.RESIGN.items() if k != "found"}], seeds * seasons)
    lines += S.market_lines([{k: (list(v) if isinstance(v, list) else v) for k, v in S.MARKET.items() if k != "found"}], seeds * seasons, [])
    lines += S.trade_lines([{k: v for k, v in S.TRADES.items() if k != "found"}], seeds * seasons)
    own = {}
    for rec in recorders:
        for key, value in getattr(rec, "own_goals", {}).items():
            own[key] = own.get(key, 0) + value
    lines.append("the player's team's game goals (its games are the engine's): %s" % ", ".join(
        "%s %d met %.3f" % (kind, own.get(kind, 0), own.get("met_" + kind, 0) / max(1, own.get(kind, 0))) for kind in ("margin", "win", "close")))
    lines += lines_game
    lines.append("(%.0f seconds)" % (time.time() - t0))
    return lines, verdicts


def full_one(S, seed, seasons):
    from frrig import COACH_AND_TEAM, DOWN, ENTER, WANT_FRANCHISE, enter_until, franchise_rig, run_until
    from nflrig import SimEngine
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise import offseason
    from cfb.extras.nfl_rules import rules_from_settings
    rec = Recorder()
    rec.seed = seed
    rec.staff = False
    rec.offers = rec.staff_trades = 0
    rec.hurt_asked = rec.hurt_played = rec.game_hurt = 0
    rec.ij8 = []
    import injury_checks_sx8k as IC
    IC.fresh()                                                    # the injuries' own record is this league's (B-X59)
    import staff_checks_sx8l as SC
    SC.fresh()                                                    # and the staff's (SX.8l)
    import later_checks_sx8m as LC
    LC.fresh()                                                    # and the market's later items' (SX.8m)
    import people_checks_sx8n as PC
    PC.fresh()                                                    # and the people's (SX.8n)
    import game_checks_sx8o as GC
    GC.fresh()                                                    # and the game's later items' (SX.8o)
    rec.holdouts_asked = rec.holdouts_by_staff = rec.demands_asked = rec.demand_trades = 0
    demand_question = [False]
    demand_seen = [-1]                                            # the index in rig.said of the last demand question handled
    rec.kept_asked = rec.moves = rec.jb_games = rec.jb_plans = rec.jb_adapt = rec.jb_own = 0
    offers_at_start = S.TRADES["offers_made"]
    S.TRADE_RUN.update(records=None, made_this_week={}, seen=S.fresh_seen(), suspend=False)     # the wrappers' record is this league's: the runs share the process (B-X59)
    S.DEAD["expected"] = None
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="full_sx8f_"))

    def done():
        store = rig.fstore
        return store is not None and store.league is not None and store.league.stage == "season" and store.league.season == seasons + 1

    from cfb.extras import nx_texts as X
    accept_item, decline_item = " 1. %s " % X.text("NXX-A01").strip(), " 2. %s " % X.text("NXX-A02").strip()
    hurt_items = tuple(" %d. %s " % (n, X.text(i).strip()) for n in (1, 2) for i in ("NXI-A01", "NXI-A02"))      # SX.8k: play him, rest him
    replace_texts = {X.text(i).strip() for i in ("NXV-A03", "NXV-A04", "NXV-A05", "NXV-A07")}     # SX.8l: the coordinators' question
    keep_texts = {X.text(i).strip() for i in ("NXV-A02", "NXV-A06")}

    def item_text(line):
        parts = line.strip().split(". ", 1)
        return parts[1] if len(parts) == 2 and parts[0].isdigit() else None
    plain = enter_until(done, limit=2_000_000)

    later_item = X.text("NXD-A01").strip()

    def policy(keys):
        """Enter at every wait; with the staff setting OFF an offer of a trade is answered "later" (Down, Down, Enter), so that it is declined at the kick-off;
        SX.8n: so is a trade demand of the player's team (Down to "later", then Enter)."""
        key = plain(keys)
        if key == ENTER and not rec.staff and rig.said:
            last = rig.said[-1][0]
            if demand_seen[0] >= len(rig.said):
                demand_seen[0] = -1                               # the rig's speech is emptied after every game (play_game below)
            start = max(0, len(rig.said) - 4)                     # the question's situation was said just before its first item
            for index in range(len(rig.said) - 1, start - 1, -1):
                if " asks to be traded. offers from " in rig.said[index][0] and index > demand_seen[0]:
                    demand_seen[0] = index
                    demand_question[0] = True
                    rec.demands_asked += 1
                    break
            if demand_question[0]:
                if item_text(last) == later_item:
                    demand_question[0] = False
                    return ENTER
                if item_text(last) is not None:
                    return DOWN
        if key == ENTER and not rec.staff and rig.said and rig.said[-1][0] in (accept_item, decline_item):
            return DOWN
        if key == ENTER and not rec.staff and rig.said and rig.said[-1][0] in hurt_items:
            rec.hurt_asked += rig.said[-1][0].startswith(" 1. ")       # the first answer is said first: one question
            return DOWN                                               # IJ8: later (the next answers, then "later" itself: Down, Down, Enter)
        if key == ENTER and not rec.staff and rig.said and item_text(rig.said[-1][0]) in replace_texts:
            return DOWN                                               # JB9: the rig keeps the coordinators (Down to "keep them" or "keep him")
        if key == ENTER and not rec.staff and rig.said and item_text(rig.said[-1][0]) in keep_texts:
            rec.kept_asked += 1
        return key
    rig = franchise_rig(tmp, WANT_FRANCHISE + COACH_AND_TEAM, seed=seed, policy=policy)
    rec.rig = rig
    game = rig.game
    rec.staff = seed % 2 == 0                                # SX.8i: in the runs of an even seed the staff handles the player's team in stage 7, the market and the cut (the very
    game.options.settings.game.nx_fr_auto = rec.staff        # rules of the other 31 teams); in the others the setting is OFF and the rig answers the questions (FA9: nothing is decided for him)
    game.options.settings.game.nx_offense_playbook = game.options.settings.game.nx_defense_playbook = "team"     # SX.8l: his coordinators' playbooks, the game plan item
    game.apply_rules_setting()

    def play_game(rules=None, own_names=None, saved=None, quarterback_names=None, save_sink=None, roster_sink=None, opponent_names=None,
                  game_injuries=None, **ignored):
        gtp = game.season.gtp
        # The stand-in is not symmetric: at equal rosters side 1 scores 16.5 points a game against 20.0 and wins 40 percent of 300 games
        # (work\probe_sides_sx8f.py; the stand-in's side 1 is the player's side, played by mirrored simple rules). So in the regular
        # weeks with an even number the player's team plays as side 2 and the scores are turned back; the play-off weeks cannot be turned
        # (the Super Bowl presentation is the engine's, it reads side 1 as the player's team).
        swap = gtp <= 16 and gtp % 2 == 0 and own_names is not None and opponent_names is not None
        players_roster, others_roster = own_names, opponent_names
        if swap:
            own_names, opponent_names = opponent_names, own_names
            given = quarterback_names
            if game_injuries is not None:
                game_injuries.swap_sides()                  # SX.8k: the game's injuries know the sides (its quarterbacks are in side order)
            else:
                quarterback_names = (lambda state: tuple(reversed(given(state)))) if given is not None else None
        rules = (rules or rules_from_settings(game.options.settings.game, auto_sides=(1, 2))).for_game()
        engine = SimEngine(game, rules, own_names=own_names, saved=saved, quarterback_names=quarterback_names, save_sink=save_sink,
                           roster_sink=roster_sink, opponent_names=opponent_names)
        game.play_engine = engine
        game.game_injuries = game_injuries                  # as Game.play_game hands it to the engine (SX.8k)
        try:
            result = engine.run()
        finally:
            game.play_engine = None
            game.game_injuries = None
        if game_injuries is not None:
            league = rig.fstore.league
            rec.game_hurt += len(game_injuries.record["hurt"]) if game_injuries.state is not None else 0
            import injury_checks_sx8k as IC
            side = 1 if game_injuries.teams[0] == league.team else 2
            if game_injuries.state is not None and not rec.staff:     # IJ8: the rig answered later: none of his hurt players is in his lineup
                rec.ij8 += IC.played_hurt_problems(league, league.team, gtp, game_injuries.identity[side])
            if game_injuries.state is not None and rec.staff:
                rec.hurt_played += len(IC.played_hurt_problems(league, league.team, gtp, game_injuries.identity[side]))
        if swap:
            rec.swapped += 1
            sides = engine.s.rosters                 # the orientation: side 2 is the player's roster, side 1 the opponent's
            if game_injuries is not None:            # SX.8k: a player hurt in the game is replaced in the game's rosters: the sides are the game's teams
                wrong = game_injuries.teams[1] != rig.fstore.league.team
            else:
                wrong = sides[2].names() != players_roster.names() or sides[1].names() != others_roster.names()
            if wrong:
                rec.add_problem("I9", "week %d: the turned game did not play the player's roster as side 2" % gtp)
        if swap and result.scores is not None:
            result.scores = (result.scores[1], result.scores[0])
        if result.scores is not None:
            game.m414 = result.scores
            rec.games.append((gtp, result.scores[0], result.scores[1]))
        rig.sounds.stop_crowds()
        rig.sapi.said.clear()                        # what the rig keeps of the speech and the sounds is not needed: free it
        rig.nvda.said.clear()
        rig.slot_log.clear()
        return result

    game.play_game = play_game
    real = dict(offseason.RUNNERS)
    rec.real_runners = real

    def wrap(number):
        def wrapped(p, n, m, short):
            league = p.store.league
            if number == D.STAGE_REVIEW:
                row = S.snapshot_numbers(league)
                row.update({"season": league.season, "problems": [], "win_sd": 0.0})
                rec.rows.append(row)
                for code, text in S.state_problems(league):               # the league as the season is played
                    row["problems"].append((code, text))
            if number == D.STAGE_FREE_AGENCY:
                rec.own_before = {pid for pid, pl in league.players.items() if pl.status == "active" and pl.team == league.team}
            if number == D.STAGE_DEVELOPMENT:
                rec.said_mark = len(rec.rig.said)                 # HO9 counts the holdout questions of this stage
            if number == D.STAGE_DRAFT:
                from cfb.extras.franchise.league import LeagueRecord
                rec.pre_draft_text = league.to_json()
                rec.pre_draft = LeagueRecord.from_json(rec.pre_draft_text)
            started = time.time()
            try:
                return real[number](p, n, m, short)
            finally:
                rec.stage_times[number] = rec.stage_times.get(number, 0.0) + time.time() - started
                after_stage(S, rec, p, number, seasons)
        return wrapped

    for number in real:
        offseason.RUNNERS[number] = wrap(number)
    try:
        run_until(rig)
    finally:
        offseason.RUNNERS.update(real)
    league = rig.fstore.league
    import people_checks_sx8n as PC
    rec.sums_checked = PC.STATE["sums_checked"]
    import game_checks_sx8o as GC
    rec.game_counts = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v) for k, v in GC.STATE["counts"].items()}
    rec.own_goals = dict(PC.STATE["counts"].get("own", {}))
    rec.offers = S.TRADES["offers_made"] - offers_at_start
    rec.rows[-1]["after"] = S.snapshot_numbers(league)             # the league after the last offseason is judged too
    finish(S, rec, league, seasons)
    return rec


def after_stage(S, rec, p, number, seasons):
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise import draft as DR
    from cfb.extras.franchise.league import LeagueRecord
    league = p.store.league
    row = rec.rows[-1]
    for code, text in S.take_trades_found():                       # SX.8j: the season's trades (TR1 to TR5, TR7, TR8) and the draft's owners (TR6)
        row["problems"].append((code, "season %d: %s" % (row["season"], text)))
    import injury_checks_sx8k as IC
    for code, text in IC.take_found():                             # SX.8k: the season's injuries (IJ2 to IJ7)
        row["problems"].append((code, text))
    import staff_checks_sx8l as SC
    for code, text in SC.take_found():                             # SX.8l: the staff (JB1 to JB5, JB8)
        row["problems"].append((code, text))
    import later_checks_sx8m as LC
    for code, text in LC.take_found():                             # SX.8m: the camp, the undrafted, the compensatory picks
        row["problems"].append((code, text))
    import people_checks_sx8n as PC
    for code, text in PC.take_found():                             # SX.8n: the morale, the goals, the holdouts, the trade demands
        row["problems"].append((code, text))
    import game_checks_sx8o as GC
    for code, text in GC.take_found():                             # SX.8o: the games, the carries, the awards, the hall
        row["problems"].append((code, text))
    if number == D.STAGE_DEVELOPMENT:                              # HO9: with the setting off his holdouts are asked; with it on the staff decides them
        own = [r for r in league.people["holdouts"] if r[1] == league.team and r[2] == league.season]
        mark = getattr(rec, "said_mark", 0)
        prompts = sum(1 for line in rec.rig.said[mark if mark <= len(rec.rig.said) else 0:] if " holds out at camp. " in line[0])
        if rec.staff:
            rec.holdouts_by_staff += sum(1 for r in own if r[3] != 0)
            if prompts:
                row["problems"].append(("HO9", "season %d: a holdout asked with the staff setting on" % row["season"]))
        else:
            rec.holdouts_asked += len(own)
            if prompts < len(own) or any(r[3] == 0 for r in own):
                row["problems"].append(("HO9", "season %d: %d holdouts of the player's team, %d asked" % (row["season"], len(own), prompts)))
    rec.jb_games, rec.jb_plans, rec.jb_adapt, rec.jb_own = SC.STATE["games"], SC.STATE["plans"], SC.STATE["adapt"], SC.STATE["own"]
    if number == D.STAGE_STAFF:
        row["fired"] = SC.season_fired(row["season"])
        moved = SC.STATE.get("player_team") not in (None, league.team)
        rec.moves += moved
        if not rec.staff and not moved and SC.STATE["player_before"] is not None:
            row["problems"] += SC.kept_problems(league, SC.STATE["player_before"], SC.STATE["lost"])
    files = p.store.files
    text = files.data.get(D.LEAGUE_FILE)
    if text is None:
        rec.add_problem("I10", "season %d stage %d: no league.sav" % (league.season, number))
    else:
        try:
            loaded = LeagueRecord.from_json(text.decode("utf-8"))
            if loaded.to_json() != league.to_json():
                rec.add_problem("I10", "season %d stage %d: league.sav differs from the league in memory" % (league.season, number))
            rec.roundtrips += 1
        except Exception as exc:                                    # noqa: BLE001
            rec.add_problem("I10", "season %d stage %d: league.sav does not load: %s" % (league.season, number, exc))
        if (row["season"] - 1) % 5 == 0 or row["season"] == seasons:
            crash_scenarios(rec, files, row["season"], number)
    if number == D.STAGE_REVIEW:
        row["inj_rate"] = IC.season_rate(row["season"])           # IJ1: the season's injuries (the offseason began: the record was cleared, the counts stay)
        row["problems"] += getattr(rec, "ij8", [])
        rec.ij8 = []
        own = [r for r in league.trades["log"] if league.team in (r[1], r[2])]
        if not rec.staff and own:                                  # TR9: with the setting off the rig answered every offer "later": nothing is traded for him
            row["problems"].append(("TR9", "season %d: %d trades of the player's team with the staff setting off" % (row["season"], len(own))))
        if rec.staff:
            rec.staff_trades += len(own)
            rec.demand_trades += sum(1 for r in own if r[7] == 3 and r[1] == league.team)
        own_trades = [r for r in PC.STATE["own_demand_trades"] if r[0] == row["season"]]     # the checks' own record of the demand trades of his team
        if not rec.staff and own_trades:                           # TD9: with the setting off a demand of his is never traded
            row["problems"].append(("TD9", "season %d: %d demand trades of the player's team with the staff setting off" % (row["season"], len(own_trades))))
        entry = league.history[-1]
        row["win_sd"] = statistics.pstdev(entry["wins"])
        row["wins"] = entry["wins"]
        order = sorted(range(D.TEAMS), key=lambda t: (-row["sums"][t], t))          # the exact strengths the season was played with
        own = league.team - 1
        rank = order.index(own)
        peers = [t for t in order[max(0, rank - PEER_RANKS):rank + PEER_RANKS + 1] if t != own]
        tied = entry.get("ties") or [0] * len(entry["wins"])        # SX.12: a tie is half a win (the rankings' rule)
        row.update({"own_rank": rank + 1, "own_wins": entry["wins"][own] + tied[own] / 2,
                    "peer_wins": statistics.mean(entry["wins"][t] + tied[t] / 2 for t in peers)})
    elif number == D.STAGE_AGING:
        for code, text in S.retirement_problems():
            row["problems"].append((code, "season %d: %s" % (row["season"], text)))
    elif number == D.STAGE_DRAFT:
        import later_checks_sx8m as LC
        LC.STATE["suspend"] = True                           # SX.8m: the replays and the drafts made again are not this league's (its record of the undrafted)
        import people_checks_sx8n as PC
        PC.STATE["suspend"] = True                           # SX.8n: and not its people's (a draft made again runs on into stages 5 and 6)
        import game_checks_sx8o as GC
        GC.STATE["suspend"] = True                           # SX.8o: and not its counts' (stage 6 ends them)
        try:
            replay_draft(rec, row["season"], league)
        finally:
            LC.STATE["suspend"] = False
            PC.STATE["suspend"] = False
            GC.STATE["suspend"] = False
        if row["season"] in VARIANT_SEASONS:
            # the drafts made again run whole programs in this process, with their own releases and years that turn: they must not
            # add to the dead money this league is expected to hold (CP3), so the expectation is put back as it was
            kept = None if S.DEAD["expected"] is None else list(S.DEAD["expected"])
            S.TRADE_RUN["suspend"] = True                    # the drafts made again are not this league's: the wrappers' record of its trades is not theirs
            LC.STATE["suspend"] = True
            PC.STATE["suspend"] = True
            GC.STATE["suspend"] = True
            try:
                draft_variants(rec, row["season"], rec.pre_draft_text, rec.seed)
            finally:
                S.DEAD["expected"] = kept
                S.TRADE_RUN["suspend"] = False                 # (S is the module the wrappers live in: the script runs as __main__)
                LC.STATE["suspend"] = False
                PC.STATE["suspend"] = False
                GC.STATE["suspend"] = False
    elif number == D.STAGE_CONTRACTS:
        for code, text in S.resign_problems(league) + S.take_resign_found():
            row["problems"].append((code, "season %d: %s" % (row["season"], text)))
    elif number == D.STAGE_FREE_AGENCY:
        for code, text in S.take_market_found():
            row["problems"].append((code, "season %d: %s" % (row["season"], text)))
        own_now = {pid for pid, pl in league.players.items() if pl.status == "active" and pl.team == league.team}
        if not rec.staff and own_now - rec.own_before:         # FA9: with the setting off nothing is signed for the player: he placed no offer
            row["problems"].append(("FA9", "season %d: %d players joined the player's team in the market with the staff setting off" % (
                row["season"], len(own_now - rec.own_before))))
        if rec.staff:
            rec.staff_signings = getattr(rec, "staff_signings", 0) + len(own_now - rec.own_before)
    elif number in (D.STAGE_CUT, D.STAGE_NEW_SEASON):
        for code, text in S.state_problems(league):
            row["problems"].append((code, "after stage %d: %s" % (number, text)))
        if number == D.STAGE_NEW_SEASON:
            body = league.to_json().replace(league.league_id, "")                # the league's ID is the time it was made
            rec.digest.append(hashlib.sha256((body + repr(rec.games)).encode("utf-8")).hexdigest()[:16])


def replay_draft(rec, season, post):
    """I7: the draft the menu made equals the staff's picks made by `best_for` alone from the same league and the same class."""
    from cfb.extras.franchise import draft as DR
    pre = rec.pre_draft
    data = post.draft
    if data is None:
        rec.extra.append(("I7", "season %d: no draft record after stage 4" % season))
        return
    pre.draft = {"class": data["class"], "order": data["order"], "picks": [], "staff_all": 0, "owners": data["owners"], "comp": data["comp"],
                 "undrafted": []}                                         # SX.8m: the compensatory picks the draft was made with; the undrafted replayed below
    if data["owners"] != DR.owners_of(pre, data["order"]):                  # SX.8j: the owners are the pick table of the league before the draft
        rec.add_problem("TR6", "season %d: the draft's owners are not the traded picks of the season" % season)
    pre.trades["picks"] = []
    pre.pick_no = 1
    draft = DR.Draft(pre)
    while not draft.done:
        _, _, team = draft.next_slot()
        draft.make_pick(team, draft.best_for(team))
    replayed = [(row[0], row[1]) for row in pre.draft["picks"]]
    actual = [(row[0], row[1]) for row in data["picks"]]
    from cfb.extras.franchise import undrafted as UD
    UD.run(draft)                                                         # SX.8m: the undrafted market by the staff's rule for every team (the rig's Enter)
    if sorted((r[0], r[1]) for r in pre.draft["undrafted"]) != sorted((r[0], r[1]) for r in data["undrafted"]):
        rec.add_problem("I7", "season %d: the undrafted signings differ from the staff's rule made alone" % season)
    rec.replays += 1
    if replayed != actual:
        first = next(i for i, (a, b) in enumerate(zip(replayed, actual)) if a != b) if len(replayed) == len(actual) else min(len(replayed), len(actual))
        rec.add_problem("I7", "season %d: the staff alone picks differently from pick %d on" % (season, first + 1))


def crash_scenarios(rec, files, season, number):
    """I10: league.sav was just written over the previous one; cut that write at each of its steps and open the folder as the next start does."""
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise.files import MemoryFiles, TMP
    from cfb.extras.franchise.league import LeagueRecord
    from cfb.extras.franchise.store import FranchiseStore
    rec.crash_expected += CUT_STEPS
    new, old = files.data.get(D.LEAGUE_FILE), files.data.get(D.PREVIOUS_FILE)
    if new is None or old is None:
        rec.add_problem("I10", "season %d stage %d: no previous file to cut a write against" % (season, number))
        return
    new_json = LeagueRecord.from_json(new.decode("utf-8")).to_json()
    old_json = LeagueRecord.from_json(old.decode("utf-8")).to_json()

    class CuttingFiles(MemoryFiles):
        """The folder of a crash: `step` says where the real save is stopped. 0 before anything is written; 1 with half the new text in the
        temporary file; 2 with the whole temporary file, nothing copied; 3 with the old file copied to the previous one, nothing renamed; 4 not
        cut; 5 not cut, but the renamed file is torn (a disk that does not rename whole)."""

        def __init__(self, step):
            super().__init__()
            self.step = step

        def write_tmp(self, name, data):
            if self.step == 0:
                raise Cut()
            if self.step == 1:
                self.data[name + TMP] = data[:len(data) // 2]
                raise Cut()
            ok = super().write_tmp(name, data)
            if self.step == 2:
                raise Cut()
            return ok

        def copy(self, source, target):
            ok = super().copy(source, target)
            if self.step == 3:
                raise Cut()
            return ok

        def commit(self, name):
            ok = super().commit(name)
            if self.step == 5:
                self.data[name] = self.data[name][:len(self.data[name]) // 2]
            return ok

    for step in range(CUT_STEPS):
        folder = CuttingFiles(step)
        folder.data[D.LEAGUE_FILE] = old
        writer = FranchiseStore(folder, None)               # the real save, writing the new league over the old file
        writer.league = LeagueRecord.from_json(new.decode("utf-8"))
        writer.strict = True
        try:
            writer.save()
        except Cut:
            pass
        after = MemoryFiles()
        after.data.update(folder.data)
        reopened = FranchiseStore(after, None)              # the next start
        reopened.open(True)
        rec.crash_checks += 1
        got = reopened.league.to_json() if reopened.league is not None else None
        expected = new_json if step == 4 else old_json
        if got != expected:
            rec.add_problem("I10", "season %d stage %d: the real save cut at step %d: the folder opened %s" % (
                season, number, step, "to nothing" if got is None else "to the other file" if got in (old_json, new_json) else
                "to a league that is neither the old one nor the new one"))


DRAFT_VARIANTS = {"the staff's pick for you (item 7)": (["7", 13], "first"),
                  "the staff makes your other picks (item 8)": (["8", 13], "first"),
                  "picks told: only yours": ([13], "mine"), "picks told: every pick": ([13], "all")}


def league_after_draft(text, seed, keys, told, tmp):
    """The saved league at the start of stage 4 played on through the program (stages 4 and 5) with these keys and this setting, from a
    fresh random source with this seed: the league as it stands when stage 6 is next."""
    import itertools
    from frrig import franchise_rig, run_until
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise.files import MemoryFiles
    from cfb.game.keys import GameQuit
    files = MemoryFiles()
    files.data[D.LEAGUE_FILE] = text.encode("utf-8")
    cycle = itertools.cycle(keys)

    def policy(_keys):
        store = rig.fstore
        if store is not None and store.league is not None and store.league.stage == "offseason" and store.league.stage_no == D.STAGE_NEW_SEASON:
            raise GameQuit()
        return next(cycle)

    rig = franchise_rig(tmp, [], files=files, kind="franchise", policy=policy, seed=seed)
    rig.game.options.settings.game.nx_fr_picks_told = told
    run_until(rig)
    league = rig.fstore.league
    if league.stage_no != D.STAGE_NEW_SEASON:
        return None
    return league.to_json()


def draft_variants(rec, season, text, seed):
    """I7 as the contract states it: from the same saved league and the same seed, the draft made through the menu by the staff's first item,
    by the staff's pick (item 7), by "the staff makes your other picks" (item 8) and with the picks told only yours or every one gives the
    same league."""
    from cfb.extras.franchise import offseason
    base_dir = pathlib.Path(tempfile.mkdtemp(prefix="variants_sx8f_"))
    wrapped = dict(offseason.RUNNERS)
    offseason.RUNNERS.update(rec.real_runners)             # the program run inside this one is not recorded again
    try:
        baseline = league_after_draft(text, seed, [13], "first", base_dir / "base")
        if baseline is None:
            rec.add_problem("I7", "season %d: the baseline draft did not reach stage 6" % season)
            return
        for number, (name, (keys, told)) in enumerate(DRAFT_VARIANTS.items()):
            got = league_after_draft(text, seed, keys, told, base_dir / str(number))
            rec.variants += 1
            if got != baseline:
                rec.add_problem("I7", "season %d: %s gives another league than the first item" % (season, name))
    finally:
        offseason.RUNNERS.update(wrapped)


def finish(S, rec, league, seasons):
    """I9 at the end of a run."""
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise import history
    if len(league.history) != seasons:
        rec.extra.append(("I9", "the history has %d seasons, %d were played" % (len(league.history), seasons)))
        return
    for entry in league.history:
        champions = [t for t in range(D.TEAMS) if entry["finish"][t] == D.FINISH_CHAMPION]
        runners = [t for t in range(D.TEAMS) if entry["finish"][t] == D.FINISH_SUPER_BOWL]
        if len(champions) != 1 or len(runners) != 1 or entry["champion"] != champions[0] + 1 or entry["runner_up"] != runners[0] + 1:
            rec.extra.append(("I9", "season %d: champions %s, runners-up %s, entry says %s and %s" % (
                entry["season"], champions, runners, entry["champion"], entry["runner_up"])))
    career = history.career(league)
    regular = [g for g in rec.games if g[0] <= 16]
    playoff = [g for g in rec.games if g[0] > 16]
    wins = sum(g[1] > g[2] for g in regular)
    losses = sum(g[1] < g[2] for g in regular)
    ties = sum(g[1] == g[2] for g in regular)              # SX.12: the 2026 overtime's ties (Rule 16, 16-1-3 (d))
    if (career.wins, career.losses, career.ties) != (wins, losses, ties) or wins + losses + ties != 16 * seasons:
        rec.extra.append(("I9", "the coach's record is %d, %d and %d ties, the games played %d, %d and %d (of %d)" % (
            career.wins, career.losses, career.ties, wins, losses, ties, 16 * seasons)))
    rec.ties = ties
    pw = sum(g[1] > g[2] for g in playoff)
    pl = sum(g[1] < g[2] for g in playoff)
    if (career.playoff_wins, career.playoff_losses) != (pw, pl):
        rec.extra.append(("I9", "the coach's play-off record is %d and %d, the games played %d and %d" % (
            career.playoff_wins, career.playoff_losses, pw, pl)))
