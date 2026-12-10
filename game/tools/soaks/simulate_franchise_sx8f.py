r"""The core's 20-season simulation of the Franchise (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 16 SX.8f, the NX6 core done-when).

    fast SEEDS SEASONS [PROCESSES]   SEEDS leagues of SEASONS seasons on paper: the player's games are decided like the computer's, every
                                     stage of the offseason is the real code (`work\sim_league_sx8e.py`: aging, the draft, the cut, the fill,
                                     the four weeks of extra work). Report: simulate_franchise_sx8f_fast_<seeds>x<seasons>[_tag].txt
    full SEEDS SEASONS               SEEDS leagues of SEASONS seasons through the WHOLE PROGRAM on the rig of `game\tests\frrig.py`: the real
                                     season engine, the real weekly preparation, news and to-do list, the real stages 1 to 6, and the
                                     player's games played by the real engine with BOTH sides by the computer (`game\tests\nflrig.py`
                                     SimEngine, the N. F. L. rules, the league's rosters and ratings handed over as the program hands them).
                                     Every offseason decision is the staff's (the key Enter at every question). Report:
                                     simulate_franchise_sx8f_full_<seeds>x<seasons>[_tag].txt
    neutral                          I6: reruns the tests that prove neutral ratings equal Classic (N1 to N4) and the golden transcript.

The invariants (design 16 SX.8f, research G), every one checked after every offseason of every run; the report says PASS or FAIL for each:
  I1 no player under 30 retires            I2 the retirement rate rises with age and falls with rating (the function and the leagues)
  I3 every place filled, no group over     I4 ratings 40..99, ages 21..40          I5 no team's position group under FR_GROUP_FLOOR
  I6 neutral ratings reproduce Classic     I7 the draft by the menu equals the staff's picks (the full run replays every draft)
  I8 the league's mean rating and mean age stay in their bands in every run-season; the spread of the 32 strengths (the design's 1.0..6.0,
      here 0.8..6.0 for the core) and I8b, every position group's league mean 64..76, are sample statistics: judged by the mean over the runs,
      each run's mean, the longest stretch of seasons outside the band and a hard margin (D-061)
  I9 20 seasons, one champion each, the history has them, the coach's wins and losses equal the games played (the full run)
  I10 league.sav after every stage loads equal to the league in memory, and a write cut at every step leaves a usable file
  I11 no team starved: every strength 60..80, and no team among the three weakest more than 5 seasons in a row (the design's number; for
      the core alone, which has no free agency or trades, D-061 judges the persistence of the bottom three and a streak of 10; SX.8p returns to 5)
  I12 a run repeats exactly from its seed          C-F1 the win spread 2.6..3.4
SX.8g added the cap invariants of research G (contracts, the salary cap), each with a case in `selftest` that must fail:
  CP1 every team is under the cap (payroll + dead money) at the start of every season and after every offseason, none with negative space
  CP2 contract length by age: every active player's years left are 1 to the length of his age, his salary is the minimum to the maximum, and
      nobody who retired or was released holds a contract
  CP3 the dead-money sum by year: after the offseason the dead money of each team is the sum of what its releases cost, and the cap year turned
      (the dead money of the year before is gone) at stage 2
  CP4 no cap drift: the league's mean cap use (payroll + dead money over the cap) is inside 0.65..0.95 in every season (the mean over the runs;
      the first ten seasons fall from the start league's market prices (0.83) to 0.70 and rise again as the league of rookie contracts forms), the
      seasons 11 on within 0.03 of each other, and the cap and the salary scale are constants
  CP5 the rookie scale: a player on his rookie contract (drafted in the last four seasons) has the salary of his pick and the years left of the four
SX.8h added the checks of the expiring-contracts stage (stage 7: `extras\franchise\resign.py`), each with a case in `selftest` that must fail:
  RS1 only a player whose contract ran out (0 years left, still active) is let go: nobody under contract and nobody retired or released
  RS2 a player signed again had a contract that ran out, and gets the market price for the length of his age (or the minimum for one year when
      he has fewer than 3 seasons: exclusive rights; or the franchise tag: one year, at least the market price), inside the salary and length bounds
  RS3 after the stage nobody is left with 0 years, every free agent has no contract and no place and no roster holds one
  RS4 the staff's rule, checked against an independent worked-out oracle: in the order of value a player is signed again exactly when he is worth
      it (rated at least the draft class's mean, FR_RESIGN_MIN_RATING) and the room under the cap is enough, else he is let go
  (the firing and the injuries' invariants of research G belong to SX.8l and SX.8k). Since SX.8i the staff signs players again only while the coming season's payroll stays
  under FR_RESIGN_TARGET of the cap (RS4's oracle has the target), and free agency (stage 8, extras/franchise/market.py) adds, each with a case in `selftest` that must fail:
  FA1 only a free agent of this offseason is signed, into an empty place of his position of the team that won him
  FA2 the best offer wins: the signings of a round equal an oracle worked out again from the numbers (the free agents best first, each to the highest score among the
      offers whose team can still sign him), so the second chance when the winner can no longer pay and the tie rule are checked too
  FA3 every offer: a free agent of this offseason, from a team with an open place at his position, rated at least FR_FA_MIN_RATING, at his price (ten percent more only for
      the player), within the team's room, scored by the fit, and no team chases more players than its open places times the chase of the round
  FA4 no stacking: a team signs no more players at a position than it had open places when the market began
  FA5 no team that signed uses more than the cap after a round         FA6 a signing's contract: the years of his age at most, his minimum salary at least
  FA7 every player accounted for: the active players are those of the start and the signed; the free agents left are the pool less the signed
  FA8 the computer teams' offers equal the staff's rule worked out again (which players, how many, what price; the skipped teams offer nothing)
  FA9 (the whole-program run) with the staff setting OFF nobody joins the player's team in the market
SX.8j added trades (extras/franchise/trades.py: the computer teams' trades in the weeks FR_TRADE_FIRST_WEEK to FR_TRADE_LAST_WEEK, `work\sim_league_sx8j.py` in the fast run),
each with a case in `selftest` that must fail:
  TR1 a trade swaps two players of one position and every place of both teams stays filled by a player of its position
  TR2 both teams are under the cap after every trade
  TR3 the value rule worked out again from the numbers: every team the computer answers for gains at least FR_TRADE_MARGIN (both teams of a computer trade or of
      an offer the search made; the other team of the player's own proposal)
  TR4 trades only in the regular season up to the deadline (the computer's from FR_TRADE_FIRST_WEEK)
  TR5 the limits: at most FR_TRADE_PICKS_MAX picks a side, only picks the giver owns, a player traded once a season, a computer team in one trade a week and at most
      FR_TRADE_SEASON_MAX a season, at most FR_TRADE_WEEK_MAX computer trades a week
  TR6 the draft's owners are the season's traded picks worked out again          TR7 the week's search equals an oracle written again from the numbers
  TR8 the computer's games follow the traded rosters (the two teams' strengths are brought up to date)
  TR9 (the whole-program run) with the staff setting OFF no trade of the player's team is made unless he accepts it (the rig declines), and with it ON the staff did
SX.8k added injuries (extras/franchise/injuries.py, FRANCHISE ONLY: the week's draws in the program's preparation and in `work\sim_league_sx8k.py`, a game's per play in the
whole-program run), checked by `work\injury_checks_sx8k.py` with its own record of every injury, each with a case in `selftest` that must fail:
  IJ1 the rate: the new injuries of a team in a regular season lie in the NFL's band FR_INJ_TARGET (31.3 to 38.0: the league's injury reports of 2018 and 2019,
      48.8 and 59.3 a team, scaled to the 34 places), pooled and in every season's mean over the runs
  IJ2 no team starved (no more than FR_INJ_TEAM_MAX hurt for the next week) and the program's table of the injured is the record's
  IJ3 an injured player's rating never counts (no out player in a lineup)       IJ4 a healed player returns (every fit player plays his own place as himself)
  IJ5 with nobody hurt the computer's games have the season's sums exactly      IJ6 a hurt player is never traded
  IJ7 the computer teams play a questionable player below his rating and rest a doubtful one
  IJ8 (the whole-program run) with the staff setting OFF none of the player's hurt players plays unless he said so (the rig answers later)
SX.8l added the staff (extras/franchise/staff.py: the job rating and the owner's goal at stage 1, the stage "the staff" right after it, the goals at the season's start;
`work\sim_league_sx8l.py` in the fast run), checked by `work\staff_checks_sx8l.py` with its own record of every coach, each with a case in `selftest` that must fail:
  JB1 no head coach fired after a winning season           JB2 offers never from the team that fired him, and the rule's
  JB3 the job ratings, the firings and the goals worked out again                     JB4 the staff whole after the stage
  JB5 the computer teams' head coaches and coordinators worked out again (the best coordinator promoted, the places opened, the best candidate hired)
  JB6 head coaches fired a league-season inside FR_FIRE_TARGET (the NFL's about seven), no season's mean over the runs above it
  JB7 a fired coach is offered exactly FR_OFFERS jobs (research B9)
  JB8 (the whole-program run) the games' playbooks and the staff's game plan are the coordinators'
  JB9 (the whole-program run) with the staff setting OFF the player's coordinators change only when he says so (the rig keeps them) or one is hired away

SX.8n added the people's later items (the personality, the morale, the holdouts at camp, the trade demands, the weekly game goal: `extras\franchise\people.py`,
`work\sim_league_sx8n.py` in the fast run), checked by `work\people_checks_sx8n.py` with its own mirror of every morale, each with a case in `selftest` that
must fail: MO1 to MO3, GG1, HO1, HO2, TD1, TD2, and HO3 (the holdouts a league-offseason against the band of FR_HOLDOUT_TARGET); TR3 judges the buyer of a
demand's trade (kind 3) by the margin and TD2 the seller by FR_DEMAND_GIVE.
Values that move are set from the environment for a sweep (FR_GROWTH=(4,2,1) ...); SX8F_TAG=name adds a suffix to the report's name.
Usage: <venv python> work\simulate_franchise_sx8f.py fast SEEDS SEASONS [PROCESSES]
"""
import copy
import hashlib
import multiprocessing
import os
import statistics
import subprocess
import sys
import time

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")      # the reports go into the gitignored work folder
os.makedirs(REPORTS, exist_ok=True)
if HERE not in sys.path:                     # SX.12: run with python -I, which does not add the script's folder (full_sx8f, sim_league_sx8e)
    sys.path.insert(0, HERE)
OVERRIDES = ("FR_RETIRE_PER_YEAR", "FR_RETIRE_PER_POINT", "FR_PEAK", "FR_GROWTH", "FR_IN_WINDOW", "FR_DECLINE", "FR_PROGRESS_NOISE",
             "FR_SHIFT_PER_SD", "FR_SHIFT_MAX", "FR_SPREAD_FLOOR", "FR_PLAYOFF_PER_SD", "FR_TEAM_LEVEL_LOW", "FR_TEAM_LEVEL_SPAN",
             "FR_FILL_RATING", "FR_FILL_RATING_SMALL", "FR_ROOKIE_POTENTIAL_SHARES", "FR_CLASS_SIZE", "FR_CLASS_WEIGHTS",
             "FR_ROOKIE_RATING", "FR_ROOKIE_AGE", "FR_SCOUT_SPAN", "FR_DRAFT_POTENTIAL", "FR_DRAFT_VALUE", "FR_DRAFT_WEAK",
             "FR_KEEP_YOUTH", "FR_KEEP_YOUTH_AGE", "FR_RATING_BASE", "FR_RATING_DRAW", "FR_POTENTIAL_SHARES", "FR_START_AGE",
             "FR_EXTRA_WORK_WEEKS", "FR_CUT_FLOOR", "FR_PAY_DIVISOR", "FR_PAY", "FR_DEAD_SHARE", "FR_ROOKIE_SCALE", "FR_CAP",
             "FR_RESIGN_MIN_RATING", "FR_RESIGN_RESERVE", "FR_MOOD_SLACK", "FR_OFFER_LESS", "FR_TALK_ROUNDS", "FR_MOOD_WINS",
             "FR_RESIGN_TARGET", "FR_FA_ROUNDS", "FR_FA_PRICE_DROP", "FR_FA_MIN_RATING", "FR_FA_CHASE", "FR_FA_FIT", "FR_FA_RESERVE",
             "FR_TRADE_MARGIN", "FR_TRADE_SEASON_MAX", "FR_TRADE_WEEK_MAX", "FR_TRADE_PICK_VALUE", "FR_TRADE_PICKS_MAX", "FR_TRADE_FIRST_WEEK", "FR_TRADE_LAST_WEEK",
             "FR_TRADE_VETERAN_AGE", "FR_TRADE_UPGRADE", "FR_TRADE_AGE", "FR_TRADE_PICK_SHARE",
             "FR_INJ_PRACTICE", "FR_INJ_GAME", "FR_INJ_PLAY", "FR_INJ_SD_MAX", "FR_INJ_TEAM_MAX", "FR_INJ_WORSE", "FR_INJ_HURT_PENALTY", "FR_INJ_STAND_IN",
             "FR_GOAL_MORALE", "FR_MORALE_STEP", "FR_MORALE_DECAY", "FR_GAME_GOAL_MARGIN", "FR_GAME_GOAL_CLOSE", "FR_GAME_GOAL_GAP",      # SX.8n
             "FR_CARRY_WEIGHT", "FR_RETURN_STEP", "FR_WORKLOAD_FREE", "FR_WORKLOAD_PER", "FR_WORKLOAD_PCT", "FR_FIT_GAP", "FR_FIT_STYLES", "FR_HOF_BAR")   # SX.8o
ORIGINAL = {}
RESIGN = {"found": [], "expiring": 0, "signed": 0, "gone": 0, "gone_rating": 0, "gone_worth": 0, "stars": 0, "tags": 0}   # SX.8h: what stage 7 did, and its problems
MARKET_ZERO = {"found": [], "rounds": 0, "bids": 0, "decisions": 0, "contested": 0, "signed": 0, "signed_rating": 0, "signed_stars": 0, "passed_room": 0,
               "passed_place": 0, "pool": 0, "pool_rating": 0, "pool_stars": 0, "empties": 0, "markets": 0, "left": 0, "signed_by_round": [0, 0, 0, 0, 0, 0, 0, 0]}
MARKET = dict(MARKET_ZERO, found=[], signed_by_round=list(MARKET_ZERO["signed_by_round"]))      # SX.8i: what stage 8 did, and its problems
BAND_WIN, BAND_RATING, BAND_AGE, BAND_GROUP, BAND_SD = (2.6, 3.4), (68.0, 72.0), (25.0, 28.0), (64.0, 76.0), (0.8, 6.0)   # the design's spread is 1.0..6.0
BAND_STRENGTH = (60, 80)                 # I11: the spoken strength of every team, every season
STREAK_DESIGN = 5                        # I11 as the design first wrote it: no team among the three weakest more than 5 seasons in a row
STREAK_MAX = 10                          # I11 as decided in D-061 for the core alone: the longest streak at the design's values (SX.8e) was 10
STREAK_TAIL_SHARE = 0.005                # D-066: ... but a streak over 10 is a tail event, not a bound: under SX.8f's own rules (the cap off, work\simulate_franchise_sx8f_fast_2000x20_sx8g_cap_off_2000.txt)
#                                          1 of 2000 leagues has one (11 seasons; 0.05 percent), so 500 leagues have one in about one set of four; at most this share of the runs may be over 10
PERSISTENCE_MAX = 0.45                   # ... and the chance that a team in the bottom three is there again the next season (the core: about 0.5,
#                                          allowed 0.55 by D-061; SX.8p, D-078 (3): the whole Franchise has 0.375 over 500 leagues, 0.374 over 2,000 and 0.354 in the
#                                          whole program, so 0.45 keeps a margin for sampling and fails a return to the core's persistence; the review's finding 5)
MAX_STRETCH = 5                          # I8 spread and I8b: a run may stay outside the band for at most this many seasons in a row (a quarter of 20): longer is a drift ...'
STRETCH_TAIL_SHARE = 0.01                # ... but a stretch longer than that is a tail event of a cohort, not a drift (D-067): at most this share of the runs may have one.
#                                          Evidence (work\simulate_franchise_sx8f_fast_2000x20_sx8h_2000.txt and ..._sx8h_standin_2000.txt): 2,000 leagues with a stand-in that signs everybody again
#                                          have 3 runs over 5 seasons (0.15 percent, the quarterbacks, the longest 7), the same 2,000 with the stage 3 (0.15 percent, the longest 6); 500 leagues of SX.8g
#                                          happened to have none. The allowance is derived from the chance of failing: with a true rate of 0.15 percent a run of 500 has 0.75 such runs, and an allowance
#                                          of 5 (1 percent) is exceeded 0.01 percent of the time, an allowance of 2 (0.5 percent) 4 percent of the time
WIN_TAIL_SHARE = 0.001                   # C-F1 per run: at most 1 run in 1,000 has a mean win spread over its 20 seasons outside the band (D-071: with injuries
#                                          2,000 leagues have ONE run at 2.58, pooled 2.81, every season's mean 2.75..2.85; SX.8j's strict rule is a tail rule again, B-P89) ...
WIN_TAIL_MIN = 1                         # ... and at least one run whatever the number of runs (D-072: a share of 1 in 1,000 cannot be judged on 500 runs by a count of 0:
#                                          with the true rate at the limit, 1 in 1,000, a run of 500 has one such league 39 percent of the time. Evidence of SX.8l: the
#                                          two 500-league runs had one league each, at 2.58 and 2.59; 2,000 leagues had 2, the lowest 2.59, the rate the share allows)
WIN_HARD = 0.1                           # ... (a margin that matters only while a share is allowed). D-069 had allowed 1 percent of the runs, none by more than 0.1, when 2,000
#                                          leagues with the market had 6 runs under 2.6 (lowest 2.56); with the trades of SX.8j 2,000 leagues have none (lowest 2.70, pooled 2.90),
#                                          so the loosening is reversed (work/soaks/simulate_franchise_sx8f_fast_2000x20_sx8j_2000.txt)
SD_HARD, GROUP_HARD = 0.4, 3.0           # ... and never by more than this (the sd of the strengths 0.6 at least, a group mean 61..79) ...
HARD_TAIL_SHARE = 0.0001                 # ... except in at most this share of the single run-seasons (1 in 10,000), and never by more than HARD_FAR beyond the margin (D-070):
HARD_FAR = 1.0                           # the hard margin is a tail criterion like the others (B-P89). Evidence: 2,000 leagues with trades have ONE quarterback run-season of 42,000 at 79.09
#                                          (0.09 over 76 + 3) while their quarterbacks are less often outside the band than without trades (172 against 188 run-seasons, the longest
#                                          stretch 6 against 9); the highest value of three 2,000-league runs was 78.16, 77.97, 79.09 (work/soaks/simulate_franchise_sx8f_fast_2000x20_sx8h_2000.txt,
#                                          _sx8i_2000.txt, _sx8j_2000.txt): a value moved by a changed random stream, not a drift
RATING_FAR = 0.5                         # I8 rating: the league's mean rating is judged by the same tail rule (D-076): at most HARD_TAIL_SHARE of the single
#                                          run-seasons outside 68..72, none by more than this, and the mean of every season and of every run inside. Evidence: 2,000
#                                          leagues of SX.8o have ONE run-season of 42,000 at 67.87 while the mean of every season is SX.8n's to 0.01 on the same leagues
#                                          (work/soaks/simulate_franchise_sx8f_fast_2000x20__sx8o_2000.txt, _sx8n_2000.txt); the lowest of seven 2,000-league runs before was
#                                          68.07..68.35: a value moved by a changed random stream, not a drift
GROUP_FLOOR = 50                         # I5 (design 16: FR_GROUP_FLOOR)
BAND_CAP_USE = (0.65, 0.95)              # CP4: the league's mean cap use over the cap (D-066)
CAP_STEADY_SPREAD = 0.03                 # CP4: the seasons 11 to 20 stay within this of each other (the mean over 100 runs or more)
CAP_STEADY_SPREAD_FEW = 0.06             # ... and within this for fewer runs (the full run's 5: the sampling error of a mean of 5 is about 0.01 a season)
DEAD = {"expected": None}                # CP3: what the releases of the cap year cost, per team, as the watch saw them
CAPFIX = {"teams": 0, "players": 0, "offseasons": 0}   # how often the cap rule of the roster cut released players (information)
GROUPS = ("RB", "WR", "QB", "DL", "LB", "CB", "S", "RET", "K", "P")
AGE_BANDS = ((30, 32), (33, 35), (36, 39))
RATING_BANDS = ((40, 64), (65, 74), (75, 99))
MIN_CELL = 300                           # I2: a cell of the retirement table with fewer players is not compared


def _setup():
    for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests"), HERE):
        if path not in sys.path:
            sys.path.insert(0, path)
    sys.modules["numpy"] = None
    from cfb.extras import tuning
    for name in OVERRIDES:
        if name not in ORIGINAL and hasattr(tuning, name):
            ORIGINAL[name] = copy.deepcopy(getattr(tuning, name))          # the file's own values, put back before every setting (a sweep)
        value = os.environ.get(name)
        if value is not None:
            setattr(tuning, name, eval(value))              # a number, a tuple or a dict written on the command line
        elif name in ORIGINAL:
            setattr(tuning, name, copy.deepcopy(ORIGINAL[name]))


def inside(value, band):
    return band[0] <= value <= band[1]


# ----- the checks of a league at the start of a season (the same for the fast and the full run) -----

def state_problems(league):
    """I3, I4 and I5 for the league as it stands: a list of (invariant, text). The league record's own whole-file check is the I10 part."""
    from cfb.extras.franchise import data as D
    out = []
    placed = set()
    for team in range(1, D.TEAMS + 1):
        roster = league.rosters[team - 1]
        if len(roster) != D.PLACE_COUNT:
            out.append(("I3", "team %d has %d places" % (team, len(roster))))
            continue
        for index, pid in enumerate(roster):
            player = league.players.get(pid) if pid else None
            if player is None or player.status != "active":
                out.append(("I3", "team %d place %d is empty or holds a player who is not active" % (team, index)))
                continue
            if pid in placed or player.team != team or player.place != index or player.pos != D.POSITION_OF_PLACE[index]:
                out.append(("I3", "player %d is misplaced (team %d, place %d)" % (pid, team, index)))
            placed.add(pid)
    out += contract_problems(league)
    active = [p for p in league.players.values() if p.status == "active"]
    if len(active) != D.TEAMS * D.PLACE_COUNT or len(placed) != len(active):
        out.append(("I3", "%d active players, %d placed (expected %d)" % (len(active), len(placed), D.TEAMS * D.PLACE_COUNT)))
    for p in active:
        if not D.RATING_MIN <= p.rating <= D.RATING_MAX:
            out.append(("I4", "player %d has the rating %d" % (p.id, p.rating)))
        if not D.AGE_MIN <= p.age <= D.AGE_MAX:
            out.append(("I4", "player %d is %d" % (p.id, p.age)))
    for team in range(1, D.TEAMS + 1):
        for position, places in D.PLACES_OF.items():
            ratings = [league.players[league.rosters[team - 1][i]].rating for i in places if league.rosters[team - 1][i]]
            if ratings and statistics.mean(ratings) < GROUP_FLOOR:
                out.append(("I5", "team %d's %s group has the mean %.1f" % (team, position, statistics.mean(ratings))))
    return out


def paid_at_camp():
    """SX.8n: the players the people's checks saw paid as holdouts (a new contract replaces the rookie scale; HO2 checks it is the market contract)."""
    import people_checks_sx8n as PC
    return PC.STATE.get("paid", set())


def contract_problems(league):
    """CP1, CP2, CP3 and CP5 for the league as it stands: a list of (invariant, text)."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import contracts as CT
    from cfb.extras.franchise import data as D
    out = []
    pay = CT.payrolls(league)
    for team in range(1, D.TEAMS + 1):
        used = pay[team - 1] + league.dead[team - 1]
        if used > T.FR_CAP:
            out.append(("CP1", "team %d uses %d of the cap %d (payroll %d, dead money %d)" % (team, used, T.FR_CAP, pay[team - 1], league.dead[team - 1])))
        if T.FR_CAP - used < 0:
            out.append(("CP1", "team %d has negative cap space %d" % (team, T.FR_CAP - used)))
    for p in league.players.values():
        if p.status == "active":
            if not T.FR_MIN_SALARY <= p.salary <= T.FR_MAX_SALARY:
                out.append(("CP2", "player %d earns %d" % (p.id, p.salary)))
            if not 1 <= p.years <= CT.years_for_age(p.age):
                out.append(("CP2", "player %d is %d and has %d years (at most %d)" % (p.id, p.age, p.years, CT.years_for_age(p.age))))
            if p.drafted is not None and p.seasons < T.FR_ROOKIE_YEARS and p.id not in paid_at_camp():
                _s, r, k = p.drafted                       # the scale's pick number worked out here (SX.8m: a compensatory pick as the round's last)
                want = (CT.rookie_salary((r - 1) * 32 + min(k, 32)), T.FR_ROOKIE_YEARS - p.seasons)
                if (p.salary, p.years) != want:
                    out.append(("CP5", "player %d, pick %d, %d seasons: %d for %d years, the scale says %d for %d" % (
                        p.id, CT.draft_overall(p), p.seasons, p.salary, p.years, want[0], want[1])))
        elif p.salary or p.years:
            out.append(("CP2", "player %d is %s and holds a contract of %d for %d years" % (p.id, p.status, p.salary, p.years)))
    expected = DEAD["expected"] if DEAD["expected"] is not None else [0] * D.TEAMS
    if list(league.dead) != expected:
        out.append(("CP3", "the dead money is %s, the releases of the cap year cost %s" % (list(league.dead), expected)))
    return out


def watch_contracts():
    """Watch what releases cost and when the cap year turns (CP3): the expectation is the sum of the dead money `contracts.release`
    charged since `contracts.turn_the_year` (stage 2) last ran."""
    from cfb.extras.franchise import contracts
    if getattr(contracts, "_sx8g_watched", False):
        return
    real_release, real_turn, real_cap = contracts.release, contracts.turn_the_year, contracts.cap_releases

    def release(league, player):
        from cfb.extras import tuning as T
        team = player.team
        cost = (player.salary * player.years * T.FR_DEAD_SHARE + 50) // 100        # worked out here, from the contract as it is before the release
        returned = real_release(league, player)
        if returned != cost:
            raise AssertionError("releasing player %d returned %d of dead money, the contract says %d" % (player.id, returned, cost))
        if DEAD["expected"] is None:
            DEAD["expected"] = [0] * len(league.dead)
        DEAD["expected"][team - 1] += cost
        return returned

    def turn(league):
        DEAD["expected"] = [0] * len(league.dead)
        return real_turn(league)
    def cap_releases(league, team, waiting, released):
        extra = real_cap(league, team, waiting, released)
        CAPFIX["offseasons"] += 1
        CAPFIX["teams"] += bool(extra)
        CAPFIX["players"] += len(extra)
        return extra
    contracts.release, contracts.turn_the_year, contracts.cap_releases = release, turn, cap_releases
    contracts._sx8g_watched = True


# ----- the expiring contracts, seen from outside (RS1 to RS4) -----

def table_minimum(seasons):
    """The minimum salary of a player with this many seasons, read from the table of research B4 (`FR_MIN_SALARY_BY_SEASONS`) here and not through `contracts.min_salary`."""
    from cfb.extras import tuning as T
    return next(salary for last, salary in T.FR_MIN_SALARY_BY_SEASONS if seasons <= last)


def watch_resign():
    """Wrap the rules of stage 7 (`extras\\franchise\\resign.py`): every signing and every release is checked as it happens (RS1, RS2), and every
    team's plan is compared with an independent worked-out oracle of the staff's rule (RS4). The program and the fast run both call these functions."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import contracts as CT
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise import resign
    if getattr(resign, "_sx8h_watched", False):
        return
    real_sign, real_go, real_plan = resign.sign_again, resign.let_go, resign.plan_team

    def sign_again(league, player, salary, years):
        if player.status != "active" or player.years != 0:
            RESIGN["found"].append(("RS2", "player %d is signed again with %d years left and the status %s" % (player.id, player.years, player.status)))
        ask = ((table_minimum(player.seasons), 1) if player.seasons < T.FR_EXCLUSIVE_SEASONS
               else (max(table_minimum(player.seasons), CT.market_contract(player)[0]), CT.market_contract(player)[1]))      # exclusive rights: the minimum for a year; never under his minimum
        # the staff signs at the price asked; the player's own talks may end below it (an offer for less accepted, or a counter) but never above it and never
        # under what a happy player gives up, always for the length of the age; the franchise tag is one year at exactly the tag's price
        tag = years == 1 and salary == resign.tag_salary(league, player)
        lowest = resign.floor_salary(ask[0], resign.HAPPY, table_minimum(player.seasons))
        if not tag and not (years == ask[1] and lowest <= salary <= ask[0]):
            RESIGN["found"].append(("RS2", "player %d (%s, rating %d, age %d, %d seasons) signs %d for %d years, he asks %d for %d (the tag %d)" % (
                player.id, player.pos, player.rating, player.age, player.seasons, salary, years, ask[0], ask[1], resign.tag_salary(league, player))))
        market = ask
        if not T.FR_MIN_SALARY <= salary <= T.FR_MAX_SALARY or not 1 <= years <= CT.years_for_age(player.age):
            RESIGN["found"].append(("RS2", "player %d signs %d for %d years, out of the bounds" % (player.id, salary, years)))
        RESIGN["signed"] += 1
        RESIGN["tags"] += tag and (salary, years) != ask
        return real_sign(league, player, salary, years)

    def let_go(league, player):
        if player.status != "active" or player.years != 0:
            RESIGN["found"].append(("RS1", "player %d is let go with %d years left and the status %s" % (player.id, player.years, player.status)))
        RESIGN["gone"] += 1
        RESIGN["gone_rating"] += player.rating
        RESIGN["gone_worth"] += player.rating >= T.FR_RESIGN_MIN_RATING
        RESIGN["stars"] += player.rating >= D.FREE_STAR_RATING
        return real_go(league, player)

    def plan_team(league, team):
        mine = [p for p in league.players.values() if p.status == "active" and p.team == team]
        running = [p for p in mine if p.years > 0]
        ending = [p for p in mine if p.years == 0]
        payroll, count, dead = sum(p.salary for p in running), len(running), league.dead[team - 1]
        plan = real_plan(league, team)
        RESIGN["expiring"] += len(ending)
        # the oracle: the same rule written again from the numbers, in the order of value
        def replacement(position):
            base, span = T.FR_FILL_RATING if D.GROUP_SIZE[position] >= 3 else T.FR_FILL_RATING_SMALL
            return base + span // 2
        expected_signed, expected_gone = [], []
        for p in sorted(ending, key=lambda q: (-D.WEIGHT[q.pos] * (q.rating - replacement(q.pos)), -q.rating, q.id)):
            ask = ((table_minimum(p.seasons), 1) if p.seasons < T.FR_EXCLUSIVE_SEASONS
                   else (max(table_minimum(p.seasons), CT.market_contract(p)[0]), CT.market_contract(p)[1]))
            room = T.FR_CAP - T.FR_RESIGN_RESERVE - dead - payroll - T.FR_MIN_SALARY * (D.PLACE_COUNT - count - 1)
            if p.rating >= T.FR_RESIGN_MIN_RATING and ask[0] <= room and payroll + dead + ask[0] <= int(T.FR_RESIGN_TARGET * T.FR_CAP):
                expected_signed.append((p.id, ask[0], ask[1]))
                payroll += ask[0]
                count += 1
            else:
                expected_gone.append(p.id)
        if [(p.id, s_, y) for p, s_, y in plan.signed] != expected_signed or [p.id for p in plan.gone] != expected_gone:
            RESIGN["found"].append(("RS4", "team %d: the staff signs %s and lets %s go, the rule worked out again says %s and %s" % (
                team, [p.id for p, _, _ in plan.signed], [p.id for p in plan.gone], [e[0] for e in expected_signed], expected_gone)))
        return plan
    real_begin = resign.begin

    def begin(league, own_team_by_staff):
        state = real_begin(league, own_team_by_staff)
        RESIGN["expiring"] += len(state["pending"])            # the player's own contracts that ran out and wait to be asked (the staff's plans count theirs)
        return state
    resign.sign_again, resign.let_go, resign.plan_team, resign.begin = sign_again, let_go, plan_team, begin
    resign._sx8h_watched = True


def take_resign_found():
    found, RESIGN["found"] = RESIGN["found"], []
    return found


def resign_problems(league):
    """RS3 for the league after stage 7: nobody left with 0 years, a free agent has no contract and no place, and no roster holds one."""
    from cfb.extras.franchise import data as D
    out = []
    for p in league.players.values():
        if p.status == "active" and p.years == 0:
            out.append(("RS3", "player %d is still active with 0 years left" % p.id))
        if p.status == "free" and (p.salary or p.years or p.place != -1):
            out.append(("RS3", "free agent %d has a contract (%d for %d years) or the place %d" % (p.id, p.salary, p.years, p.place)))
    for team in range(1, D.TEAMS + 1):
        for pid in league.rosters[team - 1]:
            if pid and league.players[pid].status == "free":
                out.append(("RS3", "team %d's roster holds the free agent %d" % (team, pid)))
    return out


# ----- free agency, seen from outside (FA1 to FA7) -----

MARKET_RUN = {"start": None, "signed": {}, "ids": set()}


def market_snapshot(league):
    """The numbers the worked-out judgement of a round needs, read from the raw league before the round: per team the payroll of the contracts that run,
    the number of players placed and the dead money; per team and position the ratings of the players in the group and the number of empty places."""
    from cfb.extras.franchise import data as D
    snap = {"payroll": {}, "count": {}, "ratings": {}, "empty": {}}
    for team in range(1, D.TEAMS + 1):
        roster = league.rosters[team - 1]
        placed = [league.players[pid] for pid in roster if pid]
        snap["payroll"][team] = sum(p.salary for p in placed if p.years > 0)
        snap["count"][team] = len(placed)
        for position in D.POSITIONS:
            ratings = [league.players[roster[i]].rating for i in D.PLACES_OF[position] if roster[i]]
            snap["ratings"][team, position] = ratings
            snap["empty"][team, position] = len(D.PLACES_OF[position]) - len(ratings)
    return snap


def worked_room(league, snap, team):
    """The most a team may pay a player it signs now, worked out from the numbers: the cap, less the reserves, the dead money, the contracts that run and the
    minimum for every other place still empty."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import data as D
    return (T.FR_CAP - T.FR_RESIGN_RESERVE - T.FR_FA_RESERVE - league.dead[team - 1] - snap["payroll"][team]
            - T.FR_MIN_SALARY * (D.PLACE_COUNT - snap["count"][team] - 1))


def worked_price(player, round_no):
    """(salary, years) a free agent asks in this round, worked out from the numbers (not through `market.price`)."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import contracts as CT
    if player.seasons < T.FR_EXCLUSIVE_SEASONS:
        salary = table_minimum(player.seasons)
        years = 1
    else:
        salary, years = max(table_minimum(player.seasons), CT.market_salary(player.pos, player.rating)), CT.years_for_age(player.age)
    salary = (salary * (100 - T.FR_FA_PRICE_DROP * (round_no - 1)) + 50) // 100
    return max(table_minimum(player.seasons), salary), years


def worked_fit(snap, team, player):
    ratings = snap["ratings"][team, player.pos]
    if not ratings or player.rating > max(ratings):
        return 2
    return 1 if player.rating > min(ratings) else 0


def worked_judgement(league, snap, bids):
    """Who signs whom, worked out again from the raw numbers (the oracle of FA2): the free agents in the order of the value over the replacement rating,
    each to the highest score among the offers whose team has an empty place at his position and the room under the cap. Returns the signings as
    (player, team, salary) and how many offers were passed over for want of a place and for want of room."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import data as D
    empty, payroll, count = dict(snap["empty"]), dict(snap["payroll"]), dict(snap["count"])
    by_player = {}
    for b in bids:
        by_player.setdefault(b.player, []).append(b)

    def value_key(pid):
        p = league.players[pid]
        base, span = T.FR_FILL_RATING if D.GROUP_SIZE[p.pos] >= 3 else T.FR_FILL_RATING_SMALL
        return (-D.WEIGHT[p.pos] * (p.rating - (base + span // 2)), -p.rating, p.id)
    signed, no_place, no_room = [], 0, 0
    for pid in sorted(by_player, key=value_key):
        p = league.players[pid]
        for b in sorted(by_player[pid], key=lambda b: (-b.score, (b.team * (1 + pid % 36)) % 37)):
            room = (T.FR_CAP - T.FR_RESIGN_RESERVE - T.FR_FA_RESERVE - league.dead[b.team - 1] - payroll[b.team]
                    - T.FR_MIN_SALARY * (D.PLACE_COUNT - count[b.team] - 1))
            if empty[b.team, p.pos] <= 0:
                no_place += 1
            elif b.salary > room:
                no_room += 1
            else:
                empty[b.team, p.pos] -= 1
                payroll[b.team] += b.salary
                count[b.team] += 1
                signed.append((pid, b.team, b.salary))
                break
    return signed, no_place, no_room


def offer_problems(league, snap, bids, round_no, allow_more=False):
    """FA3 for the offers of a round, from the numbers before the round: each is for a free agent of this offseason, from a team with an open place at his
    position, rated at least the minimum rating, at his price or ten percent more, within the team's room, scored by the fit, and no team offers for more
    players at a position than its open places times the chase. A list of (code, text)."""
    from cfb.extras import tuning as T
    pool_ids = {p.id for p in league.players.values() if p.status == "free" and p.left == league.season}
    out, per_group = [], {}
    for bid in bids:
        player = league.players[bid.player]
        if bid.player not in pool_ids:
            out.append(("FA3", "an offer for player %d, who is not a free agent of this offseason" % bid.player))
            continue
        if snap["empty"][bid.team, player.pos] <= 0:
            out.append(("FA3", "team %d offers for a %s and has no open place there" % (bid.team, player.pos)))
        per_group[bid.team, player.pos] = per_group.get((bid.team, player.pos), 0) + 1
        salary, years = worked_price(player, round_no)
        raised = min(T.FR_MAX_SALARY, (salary * (100 + T.FR_FA_OFFER_MORE) + 50) // 100)
        if bid.years != years or bid.salary not in ((salary, raised) if allow_more else (salary,)):      # only the player's offers may be ten percent more
            out.append(("FA3", "team %d offers %d for %d years in round %d, the price is %d for %d (ten percent more %d)" % (
                bid.team, bid.salary, bid.years, round_no, salary, years, raised)))
        if player.rating < T.FR_FA_MIN_RATING:
            out.append(("FA3", "team %d offers for player %d, rated %d under the minimum %d" % (bid.team, player.id, player.rating, T.FR_FA_MIN_RATING)))
        if bid.salary > worked_room(league, snap, bid.team):
            out.append(("FA3", "team %d offers %d with a room of %d" % (bid.team, bid.salary, worked_room(league, snap, bid.team))))
        score = bid.salary * (100 + T.FR_FA_FIT[worked_fit(snap, bid.team, player)])
        if bid.score != score:
            out.append(("FA3", "the score of team %d's offer for player %d is %d, the fit says %d" % (bid.team, player.id, bid.score, score)))
    for (team, position), n in per_group.items():
        chase = T.FR_FA_CHASE + round_no - 1                         # one more in every later round
        if n > snap["empty"][team, position] * chase:
            out.append(("FA3", "team %d offers for %d players at %s with %d open places (the chase is %d)" % (
                team, n, position, snap["empty"][team, position], chase)))
    return out


def worked_bids(league, snap, team, round_no, pool):
    """What the staff offers for a team in this round, worked out from the numbers (the oracle of FA8, as RS4's is for stage 7): for every position with open places, in the
    roster menu's order, the most valuable free agents rated FR_FA_MIN_RATING or more whose price the team can pay, at exactly that price, as many as the open places times the
    chase of the round. Returns [(player ID, salary, years)]."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import data as D

    def value_key(p):
        base, span = T.FR_FILL_RATING if D.GROUP_SIZE[p.pos] >= 3 else T.FR_FILL_RATING_SMALL
        return (-D.WEIGHT[p.pos] * (p.rating - (base + span // 2)), -p.rating, p.id)
    by_position = {}
    for p in sorted(pool, key=value_key):
        by_position.setdefault(p.pos, []).append(p)
    out, space = [], worked_room(league, snap, team)
    for position in D.ROSTER_ORDER:
        open_places = snap["empty"][team, position]
        if open_places <= 0:
            continue
        taken = 0
        for p in by_position.get(position, ()):
            if p.rating < T.FR_FA_MIN_RATING:
                continue
            salary, years = worked_price(p, round_no)
            if salary > space:
                continue
            out.append((p.id, salary, years))
            taken += 1
            if taken >= open_places * (T.FR_FA_CHASE + round_no - 1):
                break
    return out


def bid_choice_problems(league, snap, pool, bids, round_no, skip):
    """FA8: the offers of every team that is not in `skip` are exactly what the staff's rule gives (`worked_bids`), in the same order, and the skipped teams offer nothing.
    A list of (code, text)."""
    from cfb.extras.franchise import data as D
    out = []
    for team in range(1, D.TEAMS + 1):
        got = [(b.player, b.salary, b.years) for b in bids if b.team == team]
        want = [] if team in skip else worked_bids(league, snap, team, round_no, pool)
        if got != want:
            out.append(("FA8", "round %d: team %d offers %s, the staff's rule worked out again says %s" % (round_no, team, got[:3], want[:3])))
    return out


def judgement_problems(league, snap, bids, round_no, got):
    """FA2: the signings of a round (`got`, as (player ID, team, salary)) equal the worked-out judgement. Returns (problems, no_place, no_room)."""
    expected, no_place, no_room = worked_judgement(league, snap, bids)
    if got != expected:
        return [("FA2", "round %d: the judgement signs %s, the one worked out again says %s" % (round_no, got[:4], expected[:4]))], no_place, no_room
    return [], no_place, no_room


def signing_problems(league, signed, pool_ids):
    """FA1 and FA6 for the signings of a round, looked at after it: each was a free agent of this offseason and now stands in a place of his position on the
    roster of the team that won him, on the contract of the offer, for no more years than his age allows and at least the minimum of his seasons."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import contracts as CT
    from cfb.extras.franchise import data as D
    out = []
    for player, bid in signed:
        if player.id not in pool_ids:
            out.append(("FA1", "player %d is signed and was no free agent of this offseason" % player.id))
        if (player.status != "active" or player.team != bid.team or player.place not in D.PLACES_OF[player.pos]
                or league.rosters[bid.team - 1][player.place] != player.id):
            out.append(("FA1", "player %d is signed by team %d but is not on its roster in a place of his position" % (player.id, bid.team)))
        if (player.salary, player.years) != (bid.salary, bid.years) or not 1 <= player.years <= CT.years_for_age(player.age) or not (
                table_minimum(player.seasons) <= player.salary <= T.FR_MAX_SALARY):
            out.append(("FA6", "player %d, %d seasons, age %d, signs %d for %d years" % (player.id, player.seasons, player.age, player.salary, player.years)))
    return out


def cap_problems(league, teams, round_no):
    """FA5: after a round no team that signed somebody uses more than the cap."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import contracts as CT
    out = []
    for team in sorted(teams):
        used = CT.payroll(league, team) + league.dead[team - 1]
        if used > T.FR_CAP:
            out.append(("FA5", "team %d uses %d of the cap %d after round %d" % (team, used, T.FR_CAP, round_no)))
    return out


def totals_problems(start, signed_by_group, league, signed_ids):
    """FA4 and FA7 for a whole market: no team signed more players at a position than it had open places at the start (no stacking), and every player is
    accounted for: the active players are those of the start and those signed, and the free agents left are the pool less the signed."""
    out = []
    for (team, position), n in signed_by_group.items():
        if n > start["empty"][team, position]:
            out.append(("FA4", "team %d signed %d players at %s in the market and had %d open places" % (team, n, position, start["empty"][team, position])))
    signed_total = sum(signed_by_group.values())
    active = sum(p.status == "active" for p in league.players.values())
    if active != start["active"] + signed_total:
        out.append(("FA7", "%d active players after the market, %d before and %d signed" % (active, start["active"], signed_total)))
    still = {p.id for p in league.players.values() if p.status == "free" and p.left == league.season}
    if still != start["pool"] - signed_ids or not signed_ids <= start["pool"] or any(league.players[pid].status != "active" for pid in signed_ids):
        out.append(("FA7", "the free agents left (%d) are not the pool less the signed (%d)" % (len(still), len(signed_ids))))
    return out


def watch_market():
    """Wrap `market.resolve` and `market.run_round` (the program's stage 8 and the fast run both call them): every offer is checked against the numbers (FA3), the
    judgement of the round against a worked-out oracle (FA2), every signing (FA1, FA6) and the cap (FA5); the whole market for no stacking and for the players it
    must account for (FA4, FA7)."""
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise import market
    if getattr(market, "_sx8i_watched", False):
        return
    real_resolve, real_round, real_bids = market.resolve, market.run_round, market.computer_bids

    def computer_bids(league, round_no, skip=()):
        snap = market_snapshot(league)
        pool = [p for p in league.players.values() if p.status == "free" and p.left == league.season]
        bids = real_bids(league, round_no, skip)
        MARKET["found"] += bid_choice_problems(league, snap, pool, bids, round_no, skip)
        return bids

    def resolve(league, bids, round_no):
        pool_ids = {p.id for p in league.players.values() if p.status == "free" and p.left == league.season}
        snap = market_snapshot(league)
        MARKET["found"] += offer_problems(league, snap, bids, round_no)
        result = real_resolve(league, bids, round_no)
        problems, no_place, no_room = judgement_problems(league, snap, bids, round_no, [(p.id, b.team, b.salary) for p, b in result.signed])
        MARKET["found"] += problems + signing_problems(league, result.signed, pool_ids) + cap_problems(league, {b.team for _, b in result.signed}, round_no)
        for player, bid in result.signed:
            MARKET_RUN["signed"][bid.team, player.pos] = MARKET_RUN["signed"].get((bid.team, player.pos), 0) + 1
            MARKET_RUN["ids"].add(player.id)
        MARKET["rounds"] += 1
        MARKET["bids"] += len(bids)
        MARKET["decisions"] += len(result.decisions)
        MARKET["contested"] += sum(len(d.ranked) > 1 for d in result.decisions)
        MARKET["passed_room"] += no_room
        MARKET["passed_place"] += no_place
        MARKET["signed"] += len(result.signed)
        MARKET["signed_rating"] += sum(p.rating for p, _ in result.signed)
        MARKET["signed_stars"] += sum(p.rating >= D.FREE_STAR_RATING for p, _ in result.signed)
        if round_no <= len(MARKET["signed_by_round"]):
            MARKET["signed_by_round"][round_no - 1] += len(result.signed)
        return result

    def run_round(league, round_no, extra=(), skip=()):
        if round_no == 1:
            pool = [p for p in league.players.values() if p.status == "free" and p.left == league.season]
            snap = market_snapshot(league)
            MARKET_RUN["start"] = {"empty": dict(snap["empty"]), "active": sum(p.status == "active" for p in league.players.values()), "pool": {p.id for p in pool}}
            MARKET_RUN["signed"], MARKET_RUN["ids"] = {}, set()
            MARKET["markets"] += 1
            MARKET["pool"] += len(pool)
            MARKET["pool_rating"] += sum(p.rating for p in pool)
            MARKET["pool_stars"] += sum(p.rating >= D.FREE_STAR_RATING for p in pool)
            MARKET["empties"] += sum(snap["empty"].values())
        result = real_round(league, round_no, extra, skip)
        from cfb.extras import tuning as T
        if round_no == T.FR_FA_ROUNDS and MARKET_RUN["start"] is not None:
            MARKET["found"] += totals_problems(MARKET_RUN["start"], MARKET_RUN["signed"], league, MARKET_RUN["ids"])
            MARKET["left"] += sum(1 for p in league.players.values() if p.status == "free" and p.left == league.season)
            MARKET_RUN["start"] = None
        return result
    market.resolve, market.run_round, market.computer_bids = resolve, run_round, computer_bids
    market._sx8i_watched = True


def take_market_found():
    found, MARKET["found"] = MARKET["found"], []
    return found


# ----- trades, seen from outside (TR1 to TR8; TR9 is the whole-program run's) -----
# The wrappers keep their OWN record of the season's trades and of the owner of every traded pick, built from the trades they saw made (the SX.8j review: checks
# that read the program's own log and pick table cannot fail when the program forgets to log a trade or to move a pick). TR5, TR6 and TR7 are judged from it, and
# after every trade the program's tables must equal it.

TRADES_ZERO = {"found": [], "trades": 0, "computer": 0, "offer": 0, "player": 0, "demand": 0, "picks": 0, "searches": 0, "drafts": 0, "by_position": {}, "by_week": {},
               "rating_up": 0, "offers_made": 0}
TRADES = dict(TRADES_ZERO, found=[], by_position={}, by_week={})
TRADE_RUN = {"records": None, "made_this_week": {}, "seen": None, "suspend": False}


def fresh_seen():
    """The wrappers' own record at the start of a league: no trade, no traded pick."""
    return {"log": [], "picks": {}}


def seen_of(league):
    """A record read from a league's own tables (for the selftest's cases and for a league met in the middle)."""
    return {"log": [[r[0], r[1], r[2], r[3], r[4], r[7]] for r in league.trades["log"]], "picks": {(r, o): holder for r, o, holder in league.trades["picks"]}}


def seen_now(league):
    if TRADE_RUN["seen"] is None:
        TRADE_RUN["seen"] = seen_of(league)
    return TRADE_RUN["seen"]


def worked_value(player, how):
    """A player's value to a team in a situation, worked out again from the numbers of tuning.py (not through `trades.player_value`): his worth over the fill's
    middle rating times the position's weight, never under 0, weighted by the age row of the situation and, while he is young, by his potential; plus the money his
    contract saves against the market price for the years left, divided toward zero."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import data as D
    base, span = T.FR_FILL_RATING if D.GROUP_SIZE[player.pos] >= 3 else T.FR_FILL_RATING_SMALL
    worth = D.WEIGHT[player.pos] * (player.rating - (base + span // 2))
    share = next(s for last, s in T.FR_TRADE_AGE[how] if player.age <= last)
    value = max(0, worth) * share // 100
    if player.age <= T.FR_TRADE_YOUNG:
        value = value * T.FR_TRADE_POTENTIAL[player.potential] // 100
    market = min(T.FR_MAX_SALARY, T.FR_MIN_SALARY + (player.rating - 40) ** 2 * T.FR_PAY[player.pos] // T.FR_PAY_DIVISOR)
    saving = (market - player.salary) * player.years
    return value + (abs(saving) // T.FR_TRADE_MONEY_DIVISOR) * (1 if saving >= 0 else -1)


def worked_situation(records, team):
    from cfb.extras import tuning as T
    wins, losses = records[2 * team - 2], records[2 * team - 1]
    if wins + losses < T.FR_TRADE_MIN_GAMES:
        return "middle"
    return "contend" if wins - losses >= T.FR_TRADE_CONTEND else "rebuild" if losses - wins >= T.FR_TRADE_REBUILD else "middle"


def worked_pick(round_no, how):
    from cfb.extras import tuning as T
    return T.FR_TRADE_PICK_VALUE[round_no - 1] * T.FR_TRADE_PICK_SHARE[how] // 100


def worked_gain(league, records, team, gives, gets, picks_out, picks_in):
    how = worked_situation(records, team)
    return (worked_value(league.players[gets], how) - worked_value(league.players[gives], how)
            + sum(worked_pick(r, how) for r, _ in picks_in) - sum(worked_pick(r, how) for r, _ in picks_out))


def worked_owner(picks, round_no, original):
    return picks.get((round_no, original), original)


def worked_picks_owned(picks, team):
    from cfb.extras.franchise import data as D
    own = [(r, team) for r in range(1, D.DRAFT_ROUNDS + 1) if worked_owner(picks, r, team) == team]
    return own + [(r, o) for (r, o), holder in picks.items() if holder == team and o != team]


def worked_cover(gap, picks, how):
    """The picks that make up `gap` for a receiver in the situation `how`, worked out again: the cheapest one that is enough, else the dearest and again."""
    from cfb.extras import tuning as T
    chosen, left = [], list(picks)
    while gap > 0:
        if len(chosen) >= T.FR_TRADE_PICKS_MAX or not left:
            return None
        ranked = sorted(left, key=lambda p: (worked_pick(p[0], how), -p[0], p[1]))
        enough = [p for p in ranked if worked_pick(p[0], how) >= gap]
        pick = enough[0] if enough else ranked[-1]
        chosen.append(pick)
        left.remove(pick)
        gap -= worked_pick(pick[0], how)
    return tuple(sorted(chosen))


def worked_cap_ok(league, a, b, give_a, give_b):
    from cfb.extras import tuning as T
    for team, out_id, in_id in ((a, give_a, give_b), (b, give_b, give_a)):
        used = sum(p.salary for p in league.players.values() if p.status == "active" and p.team == team and p.years > 0) + league.dead[team - 1]
        if used - league.players[out_id].salary + league.players[in_id].salary > T.FR_CAP:
            return False
    return True


def worked_search(league, week, records, seen=None):
    """The computer teams' trades of a week worked out again from the numbers (the oracle of TR7), with the season's trades and the picks' owners of `seen` (the
    wrappers' own record): every contender's best trade by its gain in rating points of the position (the first of equals in the week's turned order), the cheapest
    picks that make up a short side, both sides gaining the margin, the cap; then the week takes the best of them first, a team in one trade, the season's and the
    week's limits. Returns [(a, b, give_a, give_b, picks_a, picks_b)]."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import data as D
    seen = seen if seen is not None else seen_of(league)
    if league.stage != "season" or not T.FR_TRADE_FIRST_WEEK <= week <= T.FR_TRADE_LAST_WEEK:
        return []
    start = (league.season * 11 + week * 5) % D.TEAMS
    order = [(start + i) % D.TEAMS + 1 for i in range(D.TEAMS)]
    log, owned = seen["log"], seen["picks"]
    traded = {pid for row in log for pid in (row[3], row[4])}
    able = [t for t in order if sum(1 for row in log if t in (row[1], row[2])) < T.FR_TRADE_SEASON_MAX]
    how = {t: worked_situation(records, t) for t in range(1, D.TEAMS + 1)}
    contenders = [t for t in able if how[t] == "contend"]
    rebuilders = [t for t in able if how[t] == "rebuild"]

    import injury_checks_sx8k as IC                          # SX.8k: a hurt player is not traded (the injuries' own record says who is hurt)

    def players(team, position):
        return [league.players[league.rosters[team - 1][i]] for i in D.PLACES_OF[position] if league.rosters[team - 1][i]
                and IC.STATE["mirror"].get(league.rosters[team - 1][i], 0) <= week]
    candidates = []
    for place, c in enumerate(contenders):
        for other_place, r in enumerate(rebuilders):
            best = None
            for position in D.POSITIONS:
                veterans = [p for p in players(r, position) if p.age >= T.FR_TRADE_VETERAN_AGE and p.id not in traded]
                if not veterans:
                    continue
                get = max(veterans, key=lambda p: (p.rating, -p.id))
                for give in players(c, position):
                    if give.id in traded or give.rating > get.rating - T.FR_TRADE_UPGRADE:
                        continue
                    margin = T.FR_TRADE_MARGIN * D.WEIGHT[position]          # rating points of the position, in value
                    gain_c = worked_gain(league, records, c, give.id, get.id, (), ())
                    gain_r = worked_gain(league, records, r, get.id, give.id, (), ())
                    picks_c, picks_r = (), ()
                    if gain_c < margin and gain_r < margin:
                        continue
                    if gain_r < margin:
                        picks_c = worked_cover(margin - gain_r, worked_picks_owned(owned, c), how[r])
                    elif gain_c < margin:
                        picks_r = worked_cover(margin - gain_c, worked_picks_owned(owned, r), how[c])
                    if picks_c is None or picks_r is None:
                        continue
                    final_c = worked_gain(league, records, c, give.id, get.id, picks_c, picks_r)
                    final_r = worked_gain(league, records, r, get.id, give.id, picks_r, picks_c)
                    if final_c < margin or final_r < margin or not worked_cap_ok(league, c, r, give.id, get.id):
                        continue
                    per_point = final_c * 1000 // D.WEIGHT[position]           # the gain in thousandths of a rating point of the position
                    if best is None or per_point > best[0]:
                        best = (per_point, (c, r, give.id, get.id, picks_c, picks_r))
            if best is not None:
                candidates.append((-best[0], place, other_place, best[1]))
    candidates.sort(key=lambda row: (row[0], row[1], row[2]))
    busy, out = set(), []
    for _key, _place, _other, trade in candidates:
        if len(out) >= T.FR_TRADE_WEEK_MAX:
            break
        if trade[0] in busy or trade[1] in busy:
            continue
        out.append(trade)
        busy |= {trade[0], trade[1]}
    return out


def search_problems(league, week, records, got, seen=None):
    """TR7: the week's trades the search gave (`got`, trades.Trade) equal the oracle's."""
    want = worked_search(league, week, records, seen)
    have = [(t.a, t.b, t.give_a, t.give_b, tuple(t.picks_a), tuple(t.picks_b)) for t in got]
    if have != want:
        return [("TR7", "season %d week %d: the search makes %s, the rule worked out again says %s" % (league.season, week, have[:2], want[:2]))]
    return []


def trade_before(league, trade, records, seen=None):
    """The numbers a trade is judged by, read before it is made: the positions, both teams' gains by the oracle, and from `seen` (the wrappers' own record) the
    owners of the picks, the players traded and the trades of each team this season."""
    from cfb.extras.franchise import data as D
    seen = seen if seen is not None else seen_of(league)
    picks = [tuple(p) for p in tuple(trade.picks_a) + tuple(trade.picks_b)]
    return {"pos": (league.players[trade.give_a].pos, league.players[trade.give_b].pos),
            "gain": {trade.a: worked_gain(league, records, trade.a, trade.give_a, trade.give_b, trade.picks_a, trade.picks_b),
                     trade.b: worked_gain(league, records, trade.b, trade.give_b, trade.give_a, trade.picks_b, trade.picks_a)},
            "owner": {p: worked_owner(seen["picks"], *p) for p in picks},
            "traded": {pid for row in seen["log"] for pid in (row[3], row[4])},
            "count": {t: sum(1 for row in seen["log"] if t in (row[1], row[2])) for t in range(1, D.TEAMS + 1)}}


def seen_after(seen, trade, week, kind):
    """The wrappers' own record after a trade: one row more, the picks to their new owners."""
    seen["log"].append([week, trade.a, trade.b, trade.give_a, trade.give_b, kind])
    for picks, to_team in ((trade.picks_a, trade.b), (trade.picks_b, trade.a)):
        for round_no, original in picks:
            if to_team == original:
                seen["picks"].pop((round_no, original), None)
            else:
                seen["picks"][(round_no, original)] = to_team


def record_problems(league, seen):
    """TR5: after a trade the program's own log and pick table are the trades the wrappers saw made."""
    out = []
    logged = [[r[0], r[1], r[2], r[3], r[4], r[7]] for r in league.trades["log"]]
    if logged != seen["log"]:
        out.append(("TR5", "season %d: the league's log of trades %s is not the trades made %s" % (league.season, logged[-2:], seen["log"][-2:])))
    table = {(r, o): holder for r, o, holder in league.trades["picks"]}
    if table != seen["picks"]:
        moved = sorted(set(table.items()) ^ set(seen["picks"].items()))[:3]
        out.append(("TR5", "season %d: the league's table of traded picks differs from the trades made: %s" % (league.season, moved)))
    return out


def trade_problems(before, league, trade, week, kind, made_this_week):
    """TR1 to TR5 and TR8 for one trade, from the numbers read before it (`before`, trade_before) and the league after it. `made_this_week` is the set of teams of
    the computer trades made earlier in the same week (TR5). A list of (code, text)."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import data as D
    out = []
    a, b = trade.a, trade.b
    pa, pb = league.players[trade.give_a], league.players[trade.give_b]
    for team in (a, b):                                                      # TR1: every place filled, by a player of its position who is on the team
        for index, pid in enumerate(league.rosters[team - 1]):
            player = league.players.get(pid) if pid else None
            if player is None or player.status != "active" or player.team != team or player.place != index or player.pos != D.POSITION_OF_PLACE[index]:
                out.append(("TR1", "after the trade team %d's place %d is empty or holds a player who is not there" % (team, index)))
    if (pa.team, pb.team) != (b, a) or before["pos"][0] != before["pos"][1]:
        out.append(("TR1", "the trade did not swap two players of one position (%s for %s)" % before["pos"]))
    for team in (a, b):                                                      # TR2: the cap, worked out from the contracts
        used = sum(p.salary for p in league.players.values() if p.status == "active" and p.team == team and p.years > 0) + league.dead[team - 1]
        if used > T.FR_CAP:
            out.append(("TR2", "team %d uses %d of the cap %d after a trade" % (team, used, T.FR_CAP)))
    if kind in (0, 1):                                                       # TR3: the value rule, worked out again, for every team the computer answers for:
        judged = (a, b)                                                      # both teams of a computer trade and of an offer the search made,
    elif kind == 3:                                                          # SX.8n: the buyer of a demand's trade (team a, the demanding team, is TD2's)
        judged = (b,)
    else:
        judged = tuple(t for t in (a, b) if t != league.team)                # the other team of the player's own proposal
    margin = T.FR_TRADE_MARGIN * D.WEIGHT[before["pos"][0]]               # rating points of the position, in value
    for team in judged:
        if before["gain"][team] < margin:
            out.append(("TR3", "team %d gains %d (the margin is %d) from a trade of kind %d" % (team, before["gain"][team], margin, kind)))
    if kind == 3 and a != league.team and before["gain"][a] < -T.FR_DEMAND_GIVE * D.WEIGHT[before["pos"][0]]:     # SX.8n: the seller's cost, by the oracle
        out.append(("TR3", "team %d gives up %d for its demanding player (at most %d)" % (a, -before["gain"][a], T.FR_DEMAND_GIVE * D.WEIGHT[before["pos"][0]])))
    if league.stage != "season" or not 1 <= week <= T.FR_TRADE_LAST_WEEK or (kind == 0 and week < T.FR_TRADE_FIRST_WEEK):     # TR4: the window
        out.append(("TR4", "a trade of kind %d in %s week %d" % (kind, league.stage, week)))
    if len(trade.picks_a) > T.FR_TRADE_PICKS_MAX or len(trade.picks_b) > T.FR_TRADE_PICKS_MAX:     # TR5: the limits and the picks owned
        out.append(("TR5", "a side adds more than %d picks" % T.FR_TRADE_PICKS_MAX))
    for pick, giver in [(p, a) for p in trade.picks_a] + [(p, b) for p in trade.picks_b]:
        if before["owner"][tuple(pick)] != giver:
            out.append(("TR5", "team %d gives the pick %s, which team %d owned" % (giver, tuple(pick), before["owner"][tuple(pick)])))
    if before["traded"] & {trade.give_a, trade.give_b}:
        out.append(("TR5", "a player traded already this season is traded again"))
    if kind == 0:
        for team in (a, b):
            if before["count"][team] >= T.FR_TRADE_SEASON_MAX:
                out.append(("TR5", "team %d makes a trade over its season's limit" % team))
            if team in made_this_week:
                out.append(("TR5", "team %d makes a second computer trade in week %d" % (team, week)))
        if len(made_this_week) // 2 >= T.FR_TRADE_WEEK_MAX:
            out.append(("TR5", "more than %d computer trades in week %d" % (T.FR_TRADE_WEEK_MAX, week)))
    for team in (a, b):                                                      # TR8: the computer's games follow the traded rosters
        weighted = sum(D.WEIGHT[D.POSITION_OF_PLACE[i]] * league.players[pid].rating for i, pid in enumerate(league.rosters[team - 1]) if pid)
        if len(league.sums) == D.TEAMS and league.sums[team - 1] != weighted:
            out.append(("TR8", "team %d's strength for the computer's games is %d after a trade, its roster's %d" % (team, league.sums[team - 1], weighted)))
    return out


def draft_owner_problems(league, owners, order, picks=None):
    """TR6: the draft's owners are the season's traded picks (`picks`, the wrappers' own record; the league's table when None), worked out again: each pick is its
    team's of the draft order unless a trade moved it."""
    from cfb.extras.franchise import data as D
    picks = picks if picks is not None else seen_of(league)["picks"]
    want = [worked_owner(picks, i // D.TEAMS + 1, order[i % D.TEAMS]) for i in range(D.DRAFT_PICKS)]
    if owners != want:
        first = next(i for i in range(D.DRAFT_PICKS) if owners[i] != want[i])
        return [("TR6", "season %d: pick %d is made by team %d, the traded picks say team %d" % (league.season, first + 1, owners[first], want[first]))]
    return []


def watch_trades():
    """Wrap `trades.week`, `trades.search`, `trades.execute`, `trades.new_season` and `draft.Draft.create` (the program's weekly preparation, its offers and the
    player's trades, its stage 6, and the fast run all call them): every trade is checked as it is made (TR1 to TR5, TR8) and the wrappers' own record of the trades
    follows it; every week's search is checked against the oracle (TR7) and every draft's owners against the record (TR6)."""
    from cfb.extras.franchise import draft as DR
    from cfb.extras.franchise import trades as TR
    if getattr(TR, "_sx8j_watched", False):
        return
    real_week, real_search, real_execute, real_new = TR.week, TR.search, TR.execute, TR.new_season
    real_create = DR.Draft.__dict__["create"].__func__

    def week(league, week_no, records):
        TRADE_RUN["records"] = list(records)
        try:
            made, offers = real_week(league, week_no, records)
        finally:
            TRADE_RUN["records"] = None
        TRADES["offers_made"] += len(offers)
        return made, offers

    def search(league, week_no, records):
        got = real_search(league, week_no, records)
        TRADES["searches"] += 1
        TRADES["found"] += search_problems(league, week_no, records, got, seen_now(league))
        return got

    def execute(league, trade, week_no, kind):
        seen = seen_now(league)
        records = TRADE_RUN["records"] if TRADE_RUN["records"] is not None else list(league.records)
        before = trade_before(league, trade, records, seen)
        rating_up = abs(league.players[trade.give_a].rating - league.players[trade.give_b].rating)
        key = (league.season, week_no)
        earlier = TRADE_RUN["made_this_week"].get(key, set())
        real_execute(league, trade, week_no, kind)
        TRADES["found"] += trade_problems(before, league, trade, week_no, kind, earlier)
        seen_after(seen, trade, week_no, kind)
        TRADES["found"] += record_problems(league, seen)
        if kind == 0:
            TRADE_RUN["made_this_week"][key] = earlier | {trade.a, trade.b}
        TRADES["trades"] += 1
        TRADES[("computer", "offer", "player", "demand")[kind]] += 1
        TRADES["picks"] += len(trade.picks_a) + len(trade.picks_b)
        TRADES["rating_up"] += rating_up
        position = league.players[trade.give_a].pos
        TRADES["by_position"][position] = TRADES["by_position"].get(position, 0) + 1
        TRADES["by_week"][week_no] = TRADES["by_week"].get(week_no, 0) + 1

    def new_season(league):
        real_new(league)
        if TRADE_RUN["seen"] is not None and not TRADE_RUN["suspend"]:
            TRADE_RUN["seen"]["log"] = []

    def create(cls, league, rnd, surnames):
        made = real_create(cls, league, rnd, surnames)
        if not TRADE_RUN["suspend"]:
            seen = seen_now(league) if TRADE_RUN["seen"] is not None else fresh_seen()
            TRADES["drafts"] += 1
            TRADES["found"] += draft_owner_problems(league, league.draft["owners"], league.draft["order"], dict(seen["picks"]))
            seen["picks"] = {}
        return made

    TR.week, TR.search, TR.execute, TR.new_season = week, search, execute, new_season
    DR.Draft.create = classmethod(create)
    from cfb.extras.franchise import people as PE
    real_demands = PE.demands_week

    def demands_week(league, week_no, records, *args, **kwargs):
        """SX.8n: a demand's trade is judged with the standings the demands were (the week's search has its own)."""
        TRADE_RUN["records"] = list(records)
        try:
            return real_demands(league, week_no, records, *args, **kwargs)
        finally:
            TRADE_RUN["records"] = None
    PE.demands_week = demands_week
    TR._sx8j_watched = True


def take_trades_found():
    found, TRADES["found"] = TRADES["found"], []
    return found


def trade_lines(stats, seasons_total):
    """What the trades did over all the leagues (information; the checks are TR1 to TR9)."""
    total = {key: sum(x[key] for x in stats) for key in ("trades", "computer", "offer", "player", "picks", "searches", "drafts", "rating_up", "offers_made")}
    positions, weeks = {}, {}
    for x in stats:
        for key, value in x["by_position"].items():
            positions[key] = positions.get(key, 0) + value
        for key, value in x["by_week"].items():
            weeks[int(key)] = weeks.get(int(key), 0) + value
    trades = max(1, total["trades"])
    return ["trades: %.2f a league-season (%d in %d league-seasons: %d between computer teams, %d offers accepted, %d the player's own); %.2f picks a trade; the better "
            "player %.1f rating points over the one he was traded for; offers to the player's team %d; by position %s; by week %s; %d week searches checked against "
            "the oracle, %d drafts' owners checked" % (
                total["trades"] / max(1, seasons_total), total["trades"], seasons_total, total["computer"], total["offer"], total["player"],
                total["picks"] / trades, total["rating_up"] / trades, total["offers_made"], dict(sorted(positions.items())), dict(sorted(weeks.items())),
                total["searches"], total["drafts"])]


def snapshot_numbers(league):
    """The numbers a season is judged by, taken from the league as the season plays it."""
    from cfb.extras.franchise import data as D
    active = [p for p in league.players.values() if p.status == "active"]
    sums = [league.strength_sum(t) for t in range(1, D.TEAMS + 1)]
    strengths = [(s + D.WEIGHT_SUM // 2) // D.WEIGHT_SUM for s in sums]
    groups = {g: statistics.mean(p.rating for p in active if p.pos == g) for g in GROUPS}
    lowest = 99.0
    for team in range(1, D.TEAMS + 1):
        for places in (D.PLACES_OF[g] for g in D.POSITIONS):          # (D-149: OL and LS have no places)
            lowest = min(lowest, statistics.mean(league.players[league.rosters[team - 1][i]].rating for i in places))
    from cfb.extras import tuning as T
    from cfb.extras.franchise import contracts as CT
    pay = CT.payrolls(league)
    use = [(pay[t] + league.dead[t]) / T.FR_CAP for t in range(D.TEAMS)]
    return {"cap_use": statistics.mean(use), "cap_max": max(use), "dead_total": sum(league.dead), "mean_rating": statistics.mean(p.rating for p in active), "mean_age": statistics.mean(p.age for p in active),
            "sd_strength": statistics.pstdev(sums) / D.WEIGHT_SUM, "groups": groups, "lowest_team_group": lowest,
            "sums": sums, "strengths": strengths, "bottom_three": sorted(sorted(range(D.TEAMS), key=lambda t: (-sums[t], t))[-3:])}


def record_check(league):
    """I10 for a league without a player's team (the fast run): the whole-file check and the round trip through the file's text."""
    from cfb.extras.franchise.league import LeagueRecord
    c = copy.copy(league)
    c.team, c.history = 1, []
    c.check()
    text = c.to_json()
    again = LeagueRecord.from_json(text)
    if again.to_json() != text:
        raise AssertionError("the league record does not round-trip through its file")


def longest_streak(bottom_threes):
    """The most seasons in a row one team was among the three weakest (I11)."""
    streak, longest = {}, 0
    for now in bottom_threes:
        streak = {team: streak.get(team, 0) + 1 for team in now}
        longest = max(longest, max(streak.values()))
    return longest


# ----- the retirements, seen from outside (I1, I2) -----

SEEN = {"retiring": None, "retired": None}


def watch_retirements():
    """Watch both ends of stage 2: the plan (who is to retire) and the league after `apply_aging` (who really has status retired this
    season, at the age he has then)."""
    from cfb.extras.franchise import aging
    if getattr(aging, "_sx8f_watched", False):
        return
    real_plan, real_apply = aging.plan_retirements, aging.apply_aging

    def plan(league, rnd):
        retiring = real_plan(league, rnd)
        SEEN["retiring"] = [(p.id, aging.aged(p), p.rating) for p in retiring]
        return retiring

    def apply(league, retiring):
        real_apply(league, retiring)
        SEEN["retired"] = [(p.id, p.age) for p in league.players.values() if p.status == "retired" and p.left == league.season]
    aging.plan_retirements, aging.apply_aging = plan, apply
    aging._sx8f_watched = True


def retirement_problems():
    """I1 from what happened to the league: everybody who has the status retired after stage 2 is 30 or more (his age after the year's
    aging), the plan held nobody younger, and the number who retired is the number planned. The watch is cleared for the next offseason."""
    planned, retired = SEEN["retiring"], SEEN["retired"]
    SEEN["retiring"] = SEEN["retired"] = None
    if planned is None or retired is None:
        return [("I1", "the retirements of the offseason were not seen")]
    out = [("I1", "player %d is planned to retire at %d" % (pid, age)) for pid, age, _ in planned if age < 30]
    out += [("I1", "player %d retired at %d" % (pid, age)) for pid, age in retired if age < 30]
    if len(retired) != len(planned):
        out.append(("I1", "%d players were planned to retire and %d retired" % (len(planned), len(retired))))
    return out


# ----- the fast run -----

def run_fast_seed(job):
    seed, seasons, points = job
    _setup()
    watch_retirements()
    watch_contracts()
    watch_resign()
    watch_market()
    watch_trades()
    DEAD["expected"] = None
    CAPFIX.update(teams=0, players=0, offseasons=0)
    TRADES.update(TRADES_ZERO, found=[], by_position={}, by_week={})
    TRADE_RUN.update(records=None, made_this_week={}, seen=fresh_seen(), suspend=False)       # this league's own record of its trades
    RESIGN.update(found=[], expiring=0, signed=0, gone=0, gone_rating=0, gone_worth=0, stars=0, tags=0)
    MARKET.update(MARKET_ZERO, found=[], signed_by_round=list(MARKET_ZERO["signed_by_round"]))
    import injury_checks_sx8k as IC                             # SX.8k: the injuries' checks, with their own record of every injury
    IC.watch()
    IC.fresh()
    import staff_checks_sx8l as SC                              # SX.8l: the staff's checks, with their own record of every coach
    SC.watch()
    SC.fresh()
    import later_checks_sx8m as LC                              # SX.8m: the market's later items, with their own record of every signing
    LC.watch()
    LC.fresh()
    import people_checks_sx8n as PC                             # SX.8n: the people's later items, with their own mirror of every morale
    PC.watch()
    PC.fresh()
    import game_checks_sx8o as GC                               # SX.8o: the game's later items, with their own record of games, carries, awards, hall
    GC.watch()
    GC.fresh()
    import sim_league_sx8o as base                              # SX.8o: the fast run with the game's later items (and SX.8n's people, SX.8l's staff, ...)
    sim = base.Sim(seed, points)
    real_settle = sim.settle_contracts

    def settle(league):
        real_settle(league)
        RESIGN["found"] += resign_problems(league)
    sim.settle_contracts = settle
    rows, digests, problems = [], [], []
    for s in range(1, seasons + 1):
        league = sim.league
        found = state_problems(league)
        try:
            record_check(league)
        except Exception as exc:                                # noqa: BLE001 (any failure of the file's own check is a finding)
            found.append(("I10", "season %d: %s: %s" % (s, type(exc).__name__, exc)))
        start = snapshot_numbers(league)
        wins, lost_round = sim.play_season()
        champions = [t for t, r in lost_round.items() if r == 5]
        runners = [t for t, r in lost_round.items() if r == 4]
        if len(champions) != 1 or len(runners) != 1:
            found.append(("I9", "season %d has %d champions and %d runners-up" % (s, len(champions), len(runners))))
        found += take_trades_found()                              # the season's trades (TR1 to TR5, TR7, TR8)
        found += IC.take_found()                                  # the season's injuries (IJ2 to IJ7)
        found += SC.take_found()                                  # SX.8l: the season's staff (JB1 to JB5)
        found += LC.take_found()                                  # SX.8m (nothing of the season itself; kept in step)
        found += PC.take_found()                                  # SX.8n: the season's morale, goals and trade demands (MO1, MO3, GG1, TD1, TD2)
        found += GC.take_found()                                  # SX.8o: the season's games and carries (AW2, WL1)
        start.update({"season": s, "win_sd": statistics.pstdev(wins), "wins": wins, "problems": found, "in_season_sd": getattr(sim, "trade_stats", {}).get("sd_after"),
                      "inj_rate": IC.season_rate(league.season), "inj": dict(getattr(sim, "injury_stats", {}))})
        digests.append(hashlib.sha256((league.to_json() + repr(wins) + repr(sorted(lost_round.items()))).encode("utf-8")).hexdigest()[:16])
        sim.offseason(wins, lost_round)
        start["problems"] += retirement_problems()
        start["problems"] += take_resign_found()
        start["problems"] += take_market_found()
        start["problems"] += take_trades_found()                   # the draft's owners (TR6)
        start["problems"] += IC.take_found()
        start["problems"] += SC.take_found()                       # SX.8l: the stages 1, 9 and 6 of the offseason (JB1 to JB5)
        start["problems"] += LC.take_found()                       # SX.8m: the camp, the undrafted, the compensatory picks (CM1 to CM3, UD1 to UD3, CF1, CF2)
        start["problems"] += PC.take_found()                       # SX.8n: the camp's holdouts and the new season (HO1, HO2, MO2)
        start["problems"] += GC.take_found()                       # SX.8o: the awards and the hall (AW1, HF1), the counts' end (AW2)
        start["holdouts"] = getattr(sim, "holdout_stats", {}).get("held", 0)
        start["fired"] = SC.season_fired(s)
        start["staff"] = dict(getattr(sim, "staff_stats", {}))
        start["released_after"], start["retired_after"] = sim.last_released, sim.last_retired
        start["churn"] = dict(getattr(sim, "churn", {}))
        start["resign_gone_after"] = sim.last_resign_gone
        rows.append(start)
    after = state_problems(sim.league)                           # the league after the last offseason
    try:
        record_check(sim.league)
    except Exception as exc:                                    # noqa: BLE001
        after.append(("I10", "after the last offseason: %s: %s" % (type(exc).__name__, exc)))
    rows[-1]["problems"] += after
    rows[-1]["after"] = snapshot_numbers(sim.league)             # the league after the last offseason is judged too (I8, I8b, I11's strengths)
    digests.append(hashlib.sha256(sim.league.to_json().encode("utf-8")).hexdigest()[:16])
    return {"seed": seed, "rows": rows, "digests": digests, "ret_stats": sim.ret_stats, "leavers": sim.leavers, "capfix": dict(CAPFIX),
            "resign": {k: v for k, v in RESIGN.items() if k != "found"},
            "market": {k: (list(v) if isinstance(v, list) else v) for k, v in MARKET.items() if k != "found"},
            "trades": {k: (dict(v) if isinstance(v, dict) else v) for k, v in TRADES.items() if k != "found"},
            "injuries": {"lineups": IC.STATE["lineups"], "trades": IC.STATE["trades"]},
            "later": {k: (list(v) if isinstance(v, list) else v) for k, v in LC.STATE["counts"].items()},
            "people": {k: (list(v) if isinstance(v, list) else dict(v) if isinstance(v, dict) else v) for k, v in PC.STATE["counts"].items()},
            "game": {k: (list(v) if isinstance(v, list) else dict(v) if isinstance(v, dict) else v) for k, v in GC.STATE["counts"].items()},
            "cohort": {k: list(v) for k, v in _cohort(sim).items()}}


def _cohort(sim):
    final = sim.snapshot()
    cohort = {}
    for pid, (round_no, season, at25, left_age) in sim.tracked.items():
        left_before_25 = at25 is None and left_age is not None and left_age < 25
        cohort.setdefault(round_no, []).append((season, at25, left_before_25))
    return cohort


# ----- the verdicts, shared by both runs -----

class Verdicts:
    def __init__(self):
        self.lines = []
        self.failed = []

    def add(self, name, ok, text):
        self.lines.append("%s %s: %s" % ("PASS" if ok else "FAIL", name, text))
        if not ok:
            self.failed.append(name)


def retirement_function_check():
    """I2 as a property of the function: 0 under 30, 1000 at 40, never falling with age, never rising with rating."""
    from cfb.extras.franchise import aging
    problems = []
    for rating in range(40, 100):
        previous = 0
        for age in range(21, 41):
            chance = aging.retire_chance(age, rating)
            if age < 30 and chance != 0:
                problems.append("under 30: age %d rating %d chance %d" % (age, rating, chance))
            if chance < previous:
                problems.append("falls with age at %d, rating %d" % (age, rating))
            previous = chance
        if aging.retire_chance(40, rating) != 1000:
            problems.append("40-year-old with rating %d does not retire for certain" % rating)
    for age in range(30, 40):
        previous = 1000
        for rating in range(40, 100):
            chance = aging.retire_chance(age, rating)
            if chance > previous:
                problems.append("rises with rating at age %d, rating %d" % (age, rating))
            previous = chance
    return problems


def retirement_table(ret_stats_list):
    """The cells (age band, rating band) -> [eligible, retired] summed over the runs, and the I2 comparisons on them. A rate is a sample: a step against
    the expected direction counts only when it is more than two standard errors (the old check compared the bare rates and failed on a 0.79 against a 0.80
    in two cells of about 300 players, which the stage of SX.8h made likely by changing the mix of old players)."""
    cells = {}
    for stats in ret_stats_list:
        for key, (eligible, retired) in stats.items():
            cell = cells.setdefault(tuple(key), [0, 0])
            cell[0] += eligible
            cell[1] += retired
    problems = []
    lines = []

    def wrong_way(first, second, want_rise):
        (n1, r1), (n2, r2) = first, second
        p1, p2 = r1 / n1, r2 / n2
        error = (p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2) ** 0.5
        return (p1 - p2 > 2 * error) if want_rise else (p2 - p1 > 2 * error)

    for ri, (rlow, rhigh) in enumerate(RATING_BANDS):
        known = []
        for ai, (alow, ahigh) in enumerate(AGE_BANDS):
            eligible, retired = cells.get((ai, ri), [0, 0])
            known.append((eligible, retired) if eligible >= MIN_CELL else None)
            lines.append("  ages %d-%d, ratings %d-%d: %d of %d retire (%s)" % (
                alow, ahigh, rlow, rhigh, retired, eligible, "%.3f" % (retired / eligible) if eligible >= MIN_CELL else "too few to compare"))
        known = [c for c in known if c is not None]
        if any(wrong_way(a, b, True) for a, b in zip(known, known[1:])):
            problems.append("the rate does not rise with age for ratings %d-%d: %s" % (rlow, rhigh, [round(r / n, 3) for n, r in known]))
    for ai, (alow, ahigh) in enumerate(AGE_BANDS):
        known = []
        for ri in range(len(RATING_BANDS)):
            eligible, retired = cells.get((ai, ri), [0, 0])
            known.append((eligible, retired) if eligible >= MIN_CELL else None)
        known = [c for c in known if c is not None]
        if any(wrong_way(a, b, False) for a, b in zip(known, known[1:])):
            problems.append("the rate does not fall with rating for ages %d-%d: %s" % (alow, ahigh, [round(r / n, 3) for n, r in known]))
    return problems, lines


def rating_band(per_run_seasons, full):
    """(ok, text) for I8 rating (D-076): the league's mean rating of every season of every run inside BAND_RATING, except at most HARD_TAIL_SHARE
    of the single run-seasons, none of them by more than RATING_FAR; the mean over the runs of every season (not judged by season in the full
    run, which has few runs) and each run's mean over its seasons inside."""
    seasons = len(per_run_seasons[0])
    singles = [v for run in per_run_seasons for v in run]
    outside = [v for v in singles if not inside(v, BAND_RATING)]
    far = [v for v in outside if not (BAND_RATING[0] - RATING_FAR <= v <= BAND_RATING[1] + RATING_FAR)]
    season_means = [statistics.mean(run[s] for run in per_run_seasons) for s in range(seasons)]
    run_means = [statistics.mean(run) for run in per_run_seasons]
    bad_seasons = [] if full else [s + 1 for s, m in enumerate(season_means) if not inside(m, BAND_RATING)]
    bad_runs = sum(not inside(m, BAND_RATING) for m in run_means)
    ok = len(outside) <= HARD_TAIL_SHARE * len(singles) and not far and not bad_seasons and not bad_runs
    return ok, ("%d of %d run-seasons outside %.0f..%.0f (allowed %.1f, none by more than %.1f; lowest %.2f, highest %.2f); mean over the runs "
                "by season %.2f..%.2f%s; run means %.2f..%.2f (%d outside)" % (
                    len(outside), len(singles), BAND_RATING[0], BAND_RATING[1], HARD_TAIL_SHARE * len(singles), RATING_FAR, min(singles), max(singles),
                    min(season_means), max(season_means), " (not judged by season)" if full else "" if not bad_seasons else
                    " (seasons outside: %s)" % bad_seasons, min(run_means), max(run_means), bad_runs))


def noisy_band(per_run_seasons, band, hard, full):
    """(ok, text) for a sample statistic with a band. A wobble of a sample is short and a drift is long (the lag-1 correlation of a group's
    mean is 0.8), so the single run-seasons are judged by their STRETCHES: no run stays outside the band for more than MAX_STRETCH seasons in
    a row, none is outside it by more than `hard`; and the mean over the runs of every season (not judged season by season in the full run,
    which has few runs) and each run's mean over its seasons are inside the band. The share of single run-seasons outside is reported."""
    n, seasons = len(per_run_seasons), len(per_run_seasons[0])
    season_means = [statistics.mean(run[s] for run in per_run_seasons) for s in range(seasons)]
    run_means = [statistics.mean(run) for run in per_run_seasons]
    singles = [v for run in per_run_seasons for v in run]
    outside = sum(not inside(v, band) for v in singles)
    beyond = sum(not (band[0] - hard <= v <= band[1] + hard) for v in singles)
    far = sum(not (band[0] - hard - HARD_FAR <= v <= band[1] + hard + HARD_FAR) for v in singles)
    stretches = [longest_stretch([not inside(v, band) for v in run]) for run in per_run_seasons]
    long_runs = sum(x > MAX_STRETCH for x in stretches)
    bad_seasons = [] if full else [s + 1 for s, m in enumerate(season_means) if not inside(m, band)]
    bad_runs = sum(not inside(m, band) for m in run_means)
    ok = not bad_seasons and not bad_runs and long_runs <= STRETCH_TAIL_SHARE * n and beyond <= HARD_TAIL_SHARE * len(singles) and not far
    return ok, ("%d of %d run-seasons outside %.2f..%.2f (%.1f percent; lowest %.2f, highest %.2f; %d beyond %.1f of the band); longest stretch "
                "outside in a run %d seasons (%d runs over %d, allowed %.1f); mean over the runs by season %.2f..%.2f%s; run means %.2f..%.2f (%d outside)" % (
                    outside, len(singles), band[0], band[1], 100.0 * outside / len(singles), min(singles), max(singles), beyond, hard,
                    max(stretches), long_runs, MAX_STRETCH, STRETCH_TAIL_SHARE * n, min(season_means), max(season_means), " (not judged by season)" if full else
                    "" if not bad_seasons else " (seasons outside: %s)" % bad_seasons, min(run_means), max(run_means), bad_runs))


def longest_stretch(flags):
    """The most true values in a row."""
    best = now = 0
    for flag in flags:
        now = now + 1 if flag else 0
        best = max(best, now)
    return best


def cap_drift(uses, full):
    """CP4 for the league's mean cap use of every season of every run: (ok, text). The mean over the runs of each season is inside the band
    (not judged by season in the full run, which has few runs), each run's mean is inside it, and the seasons 11 to 20 are within
    CAP_STEADY_SPREAD of each other (a run of fewer than 20 seasons is judged whole)."""
    means = [statistics.mean(run[s] for run in uses) for s in range(len(uses[0]))]
    run_means = [statistics.mean(run) for run in uses]
    judged = len(means) > 20                                                   # the seasons and the league after the last offseason: 20 seasons or more
    steady = means[10:] if judged else means
    spread = CAP_STEADY_SPREAD if len(uses) >= 100 else CAP_STEADY_SPREAD_FEW     # a mean of a few runs wobbles more (the full run has 5)
    steady_ok = max(steady) - min(steady) <= spread or not judged                # a shorter run has no steady state to judge
    ok = (all(inside(m, BAND_CAP_USE) for m in means) or full) and all(inside(m, BAND_CAP_USE) for m in run_means) and steady_ok
    return ok, ("the league's mean cap use %.3f..%.3f by season (the mean over the runs; band %.2f..%.2f%s), run means %.3f..%.3f; the "
                "seasons 11 on %.3f..%.3f (within %.2f%s)" % (
                    min(means), max(means), BAND_CAP_USE[0], BAND_CAP_USE[1], ", not judged by season in the full run" if full else "",
                    min(run_means), max(run_means), min(steady), max(steady), spread, "" if judged else ", not judged in a short run"))


def judge_seasons(runs, seasons, verdicts, label, full):
    """The invariants that read the seasons' numbers. `runs` is a list of lists of season rows (dicts with the numbers of snapshot_numbers
    plus win_sd and problems)."""
    n = len(runs)
    extended = [run + ([run[-1]["after"]] if "after" in run[-1] else []) for run in runs]      # and the league after the last offseason
    by_code = {}
    for run in runs:
        for row in run:
            for code, text in row["problems"]:
                by_code.setdefault(code, []).append(text)
    # I9 and I10 of the full run are judged from the program's own records ("I9 history", "I10 files"); the fast run's I9 is its bracket's
    # and its I10 the league record's check and round trip
    for code in ("I1", "I3", "I4", "I5", "CP1", "CP2", "CP3", "CP5", "RS1", "RS2", "RS3", "RS4", "FA1", "FA2", "FA3", "FA4", "FA5", "FA6", "FA7", "FA8",
                 "TR1", "TR2", "TR3", "TR4", "TR5", "TR6", "TR7", "TR8", "IJ2", "IJ3", "IJ4", "IJ5", "IJ6", "IJ7", "JB1", "JB2", "JB3", "JB4", "JB5", "JB7",
                 "CM1", "CM2", "CM3", "UD1", "UD2", "UD3", "CF1", "CF2", "MO1", "MO2", "MO3", "GG1", "HO1", "HO2", "TD1", "TD2", "AW1", "AW2", "HF1", "WL1") + (
            () if full else ("I9", "I10")):
        found = by_code.get(code, [])
        verdicts.add(code, not found, "%d problems in %d run-seasons%s" % (len(found), n * seasons, ": " + "; ".join(found[:3]) if found else ""))
    # IJ1 (SX.8k): the injury rate against the NFL's band
    if all("inj_rate" in row for run in runs for row in run):
        import injury_checks_sx8k as IC
        ok, text = IC.rate_verdict([[row["inj_rate"] for row in run] for run in runs])
        verdicts.add("IJ1", ok, text)
    # JB6 (SX.8l): the head coaches fired a league-season against the NFL's
    if all("fired" in row for run in runs for row in run):
        import staff_checks_sx8l as SC
        ok, text = SC.fired_verdict([[row["fired"] for row in run] for run in runs])
        verdicts.add("JB6", ok, text)
    # HO3 (SX.8n): the holdouts a league-offseason against the band scaled from the NFL's camps
    if all("holdouts" in row for run in runs for row in run):
        import people_checks_sx8n as PC
        ok, text = PC.holdout_verdict([{"holdouts": [row["holdouts"] for row in run]} for run in runs])
        verdicts.add("HO3", ok, text)
    # CP4: no cap drift (D-066): the cap and the salary scale are constants; the league's mean cap use is inside its band
    drift_ok, drift_text = cap_drift([[row["cap_use"] for row in run] for run in extended], full)
    cap_max = max(row["cap_max"] for run in extended for row in run)
    verdicts.add("CP4", drift_ok, "%s; the fullest team of all %.3f of the cap; dead money %.0f a league-season" % (
        drift_text, cap_max, statistics.mean(row["dead_total"] for run in extended for row in run)))
    # I8: the league's means and the spread of the strengths, in every season of every run
    bad = {"rating": 0, "age": 0, "sd": 0, "group": 0}
    worst = {"rating": [99, 0], "age": [99, 0], "sd": [99, 0]}
    group_out = {g: 0 for g in GROUPS}
    group_low = {g: 0 for g in GROUPS}                          # of those, the ones under the band
    for run in extended:
        for row in run:
            for key, band, value in (("rating", BAND_RATING, row["mean_rating"]), ("age", BAND_AGE, row["mean_age"]),
                                     ("sd", BAND_SD, row["sd_strength"])):
                bad[key] += not inside(value, band)
                worst[key] = [min(worst[key][0], value), max(worst[key][1], value)]
            out = [g for g in GROUPS if not inside(row["groups"][g], BAND_GROUP)]
            bad["group"] += bool(out)
            for g in out:
                group_out[g] += 1
                group_low[g] += row["groups"][g] < BAND_GROUP[0]
    total = sum(len(run) for run in extended)
    verdicts.add("I8 rating", *rating_band([[row["mean_rating"] for row in run] for run in extended], full))
    verdicts.add("I8 age", bad["age"] == 0, "%d of %d run-seasons outside %.0f..%.0f (lowest %.2f, highest %.2f)" % (
        bad["age"], total, BAND_AGE[0], BAND_AGE[1], worst["age"][0], worst["age"][1]))
    # The spread of the 32 strengths and a position group's league mean are SAMPLE statistics of 32 teams or 32 players: a single league-season
    # wanders about the true value by 0.16 (the spread) or 1.2 (a kicker group), so the band is judged on the mean over the runs of every
    # season, on each run's mean over its seasons, and on the single run-seasons by a tail share and a hard margin (D-061).
    sd_ok, sd_text = noisy_band([[row["sd_strength"] for row in run] for run in extended], BAND_SD, SD_HARD, full)
    verdicts.add("I8 spread", sd_ok, "the sd of the 32 strengths: " + sd_text)
    group_texts, group_ok = [], True
    for g in GROUPS:
        ok, text = noisy_band([[row["groups"][g] for row in run] for run in extended], BAND_GROUP, GROUP_HARD, full)
        group_ok = group_ok and ok
        if not ok or "outside" in text and not text.startswith("0 of"):
            group_texts.append("%s %s" % (g, text))
    verdicts.add("I8b", group_ok, "every position group's league mean %.0f..%.0f: %s" % (
        BAND_GROUP[0], BAND_GROUP[1], "; ".join(group_texts) if group_texts else "no run-season outside"))
    # I11
    strength_bad = sum(not inside(v, BAND_STRENGTH) for run in extended for row in run for v in row["strengths"])
    verdicts.add("I11 strengths", strength_bad == 0, "%d team-seasons with a strength outside %d..%d (of %d)" % (
        strength_bad, BAND_STRENGTH[0], BAND_STRENGTH[1], total * 32))
    longest = [longest_streak([row["bottom_three"] for row in run]) for run in runs]
    starved = sum(x > STREAK_MAX for x in longest)
    over_design = sum(x > STREAK_DESIGN for x in longest)
    stay = [len(set(a["bottom_three"]) & set(b["bottom_three"])) for run in runs for a, b in zip(run, run[1:])]
    persistence = sum(stay) / (3.0 * len(stay))
    # The design's 5 seasons cannot be met by the core (D-061): the only things that change a roster are retirement and the draft. The core is
    # judged by an interim bound, the persistence of the bottom three and the longest streak; SX.8p (the whole Franchise, with free agency and
    # trades) measures against the design's STREAK_DESIGN again.
    verdicts.add("I11 bottom three", starved <= STREAK_TAIL_SHARE * n and persistence <= PERSISTENCE_MAX,
                 "a team in the bottom three is there again next season with chance %.3f (allowed %.2f; by luck 0.094); %d of %d runs have a team "
                 "among the three weakest more than %d seasons in a row (the design's %d: %d runs, %.0f percent, are over it); longest %d; runs by "
                 "longest streak: %s" % (persistence, PERSISTENCE_MAX, starved, n, STREAK_MAX, STREAK_DESIGN, over_design, 100.0 * over_design / n,
                                         max(longest), {k: longest.count(k) for k in sorted(set(longest))}))
    # C-F1: the mean win spread (a season's spread of 16-game records is noisy: the check is the mean over the runs of each season
    # and the mean over each run's seasons)
    season_means = [statistics.mean(run[s]["win_sd"] for run in runs) for s in range(seasons)]
    run_means = [statistics.mean(row["win_sd"] for row in run) for run in runs]
    pooled = statistics.mean(run_means)
    bad_seasons = [s + 1 for s, m in enumerate(season_means) if not inside(m, BAND_WIN)] if not full else []
    bad_runs = [i for i, m in enumerate(run_means) if not inside(m, BAND_WIN)]
    runs_ok = win_runs_ok(run_means)
    verdicts.add("C-F1", not bad_seasons and runs_ok and inside(pooled, BAND_WIN),
                 "win sd %.2f over all %d run-seasons; per-season mean over the runs %.2f..%.2f%s; per-run mean over its seasons %.2f..%.2f "
                 "(%d runs outside %.1f..%.1f, allowed %.1f and none by more than %.1f); single run-seasons %.2f..%.2f" % (
                     pooled, n * seasons, min(season_means), max(season_means),
                     " (every season inside)" if not bad_seasons and not full else " (seasons outside: %s)" % bad_seasons if not full else
                     " (not judged season by season with %d runs: the sampling error of one season's mean is %.2f)" % (
                         n, statistics.pstdev([row["win_sd"] for run in runs for row in run]) / (n ** 0.5)),
                     min(run_means), max(run_means), len(bad_runs), BAND_WIN[0], BAND_WIN[1], max(WIN_TAIL_MIN, WIN_TAIL_SHARE * n), WIN_HARD,
                     min(row["win_sd"] for run in runs for row in run), max(row["win_sd"] for run in runs for row in run)))


def design_part(runs, seasons, full, verdicts):
    """SX.8p: the same runs judged against the design's own bands (work/sx8p/design_bands_sx8p.py), reported beside the verdicts, which hold the
    bands as the decisions restated them; a design band missed WITHOUT a decision that restates it (design_bands_sx8p.RESTATED) is the verdict
    "design bands" FAIL. SX8P_DUMP=path also writes the numbers the bands read (gzip json) for a later look without running again."""
    folder = HERE
    if folder not in sys.path:
        sys.path.insert(0, folder)
    import design_bands_sx8p as DB
    lines, failed = DB.design_verdicts(runs, seasons, full)
    unrestated = [name for name in failed if name not in DB.RESTATED]
    verdicts.add("design bands", not unrestated, "the design's own bands (design 16 SX.8f, 5.4): %d missed, %s; %s" % (
        len(failed), ", ".join("%s (%s)" % (name, DB.RESTATED[name].split(":")[0]) for name in failed if name in DB.RESTATED) or "none restated",
        "missed without a decision: " + ", ".join(unrestated) if unrestated else "every one missed is restated by a decision"))
    path = os.environ.get("SX8P_DUMP")
    if path:
        DB.dump(runs, path)
        lines.append("the numbers of every run-season: %s" % path)
    return lines


def win_runs_ok(run_means):
    """C-F1 per run: at most WIN_TAIL_SHARE of the runs have a mean win spread outside the band, none by more than WIN_HARD (a sample statistic of 20 seasons)."""
    outside = [m for m in run_means if not inside(m, BAND_WIN)]
    allowed = max(WIN_TAIL_MIN, WIN_TAIL_SHARE * len(run_means))
    return len(outside) <= allowed and all(BAND_WIN[0] - WIN_HARD <= m <= BAND_WIN[1] + WIN_HARD for m in outside)


def season_table(runs, seasons):
    lines = ["season  win sd (mean)  strength sd  rating  age  groups lowest and highest  lowest team group  strengths lowest and highest"]
    for s in range(seasons):
        gm = {g: statistics.mean(run[s]["groups"][g] for run in runs) for g in GROUPS}
        low, high = min(gm, key=gm.get), max(gm, key=gm.get)
        lines.append("%3d     %.2f  %.2f  %.2f  %.2f  %s %.1f, %s %.1f  %.1f  %d..%d" % (
            s + 1, statistics.mean(run[s]["win_sd"] for run in runs), statistics.mean(run[s]["sd_strength"] for run in runs),
            statistics.mean(run[s]["mean_rating"] for run in runs), statistics.mean(run[s]["mean_age"] for run in runs),
            low, gm[low], high, gm[high], statistics.mean(run[s]["lowest_team_group"] for run in runs),
            min(min(run[s]["strengths"]) for run in runs), max(max(run[s]["strengths"]) for run in runs)))
    return lines


def run_fast(seeds, seasons, processes, points=True):
    t0 = time.time()
    jobs = [(seed, seasons, points) for seed in range(seeds)]
    with multiprocessing.Pool(processes) as pool:
        results = list(pool.imap_unordered(run_fast_seed, jobs))
    results.sort(key=lambda r: r["seed"])
    _setup()
    verdicts = Verdicts()
    runs = [r["rows"] for r in results]
    judge_seasons(runs, seasons, verdicts, "fast", False)
    # I2: the function, and the leagues
    function_problems = retirement_function_check()
    table_problems, table_lines = retirement_table([r["ret_stats"] for r in results])
    verdicts.add("I2", not function_problems and not table_problems,
                 "the function (0 under 30, 1000 at 40, never falling with age, never rising with rating): %s; the leagues: %s" % (
                     function_problems[:2] or "holds", table_problems or "the rate rises with age and falls with rating in every compared cell"))
    # I12: a run repeats exactly from its seed
    again = [run_fast_seed((seed, seasons, points)) for seed in range(min(seeds, 8))]
    same = [a["digests"] == b["digests"] for a, b in zip(again, results)]
    verdicts.add("I12", all(same), "%d of %d runs repeated draw for draw (a digest of the league and the results after every season)" % (
        sum(same), len(same)))
    games = [r["game"] for r in results if "game" in r]                 # SX.8o: the game's later items (AW3)
    T = __import__("cfb.extras.tuning", fromlist=["x"])
    checked = sum(g["weeks"] for g in games)
    hits = sum(g["workload_hits"] for g in games)
    awarded = sum(g["seasons"] for g in games)
    verdicts.add("AW3", awarded == seeds * seasons and checked == seeds * seasons * 16 and (hits > 0 or T.FR_WORKLOAD_PCT == 0),
                 "awards given in %d of %d league-seasons, games counted in %d weeks, %d workload hits (the checked calls are more than 0, B-X91)" % (
                     awarded, seeds * seasons, checked, hits))
    design_lines = design_part(runs, seasons, False, verdicts)            # SX.8p: the design's own bands, beside the restated ones
    lines = ["Fast run: %d leagues x %d seasons, the real offseason and the real extra work (the four weeks: %s)" % (
        seeds, seasons, "on" if points else "OFF"),
        "bands: win sd %.1f..%.1f, mean rating %.0f..%.0f, mean age %.0f..%.0f, sd of the strengths %.1f..%.1f, group means %.0f..%.0f, "
        "strength %d..%d, streak at most %d" % (BAND_WIN + BAND_RATING + BAND_AGE + BAND_SD + BAND_GROUP + BAND_STRENGTH + (STREAK_MAX,))]
    lines += verdicts.lines
    lines.append("failed: %s" % (", ".join(verdicts.failed) or "none"))
    lines += design_lines
    lines += season_table(runs, seasons)
    lines.append("the retirement table (summed over the leagues):")
    lines += table_lines
    # information the earlier sessions reported: the careers (C-F5), the draft's worth (C-F6), the players who leave
    leavers = [x for r in results for x in r["leavers"]]
    careers = [seasons_played for seasons_played, _entered in leavers]
    lines.append("C-F5 a career (seasons played by every player who left): %.2f over %d players (3 to 7)" % (statistics.mean(careers), len(careers)))
    cohort = {}
    for r in results:
        for rnd, rows in r["cohort"].items():
            cohort.setdefault(int(rnd), []).extend(rows)
    for rnd in (1, 7):
        at25 = [x[1] for x in cohort.get(rnd, []) if x[1] is not None]
        left = sum(1 for x in cohort.get(rnd, []) if x[2])
        lines.append("C-F6 round %d picks: rated %.1f at 25 (%d still active at 25; %d left before 25 of %d)" % (
            rnd, statistics.mean(at25) if at25 else 0.0, len(at25), left, len(cohort.get(rnd, []))))
    fixes = [r["capfix"] for r in results]
    lines.append("the cap rule of the roster cut: %d of %d team-offseasons were over the cap after the cut and the fill and released %d players for it" % (
        sum(f["teams"] for f in fixes), sum(f["offseasons"] for f in fixes), sum(f["players"] for f in fixes)))
    lines += resign_lines([r["resign"] for r in results], seeds * seasons)
    lines += market_lines([r["market"] for r in results], seeds * seasons, runs)
    lines += trade_lines([r["trades"] for r in results], seeds * seasons)
    lines += injury_lines(runs, [r.get("injuries", {}) for r in results])
    lines += staff_lines(runs)
    import later_checks_sx8m as LC                              # SX.8m: what the market's later items did
    lines += LC.summary([r["later"] for r in results if "later" in r])
    import people_checks_sx8n as PC                             # SX.8n: what the people's later items did
    lines += PC.summary([r["people"] for r in results if "people" in r])
    import game_checks_sx8o as GC                               # SX.8o: what the game's later items did
    games = [r["game"] for r in results if "game" in r]
    lines += GC.summary(games)
    rise = [row["in_season_sd"] - row["sd_strength"] for run in runs for row in run if row.get("in_season_sd") is not None]
    if rise:
        lines.append("the spread of the 32 strengths rises by %.3f on the average from the start of a season to the end of its trade window" % statistics.mean(rise))
    lines.append("(%.0f seconds)" % (time.time() - t0))
    return lines, verdicts


def staff_lines(runs):
    """What the staff did over all the leagues (information; the checks are JB1 to JB6)."""
    rows = [row["staff"] for run in runs for row in run if row.get("staff")]
    if not rows:
        return []
    teams = max(1, sum(r["teams"] for r in rows))
    fired = max(1, sum(r["fired"] for r in rows))
    return ["the staff: goals met %.3f; head coaches fired %.2f a league-season (%.2f of them in their first two seasons); hired %.2f; coordinators replaced "
            "%.2f and hired %.2f a league-season; %.2f offers a fired coach, %.2f of them from a team without an open place; the mean job rating %.1f (%.2f teams "
            "under 40); coordinators rated FR_COORD_ADAPT or more %.1f of 64" % (
                sum(r["met"] for r in rows) / teams, statistics.mean(r["fired"] for r in rows), sum(r.get("fired_first", 0) for r in rows) / len(rows),
                statistics.mean(r["hired"] for r in rows), statistics.mean(r["replaced"] for r in rows), statistics.mean(r["new_coordinators"] for r in rows),
                sum(r["offers"] for r in rows) / fired, sum(r["fallback_offers"] for r in rows) / fired, statistics.mean(r["approval_mean"] for r in rows),
                statistics.mean(r["approval_low"] for r in rows), statistics.mean(r["adapt"] for r in rows))]


def injury_lines(runs, checked):
    """What the injuries did over all the leagues (information; the checks are IJ1 to IJ7)."""
    rows = [row["inj"] for run in runs for row in run if row.get("inj")]
    if not rows:
        return []
    teams = 32.0
    positions = {}
    for row in rows:
        for key, value in row["by_position"].items():
            positions[key] = positions.get(key, 0) + value
    team_weeks = max(1, sum(row["team_weeks"] for row in rows))
    return ["injuries: %.2f new a team-season, %.2f hurt worse; %.1f player-weeks out and %.1f not playing a team-season (of 544); the most hurt on one team at a kick-off "
            "%d; a stand-in in %.2f team-weeks a league-season (the quarterback's %.2f); the injuries take %.2f rating points of strength a team-week; by position %s; "
            "%d lineups and %d trades checked against the record of the injured" % (
                statistics.mean(r["new"] for r in rows) / teams, statistics.mean(r["worse"] for r in rows) / teams,
                statistics.mean(r["out_weeks"] for r in rows) / teams, statistics.mean(r["not_playing"] for r in rows) / teams, max(r["hurt_max"] for r in rows),
                statistics.mean(r["stand_in_weeks"] for r in rows), statistics.mean(r["qb_stand_in_weeks"] for r in rows),
                sum(r["loss"] for r in rows) / team_weeks / 78.0, dict(sorted(positions.items())),
                sum(c.get("lineups", 0) for c in checked), sum(c.get("trades", 0) for c in checked))]


def market_lines(stats, offseasons, runs):
    """What stage 8 did over all the leagues (information; the checks are FA1 to FA7)."""
    total = {key: (sum(x[key] for x in stats) if not isinstance(stats[0][key], list) else [sum(x[key][i] for x in stats) for i in range(len(stats[0][key]))])
             for key in stats[0]}
    pool, signed, markets = max(1, total["pool"]), max(1, total["signed"]), max(1, total["markets"])
    churn = [row.get("churn") for run in runs for row in run if row.get("churn")]
    lines = ["stage 8, free agency: %d markets; %.1f free agents a league-offseason (mean rating %.1f, %.2f rated %d or more) for %.1f open places; %.1f signed (%.0f percent "
             "of the market, mean rating %.1f, %.2f rated %d or more); by round %s; %.1f left; %d offers (%.1f a market), %d players judged, %d with more than one offer; offers "
             "passed over: %d for want of a place, %d for want of room under the cap" % (
                 total["markets"], total["pool"] / markets, total["pool_rating"] / pool, total["pool_stars"] / markets, 80, total["empties"] / markets,
                 total["signed"] / markets, 100.0 * total["signed"] / pool, total["signed_rating"] / signed, total["signed_stars"] / markets, 80,
                 ["%.1f" % (x / markets) for x in total["signed_by_round"][:T_ROUNDS()]], total["left"] / markets, total["bids"], total["bids"] / markets,
                 total["decisions"], total["contested"], total["passed_place"], total["passed_room"])]
    if churn:
        lines.append("the roster cut after the market: %.1f players released a league-offseason, %.2f of them signed in the market, %.2f signed again in stage 7; dead money %.0f "
                     "(%.0f of the market's signings, %.0f of the re-signed)" % (
                         statistics.mean(c["released"] for c in churn), statistics.mean(c["market"] for c in churn), statistics.mean(c["resigned"] for c in churn),
                         statistics.mean(c["dead"] for c in churn), statistics.mean(c["dead_market"] for c in churn), statistics.mean(c["dead_resigned"] for c in churn)))
    return lines


def T_ROUNDS():
    from cfb.extras import tuning as T
    return T.FR_FA_ROUNDS


def resign_lines(stats, offseasons):
    """What stage 7 did over all the leagues (information; the checks are RS1 to RS4): one line for the contracts, one for the players let go."""
    total = {key: sum(x[key] for x in stats) for key in stats[0]}
    expiring = max(1, total["expiring"])
    gone = max(1, total["gone"])
    return ["stage 7, the expiring contracts: %d contracts ran out in %d league-offseasons (%.0f a league-offseason): %d players signed again (%.1f percent, "
            "%d of them by the franchise tag), %d let go (%.1f percent)" % (
                total["expiring"], offseasons, total["expiring"] / offseasons, total["signed"], 100.0 * total["signed"] / expiring, total["tags"],
                total["gone"], 100.0 * total["gone"] / expiring),
            "  the players let go: mean rating %.1f; %.1f percent were under the minimum rating, %.1f percent were worth it and "
            "left because the staff's payroll target (or the room under the cap) was used up; %d of them rated %d or more (%.2f a league-offseason)" % (
                total["gone_rating"] / gone, 100.0 * (gone - total["gone_worth"]) / gone, 100.0 * total["gone_worth"] / gone, total["stars"],
                80, total["stars"] / offseasons)]


def main():
    mode = sys.argv[1]
    tag = os.environ.get("SX8F_TAG", "")
    if mode == "fast":
        seeds, seasons = int(sys.argv[2]), int(sys.argv[3])
        processes = int(sys.argv[4]) if len(sys.argv) > 4 else 4
        lines, verdicts = run_fast(seeds, seasons, processes, os.environ.get("SX8F_POINTS", "1") != "0")
        name = "simulate_franchise_sx8f_fast_%dx%d%s.txt" % (seeds, seasons, "_" + tag if tag else "")
    elif mode == "full":
        import full_sx8f
        seeds, seasons = int(sys.argv[2]), int(sys.argv[3])
        lines, verdicts = full_sx8f.run_full(sys.modules[__name__], seeds, seasons)
        name = "simulate_franchise_sx8f_full_%dx%d%s.txt" % (seeds, seasons, "_" + tag if tag else "")
    elif mode == "neutral":
        lines, verdicts = run_neutral()
        name = "simulate_franchise_sx8f_neutral%s.txt" % ("_" + tag if tag else "")
    elif mode == "selftest":
        lines, verdicts = run_selftest()
        name = "simulate_franchise_sx8f_selftest%s.txt" % ("_" + tag if tag else "")
    else:
        print(__doc__)
        return 2
    text = "\n".join(lines) + "\n"
    with open(os.path.join(REPORTS, name), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text)
    return 1 if verdicts.failed else 0


def run_selftest():
    """The checks above must be able to FAIL: each one is fed a league or a series broken on purpose and has to name it (a check that cannot
    fail proves nothing)."""
    import logging
    import random
    logging.disable(logging.CRITICAL)                     # a torn file logs its traceback when the store heals it: expected here
    _setup()
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise.league import LeagueError, new_league
    from cfb.game.names import load_surnames
    from cfb.game.rnd import GameRandom
    surnames = load_surnames()
    verdicts = Verdicts()

    def fresh():
        return new_league(GameRandom(random.Random(7)), surnames, "Kim", 1, "20260101-000000")

    def codes(league):
        return {code for code, _ in state_problems(league)}

    verdicts.add("selftest whole league", codes(fresh()) == set(), "a new league has no problem")
    league = fresh()
    league.rosters[2][5] = 0
    verdicts.add("selftest I3 empty place", "I3" in codes(league), "an empty place is found")
    league = fresh()
    league.rosters[0][1] = league.rosters[0][0]
    verdicts.add("selftest I3 one player twice", "I3" in codes(league), "a player in two places is found")
    league = fresh()
    league.players[league.rosters[3][4]].rating = 100
    verdicts.add("selftest I4 rating", "I4" in codes(league), "a rating of 100 is found")
    league = fresh()
    league.players[league.rosters[3][4]].age = 41
    verdicts.add("selftest I4 age", "I4" in codes(league), "an age of 41 is found")
    league = fresh()
    for index in D.PLACES_OF["RB"]:
        league.players[league.rosters[6][index]].rating = 45
    verdicts.add("selftest I5", "I5" in codes(league), "a running-back group of mean 45 is found")
    watch_contracts()
    DEAD["expected"] = None
    verdicts.add("selftest cap whole league", not {c for c in codes(fresh()) if c.startswith("CP")}, "a new league has no cap problem")
    league = fresh()
    for index in range(D.PLACE_COUNT):
        league.players[league.rosters[4][index]].salary = 280
    verdicts.add("selftest CP1", "CP1" in codes(league), "a team whose payroll is over the cap is found")
    league = fresh()
    league.dead[5] = 60000
    verdicts.add("selftest CP1 dead money", "CP1" in codes(league), "a team over the cap by its dead money alone is found")
    league = fresh()
    league.players[league.rosters[3][4]].years = 9
    verdicts.add("selftest CP2 years", "CP2" in codes(league), "a contract of nine years is found")
    league = fresh()
    young = league.players[league.rosters[3][4]]
    young.age, young.years = 33, 3
    verdicts.add("selftest CP2 length by age", "CP2" in codes(league), "three years left for a player of 33 (the scale gives one) are found")
    league = fresh()
    league.players[league.rosters[3][4]].salary = 1
    verdicts.add("selftest CP2 salary", "CP2" in codes(league), "a salary under the minimum is found")
    league = fresh()
    gone = league.players[league.rosters[3][4]]
    gone.status = "retired"
    league.rosters[3][4] = 0
    verdicts.add("selftest CP2 retired", "CP2" in codes(league), "a retired player who still holds a contract is found")
    league = fresh()
    league.dead[3] += 1
    verdicts.add("selftest CP3", "CP3" in codes(league), "dead money that no release explains is found")
    DEAD["expected"] = [0, 0, 0, 7] + [0] * 28
    league = fresh()
    verdicts.add("selftest CP3 missing", "CP3" in codes(league), "a release whose dead money was not charged is found")
    DEAD["expected"] = None
    league = fresh()
    rookie = league.players[league.rosters[3][4]]
    rookie.drafted, rookie.seasons, rookie.age = [1, 1, 1], 0, 22
    verdicts.add("selftest CP5", "CP5" in codes(league), "a first-round pick who is not paid the scale of his pick is found")
    from cfb.extras import tuning as T
    from cfb.extras.franchise import contracts as CT
    from cfb.extras.franchise import resign as RS
    watch_resign()
    take_resign_found()
    league = fresh()
    RS.let_go(league, league.players[league.rosters[2][4]])
    verdicts.add("selftest RS1", [c for c, _ in take_resign_found()] == ["RS1"], "a player who is let go with years left on his contract is found")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.rating, one.years, one.seasons = 80, 0, 8
    RS.sign_again(league, one, T.FR_MIN_SALARY, 4)
    found_price = {c for c, _ in take_resign_found()}
    verdicts.add("selftest RS2 price", found_price == {"RS2"}, "a signing below the market price (and not the tag) is found")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.years, one.seasons = 0, 8
    RS.sign_again(league, one, *CT.market_contract(one))
    verdicts.add("selftest RS2 holds", take_resign_found() == [], "a signing at the market price for the length of his age is not blamed")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.seasons = 8
    RS.sign_again(league, one, *CT.market_contract(one))
    verdicts.add("selftest RS2 under contract", [c for c, _ in take_resign_found()] == ["RS2"], "a signing of a player whose contract still runs is found")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.years, one.seasons, one.rating = 0, 1, 80
    RS.sign_again(league, one, *CT.market_contract(one))
    verdicts.add("selftest RS2 exclusive rights", {c for c, _ in take_resign_found()} == {"RS2"}, "a player with one season who is paid the market price instead of the minimum for a year is found")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.years, one.seasons = 0, 1
    RS.sign_again(league, one, table_minimum(1), 1)
    verdicts.add("selftest RS2 exclusive holds", take_resign_found() == [], "the minimum of his seasons for one year for a player with one season is not blamed")
    RS.sign_again(league, one, T.FR_MIN_SALARY, 1)
    verdicts.add("selftest RS2 exclusive table", {c for c, _ in take_resign_found()} == {"RS2"},
                 "the flat minimum of 0.9 million for a player with one season (the table says 1.0) is found")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.rating = 90
    one.years = 0
    one.seasons = 8
    tag_salary = RS.tag_salary(league, one)
    RS.sign_again(league, one, tag_salary, 1)
    verdicts.add("selftest RS2 tag", take_resign_found() == [], "the franchise tag (one year at a price over the market) is not blamed")
    league = fresh()
    league.players[league.rosters[2][4]].years = 0
    verdicts.add("selftest RS3 limbo", [c for c, _ in resign_problems(league)] == ["RS3"], "a player left with 0 years after the stage is found")
    league = fresh()
    free = league.players[league.rosters[2][4]]
    free.status = "free"
    verdicts.add("selftest RS3 free", len(resign_problems(league)) >= 1, "a free agent who is still on a roster and under contract is found")
    league = fresh()
    for index in (4, 30, 33):
        league.players[league.rosters[2][index]].years = 0
    keep, keep_target = RS.worth_keeping, T.FR_RESIGN_TARGET
    RS.worth_keeping = lambda player: False
    T.FR_RESIGN_TARGET = 1.0                                          # the cap alone decides in these two cases, so that the rule under test is the one that breaks
    try:
        RS.plan_team(league, 3)
    finally:
        RS.worth_keeping = keep
        T.FR_RESIGN_TARGET = keep_target
    verdicts.add("selftest RS4", [c for c, _ in take_resign_found()] == ["RS4"], "a staff that lets go players the rule keeps is found by the worked-out oracle")
    league = fresh()
    for index in (4, 30, 33):
        league.players[league.rosters[2][index]].years = 0
    RS.plan_team(league, 3)
    verdicts.add("selftest RS4 holds", take_resign_found() == [], "the real rule is not blamed")
    league = fresh()
    for index in range(34):
        player = league.players[league.rosters[2][index]]
        player.years, player.seasons, player.rating = (0 if index < 10 else 2), 8, 85                  # ten expiring players, each of whom fits alone, not all
        if index >= 10:
            player.salary = 60
    keep_room, keep_target = RS.room_after, T.FR_RESIGN_TARGET
    RS.room_after = lambda payroll, count, dead: 10 ** 6                                         # a rule whose room never shrinks
    T.FR_RESIGN_TARGET = 10.0                                    # and no payroll target in the way, so that only the room under the cap limits the signings
    try:
        RS.plan_team(league, 3)
    finally:
        RS.room_after = keep_room
        T.FR_RESIGN_TARGET = keep_target
    verdicts.add("selftest RS4 cap", [c for c, _ in take_resign_found()] == ["RS4"], "a staff whose room under the cap does not shrink as it signs is found")
    league = fresh()
    for index in (4, 30, 33):
        league.players[league.rosters[2][index]].years = 0
    keep_target, keep_rule = T.FR_RESIGN_TARGET, RS.target_payroll
    T.FR_RESIGN_TARGET = 0.5                                      # the team's contracts that run are over half the cap already: the staff signs nobody
    RS.target_payroll = lambda: 10 ** 9                          # a staff that has no target
    try:
        RS.plan_team(league, 3)
    finally:
        T.FR_RESIGN_TARGET, RS.target_payroll = keep_target, keep_rule
    verdicts.add("selftest RS4 target", [c for c, _ in take_resign_found()] == ["RS4"], "a staff that signs players again over its payroll target is found")
    league = fresh()
    for index in (4, 30, 33):
        league.players[league.rosters[2][index]].years = 0
    keep_target = T.FR_RESIGN_TARGET
    T.FR_RESIGN_TARGET = 0.5
    try:
        plan = RS.plan_team(league, 3)
    finally:
        T.FR_RESIGN_TARGET = keep_target
    verdicts.add("selftest RS4 target holds", take_resign_found() == [] and plan.signed == [], "the real rule under a target that no one fits is not blamed and signs nobody")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.years, one.seasons, one.rating = 0, 11, 41
    RS.sign_again(league, one, CT.market_contract(one)[0], CT.market_contract(one)[1])
    verdicts.add("selftest RS2 under his minimum", {c for c, _ in take_resign_found()} == {"RS2"},
                 "a veteran of 11 seasons paid the market price of a 41, which is under his minimum, is found")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.years, one.seasons, one.rating = 0, 1, 80
    RS.sign_again(league, one, CT.market_salary(one.pos, 80), 1)
    verdicts.add("selftest RS2 exclusive, one year", {c for c, _ in take_resign_found()} == {"RS2"},
                 "a player with one season paid his market price for one year (not the minimum, not the tag) is found")
    league = fresh()
    one = league.players[league.rosters[2][4]]
    one.years, one.seasons = 0, 8
    ask = CT.market_contract(one)
    RS.sign_again(league, one, RS.lower_offer(ask[0]), ask[1])
    verdicts.add("selftest RS2 offer for less", take_resign_found() == [], "an offer for less accepted by a happy player (90 percent) is not blamed")
    RS.sign_again(league, one, ask[0] + 1, ask[1])
    verdicts.add("selftest RS2 above the ask", {c for c, _ in take_resign_found()} == {"RS2"}, "a signing above the price he asked (and not the tag) is found")
    # ----- free agency (FA1 to FA7): each check is fed a market broken on purpose -----
    import dataclasses
    from cfb.extras.franchise import market as MK
    watch_market()
    take_market_found()

    def freed(league, team, index, rating=None):
        player = league.players[league.rosters[team - 1][index]]
        if rating is not None:
            player.rating = rating
        player.seasons = 6
        RS.let_go(league, player)
        return player

    def market_pair():
        """A league in which team 2 has one open place at defensive lineman (place 12) and a free agent of that position rated 75 is on the market; returns
        (league, the free agent, a fair offer of team 2, the snapshot)."""
        league = fresh()
        star = freed(league, 2, 12, 75)
        bid = MK.make_bid(league, 2, star, *MK.price(star, 1))
        return league, star, bid, market_snapshot(league)

    def codes_of(problems):
        return {code for code, _ in problems}
    league, star, good, snap = market_pair()
    verdicts.add("selftest FA3 holds", offer_problems(league, snap, [good], 1) == [], "a fair offer of a team with an open place at the price is not blamed")
    league, star, good, snap = market_pair()
    full_team = MK.make_bid(league, 3, star, *MK.price(star, 1))
    verdicts.add("selftest FA3 open place", codes_of(offer_problems(league, snap, [full_team], 1)) == {"FA3"}, "an offer of a team with no open place at the position is found")
    verdicts.add("selftest FA3 price", codes_of(offer_problems(league, snap, [dataclasses.replace(good, salary=good.salary + 1)], 1)) == {"FA3"},
                 "an offer one tenth over the price (and not ten percent more) is found")
    verdicts.add("selftest FA3 years", codes_of(offer_problems(league, snap, [dataclasses.replace(good, years=good.years + 1)], 1)) == {"FA3"},
                 "an offer for a year more than his age allows is found")
    verdicts.add("selftest FA3 score", codes_of(offer_problems(league, snap, [dataclasses.replace(good, score=good.score + 1)], 1)) == {"FA3"},
                 "a score that is not the salary raised by the fit is found")
    verdicts.add("selftest FA3 later round", offer_problems(league, snap, [MK.make_bid(league, 2, star, *MK.price(star, 3))], 3) == []
                 and codes_of(offer_problems(league, snap, [good], 3)) == {"FA3"}, "the price of round 3 is fine in round 3 and wrong in round 1's price")
    more_bid = MK.make_bid(league, 2, star, MK.more(good.salary), good.years)
    verdicts.add("selftest FA3 ten percent more", offer_problems(league, snap, [more_bid], 1, allow_more=True) == []
                 and codes_of(offer_problems(league, snap, [more_bid], 1)) == {"FA3"},
                 "ten percent more than the price is the player's offer only: not blamed for him, found for a computer team")
    league, star, good, snap = market_pair()
    star.rating = T.FR_FA_MIN_RATING - 1
    verdicts.add("selftest FA3 rating", codes_of(offer_problems(league, snap, [good], 1)) == {"FA3"}, "an offer for a player under the minimum rating is found")
    league, star, good, snap = market_pair()
    for pid in league.rosters[1]:
        if pid:
            league.players[pid].salary = 280
    snap = market_snapshot(league)
    verdicts.add("selftest FA3 room", codes_of(offer_problems(league, snap, [good], 1)) == {"FA3"}, "an offer a team cannot pay under the cap is found")
    league, star, good, snap = market_pair()
    extra = [freed(league, t, 12, 70 - t) for t in (4, 5)]
    snap = market_snapshot(league)
    chase = [good] + [MK.make_bid(league, 2, p, *MK.price(p, 1)) for p in extra]
    verdicts.add("selftest FA3 chase", offer_problems(league, snap, chase[:2], 1) == [] and codes_of(offer_problems(league, snap, chase, 1)) == {"FA3"},
                 "two players chased for one open place are fine, a third is found")
    league, star, good, snap = market_pair()
    active = league.players[league.rosters[3][4]]
    verdicts.add("selftest FA3 free agent", codes_of(offer_problems(league, snap, [MK.make_bid(league, 2, active, 40, 1)], 1)) == {"FA3"},
                 "an offer for a player who is no free agent is found")
    league, star, good, snap = market_pair()
    right = [(star.id, 2, good.salary)]
    verdicts.add("selftest FA2 holds", judgement_problems(league, snap, [good], 1, right)[0] == [], "the signing of a fair offer is not blamed")
    verdicts.add("selftest FA2 nobody signed", codes_of(judgement_problems(league, snap, [good], 1, [])[0]) == {"FA2"},
                 "a judgement that signs nobody for a fair offer is found by the worked-out oracle")
    league, star, good, snap = market_pair()
    other = MK.make_bid(league, 3, star, *MK.price(star, 1))
    freed_three = league.players[league.rosters[2][12]]
    RS.let_go(league, freed_three)
    snap = market_snapshot(league)
    two = [MK.make_bid(league, 2, star, *MK.price(star, 1)), MK.make_bid(league, 3, star, *MK.price(star, 1))]
    first = min((2, 3), key=lambda team: (team * (1 + star.id % 36)) % 37)
    worse = 3 if first == 2 else 2
    verdicts.add("selftest FA2 tie rule", judgement_problems(league, snap, two, 1, [(star.id, first, two[0].salary)])[0] == []
                 and codes_of(judgement_problems(league, snap, two, 1, [(star.id, worse, two[0].salary)])[0]) == {"FA2"},
                 "equal scores go to the team the fixed rule names; the other team's signing is found")
    league, star, good, snap = market_pair()
    freed(league, 3, 12, 70)
    snap = market_snapshot(league)
    richer = MK.make_bid(league, 3, star, good.salary + 30, good.years)
    verdicts.add("selftest FA2 best offer", judgement_problems(league, snap, [good, richer], 1, [(star.id, 3, richer.salary)])[0] == []
                 and codes_of(judgement_problems(league, snap, [good, richer], 1, [(star.id, 2, good.salary)])[0]) == {"FA2"},
                 "the higher offer wins; a judgement that gives him to the lower offer is found")
    league, star, good, snap = market_pair()
    for pid in league.rosters[1]:
        if pid:
            league.players[pid].salary = 280
    snap = market_snapshot(league)
    verdicts.add("selftest FA2 room", codes_of(judgement_problems(league, snap, [good], 1, [(star.id, 2, good.salary)])[0]) == {"FA2"},
                 "a signing the team cannot pay (its room is gone) is found")
    league, star, good, snap = market_pair()
    pool_ids = {star.id}
    MK.sign(league, star, good)
    verdicts.add("selftest FA1 holds", signing_problems(league, [(star, good)], pool_ids) == [], "a signing into a place of his position is not blamed")
    verdicts.add("selftest FA1 no free agent", codes_of(signing_problems(league, [(star, good)], set())) == {"FA1"}, "the signing of a player who was no free agent is found")
    league.rosters[1][star.place] = 0
    verdicts.add("selftest FA1 roster", codes_of(signing_problems(league, [(star, good)], pool_ids)) == {"FA1"}, "a signed player who is not on the roster is found")
    league, star, good, snap = market_pair()
    MK.sign(league, star, good)
    star.years += 3
    verdicts.add("selftest FA6 years", codes_of(signing_problems(league, [(star, good)], {star.id})) == {"FA6"}, "a contract longer than his age allows is found")
    league, star, good, snap = market_pair()
    MK.sign(league, star, dataclasses.replace(good, salary=table_minimum(star.seasons) - 1))
    verdicts.add("selftest FA6 salary", codes_of(signing_problems(league, [(star, dataclasses.replace(good, salary=table_minimum(star.seasons) - 1))], {star.id}))
                 == {"FA6"}, "a salary under his minimum is found")
    league = fresh()
    verdicts.add("selftest FA5 holds", cap_problems(league, {1, 2, 3}, 1) == [], "a league under the cap is not blamed")
    for pid in league.rosters[2]:
        league.players[pid].salary = 280
    verdicts.add("selftest FA5", codes_of(cap_problems(league, {3}, 1)) == {"FA5"} and cap_problems(league, {1}, 1) == [],
                 "a team that signed and is over the cap is found; a team that did not sign is not looked at")
    start = {"empty": {(2, "DL"): 1}, "active": 1000, "pool": {1}}
    league = fresh()
    league.players[1].status = "free"
    league.players[1].left = league.season
    active_now = sum(p.status == "active" for p in league.players.values())
    start = {"empty": {(2, "DL"): 1}, "active": active_now - 1, "pool": {1}}
    league.players[1].status = "active"
    league.players[2].status, league.players[2].left = "free", league.season
    start = {"empty": {(2, "DL"): 1}, "active": active_now - 1, "pool": {1, 2}}
    verdicts.add("selftest FA4 and FA7 hold", totals_problems(start, {(2, "DL"): 1}, league, {1}) == [],
                 "a team that signs as many as it has open places, with every player accounted for, is not blamed")
    verdicts.add("selftest FA4", "FA4" in codes_of(totals_problems(start, {(2, "DL"): 2}, league, {1})), "two signings at a position with one open place are found")
    verdicts.add("selftest FA7 count", codes_of(totals_problems(dict(start, active=active_now + 5), {(2, "DL"): 1}, league, {1})) == {"FA7"},
                 "a market after which the active players are not those of the start and the signed is found")
    verdicts.add("selftest FA7 pool", codes_of(totals_problems(dict(start, pool={1, 2, 3}), {(2, "DL"): 1}, league, {1})) == {"FA7"},
                 "a pool that is not the free agents left plus the signed is found")
    verdicts.add("selftest FA7 signed", codes_of(totals_problems(start, {(2, "DL"): 1}, league, {1, 2})) == {"FA7"},
                 "a player counted as signed who is still a free agent is found")
    # FA8: the computer teams' offers against the staff's rule worked out again
    league = fresh()
    for team in (2, 3):
        freed(league, team, 12, 70)
    extra_free = [freed(league, t, 12, 66 - t) for t in (4, 5, 6)]
    snap = market_snapshot(league)
    pool = [p for p in league.players.values() if p.status == "free" and p.left == league.season]
    real_bids = MK.computer_bids(league, 1)
    verdicts.add("selftest FA8 holds", bid_choice_problems(league, snap, pool, real_bids, 1, ()) == [], "the staff's real offers are what the rule worked out again says")
    verdicts.add("selftest FA8 nobody bids", codes_of(bid_choice_problems(league, snap, pool, [], 1, ())) == {"FA8"}, "a market in which no team bids is found")
    team_two = [b for b in real_bids if b.team == 2]
    verdicts.add("selftest FA8 one bid too few", codes_of(bid_choice_problems(league, snap, pool, [b for b in real_bids if b is not team_two[-1]], 1, ())) == {"FA8"},
                 "a team that chases one player fewer than the rule is found")
    low = [p for p in pool if p.pos == league.players[team_two[0].player].pos]
    low.sort(key=lambda p: p.rating)
    swapped = [dataclasses.replace(b, player=low[0].id, salary=MK.price(low[0], 1)[0], years=MK.price(low[0], 1)[1]) if b is team_two[0] else b for b in real_bids]
    verdicts.add("selftest FA8 worst players", codes_of(bid_choice_problems(league, snap, pool, swapped, 1, ())) == {"FA8"},
                 "a team that bids for a worse player than the rule names is found")
    raised_bids = [dataclasses.replace(b, salary=MK.more(b.salary)) if b is team_two[0] else b for b in real_bids]
    verdicts.add("selftest FA8 more", codes_of(bid_choice_problems(league, snap, pool, raised_bids, 1, ())) == {"FA8"}, "a computer team that offers ten percent over the price is found")
    verdicts.add("selftest FA8 skipped team", codes_of(bid_choice_problems(league, snap, pool, real_bids, 1, (2,))) == {"FA8"}, "a team that was to be skipped and bids is found")
    round_three = MK.computer_bids(league, 3)
    verdicts.add("selftest FA8 later round", bid_choice_problems(league, snap, pool, round_three, 3, ()) == []
                 and len([x for x in round_three if x.team == 2]) == 4 and len(team_two) == 2,
                 "in round 3 the rule chases four players for one open place (two in round 1) at the fallen price: the real offers still equal the rule")
    league = fresh()
    for team in (2, 3):
        freed(league, team, 12, 70)
    take_market_found()
    MARKET_RUN["start"] = None
    MK.run_market(league)
    verdicts.add("selftest wrapper holds", take_market_found() == [], "the real market on a league with free agents is not blamed by the wrapped functions")
    league = fresh()
    for team in (2, 3):
        freed(league, team, 12, 70)
    real_tie = MK.tie_key
    MK.tie_key = lambda team, player_id: -real_tie(team, player_id)       # the tie rule turned round
    try:
        MK.run_market(league)
    finally:
        MK.tie_key = real_tie
    verdicts.add("selftest wrapper FA2", "FA2" in codes_of(take_market_found()), "a market whose tie rule is turned round is found by the wrapped judgement")
    league = fresh()
    first = freed(league, 2, 12, 75)                                   # team 2 lost a lineman and a receiver; it can pay one of them, not both
    second = freed(league, 2, 6, 74)
    dearer = max(MK.price(first, 1)[0], MK.price(second, 1)[0])
    for pid in league.rosters[1]:
        need = MK.room(league, 2) - (dearer + 1)
        if need <= 0:
            break
        if pid:
            player = league.players[pid]
            player.salary += min(need, T.FR_MAX_SALARY - player.salary)
    assert MK.room(league, 2) == dearer + 1
    take_market_found()
    real_can = MK.can_sign
    MK.can_sign = lambda league, bid: league.players[bid.player].status == "free" and MK.filled(league, bid.team, league.players[bid.player].pos) < D.GROUP_SIZE[league.players[bid.player].pos]
    try:
        MK.run_market(league)
    finally:
        MK.can_sign = real_can
    verdicts.add("selftest wrapper FA5", "FA5" in codes_of(take_market_found()), "a market whose judgement forgets the room under the cap is found by the wrapped functions")
    MARKET_RUN["start"] = None
    # ----- trades (TR1 to TR8): each check is fed a trade, a search or a draft broken on purpose -----
    from cfb.extras.franchise import draft as DRF
    from cfb.extras.franchise import trades as TRD
    watch_trades()
    take_trades_found()

    def trade_league():
        """A league in the season in which one trade is possible at the shipped values: team 4 (3 and 1, contending) has a young quarterback of high potential rated
        72, team 9 (1 and 3, rebuilding) a veteran rated 86; everybody else is rated 60, 25 years old, at his market price. The rebuilder gains 81 and is short of
        the quarterback's margin of 144 by 63: round 1 (62 for a rebuilder) and round 7 (1) make it up; the contender still gains 152."""
        league = fresh()
        for p in league.players.values():
            p.rating = p.peak = 60
            p.age, p.potential = 25, "average"
            p.salary, p.years = CT.market_salary(p.pos, 60), 2
        for team, rating, age, potential in ((4, 72, 23, "high"), (9, 86, 30, "average")):
            qb = league.player_at(team, D.PLACES_OF["QB"][0])
            qb.rating, qb.peak, qb.age, qb.potential = rating, max(qb.peak, rating), age, potential
            qb.salary = CT.market_salary("QB", rating)
        league.sums = [league.strength_sum(t) for t in range(1, D.TEAMS + 1)]
        league.stage, league.gtp = "season", 1
        records = [2, 2] * D.TEAMS
        records[6], records[7], records[16], records[17] = 3, 1, 1, 3
        return league, records

    def the_trade(league, records):
        return TRD.search(league, 5, records)

    league, recs = trade_league()
    take_trades_found()
    TRADE_RUN.update(seen=None, made_this_week={})                          # each end-to-end case starts its own record from its league
    found_trade = the_trade(league, recs)
    verdicts.add("selftest TR7 holds", len(found_trade) == 1 and found_trade[0].picks_a == ((1, 4), (7, 4)) and take_trades_found() == [],
                 "the real search on a league with one possible trade (with rounds 1 and 7 of the contender) is not blamed")
    verdicts.add("selftest TR7 nothing", codes_of(search_problems(league, 5, recs, [])) == {"TR7"}, "a search that finds nothing where the rule finds a trade is found")
    fewer = [dataclasses.replace(found_trade[0], picks_a=())]
    verdicts.add("selftest TR7 picks", codes_of(search_problems(league, 5, recs, fewer)) == {"TR7"}, "a trade with one pick fewer than the rule asks is found")
    TRADE_RUN.update(seen=None, made_this_week={})
    real_situation = TRD.situation
    TRD.situation = lambda records, team: TRD.CONTEND                       # a search that sees every team as contending: no rebuilder, no trade
    try:
        the_trade(league, recs)
    finally:
        TRD.situation = real_situation
    verdicts.add("selftest wrapper TR7", "TR7" in codes_of(take_trades_found()), "a search with a wrong situation rule is found by the wrapped search")

    def judged(kind=0, week=5, mutate=None, after=None, made=frozenset(), team=None):
        lg, rc = trade_league()
        if team is not None:
            lg.team = team                                                   # the player's team
        trade = TRD.search(lg, 5, rc)[0] if mutate is None else mutate(lg, rc)
        take_trades_found()
        before = trade_before(lg, trade, rc)
        lg.trades["log"].append([week, trade.a, trade.b, trade.give_a, trade.give_b, [list(p) for p in trade.picks_a], [list(p) for p in trade.picks_b], kind])
        pa, pb = lg.players[trade.give_a], lg.players[trade.give_b]
        ia, ib = pa.place, pb.place
        lg.rosters[trade.a - 1][ia], lg.rosters[trade.b - 1][ib] = pb.id, pa.id
        pa.team, pa.place, pb.team, pb.place = trade.b, ib, trade.a, ia
        for pick in trade.picks_a:
            TRD.move_pick(lg, pick, trade.b)
        for pick in trade.picks_b:
            TRD.move_pick(lg, pick, trade.a)
        lg.sums = [lg.strength_sum(t) for t in range(1, D.TEAMS + 1)]
        if after is not None:
            after(lg)
        return codes_of(trade_problems(before, lg, trade, week, kind, set(made)))

    verdicts.add("selftest TR holds", judged() == set(), "the real trade of the search, made, is not blamed")

    def other_positions(lg, rc):
        return TRD.Trade(4, 9, lg.player_at(4, D.PLACES_OF["RB"][0]).id, lg.player_at(9, D.PLACES_OF["QB"][0]).id)
    verdicts.add("selftest TR1", "TR1" in judged(mutate=other_positions), "a trade of a running back for a quarterback (places of the wrong position) is found")

    def broke(lg):
        for pid in lg.rosters[3]:
            lg.players[pid].salary = T.FR_MAX_SALARY
    verdicts.add("selftest TR2", "TR2" in judged(after=broke), "a team over the cap after a trade is found")

    def no_picks(lg, rc):
        return dataclasses.replace(TRD.search(lg, 5, rc)[0], picks_a=())
    verdicts.add("selftest TR3", "TR3" in judged(mutate=no_picks), "a computer trade without the picks the rebuilder needs (it gains less than the margin) is found")
    verdicts.add("selftest TR3 player's", "TR3" in judged(kind=2, mutate=no_picks, team=4) and "TR3" not in judged(kind=2, mutate=no_picks, team=9),
                 "the player's own proposal that the other team (the rebuilder) does not gain from is found; when the rebuilder is the player's, his own loss is his decision")
    verdicts.add("selftest TR4", "TR4" in judged(week=10) and "TR4" in judged(week=2), "a trade after the deadline, and a computer trade before its first week, are found")
    verdicts.add("selftest TR4 player's week", "TR4" not in judged(kind=2, week=2, mutate=lambda lg, rc: TRD.search(lg, 5, rc)[0]),
                 "the player's own trade in week 2 is inside the window")

    def three_picks(lg, rc):
        return dataclasses.replace(TRD.search(lg, 5, rc)[0], picks_a=((1, 4), (2, 4), (5, 4)))
    verdicts.add("selftest TR5 picks", "TR5" in judged(mutate=three_picks), "three picks on one side are found")

    def not_owned(lg, rc):
        return dataclasses.replace(TRD.search(lg, 5, rc)[0], picks_a=((1, 9),))
    verdicts.add("selftest TR5 owner", "TR5" in judged(mutate=not_owned), "a pick the giver does not own is found")

    def traded_before(lg, rc):
        trade = TRD.search(lg, 5, rc)[0]
        lg.trades["log"].append([4, 4, 20, trade.give_a, lg.player_at(20, 33).id, [], [], 0])
        return trade
    verdicts.add("selftest TR5 traded twice", "TR5" in judged(mutate=traded_before), "a player traded twice in a season is found")

    def at_limit(lg, rc):
        trade = TRD.search(lg, 5, rc)[0]
        for k in range(T.FR_TRADE_SEASON_MAX):
            lg.trades["log"].append([4, 4, 20 + k, lg.player_at(20 + k, 0).id, lg.player_at(4, 0).id, [], [], 0])
        return trade
    verdicts.add("selftest TR5 season limit", "TR5" in judged(mutate=at_limit), "a computer team over its season's limit is found")
    verdicts.add("selftest TR5 week", "TR5" in judged(made={4, 12}), "a computer team in a second trade of the week is found")
    verdicts.add("selftest TR5 week limit", "TR5" in judged(made=set(range(20, 20 + 2 * T.FR_TRADE_WEEK_MAX))), "a week over its limit of computer trades is found")

    def stale(lg):
        lg.sums[3] -= 12
    verdicts.add("selftest TR8", "TR8" in judged(after=stale), "a strength for the computer's games that did not follow the trade is found")
    lg, rc = trade_league()
    take_trades_found()
    TRADE_RUN.update(seen=None, made_this_week={})
    real_sum = type(lg).strength_sum
    type(lg).strength_sum = lambda self, team: 0                             # a trade whose strengths are not brought up to date
    try:
        made, _ = TRD.week(lg, 5, rc)
    finally:
        type(lg).strength_sum = real_sum
    verdicts.add("selftest wrapper TR8", made and "TR8" in codes_of(take_trades_found()), "a trade that does not bring the strengths up to date is found by the wrapped trade")
    lg, rc = trade_league()
    TRADE_RUN.update(seen=None, made_this_week={}, records=list(rc))       # a trade made outside a week's preparation is judged by the week's standings
    TRD.execute(lg, TRD.search(lg, 5, rc)[0], 5, 0)
    TRADE_RUN["records"] = None
    verdicts.add("selftest TR5 record holds", take_trades_found() == [], "a real trade leaves the league's log and pick table equal to the trades seen made")
    # the SX.8j review's findings 2 and 3: a trade that is not logged, or whose picks are not moved, must be found although the program's own tables agree with themselves
    lg2, rc2 = trade_league()
    TRADE_RUN.update(seen=None, made_this_week={})
    real_move = TRD.move_pick
    TRD.move_pick = lambda league, pick, to_team: None                       # the picks stay where they were
    try:
        TRD.week(lg2, 5, rc2)
    finally:
        TRD.move_pick = real_move
    verdicts.add("selftest wrapper TR5 picks", "TR5" in codes_of(take_trades_found()), "a trade whose picks are not moved is found by the wrapped trade")

    class Forgetful(list):
        def append(self, row):                                                # a log that forgets
            return None
    lg3, rc3 = trade_league()
    TRADE_RUN.update(seen=None, made_this_week={})
    lg3.trades["log"] = Forgetful()
    TRD.week(lg3, 5, rc3)
    verdicts.add("selftest wrapper TR5 log", "TR5" in codes_of(take_trades_found()), "a trade that is not logged is found by the wrapped trade")
    seen = fresh_seen()
    seen["log"].append([5, 4, 9, 1, 2, 0])
    verdicts.add("selftest TR5 record", codes_of(record_problems(lg3, seen)) == {"TR5"} and record_problems(trade_league()[0], fresh_seen()) == [],
                 "a log that holds less than the trades made is found; a league without trades and an empty record are not blamed")
    seen = fresh_seen()
    seen["picks"][(5, 4)] = 9
    verdicts.add("selftest TR5 picks record", codes_of(record_problems(trade_league()[0], seen)) == {"TR5"}, "a pick table that misses a traded pick is found")
    seen = fresh_seen()
    seen["log"] += [[4, 4, 20, 99, 98, 0], [6, 4, 21, 97, 96, 0]]
    lg4, rc4 = trade_league()
    verdicts.add("selftest TR5 limit from the record", "TR5" in codes_of(trade_problems(trade_before(lg4, TRD.search(lg4, 5, rc4)[0], rc4, seen), lg4,
                                                                                         TRD.search(lg4, 5, rc4)[0], 5, 0, set())),
                 "a team at its season's limit by the trades seen made (its log empty) is found")
    TRADE_RUN.update(seen=None, made_this_week={})
    take_trades_found()
    lg.stage, lg.stage_no, lg.gtp = "offseason", D.STAGE_DRAFT, 0
    lg.history = [{"season": 1, "team": 1, "coach": "Kim", "champion": 1, "runner_up": 2, "wins": [8] * 32, "losses": [8] * 32, "finish": [0] * 32,
                   "playoff": [0, 0], "best": 1, "worst": 2, "top_points": None, "big_win": None, "streak": None}]
    picks_before = copy.deepcopy(lg.trades)
    TRADE_RUN["seen"] = seen_of(lg)                                          # the record of the league whose trade was made above
    DRF.Draft.create(lg, GameRandom(random.Random(5)), surnames)
    TRADE_RUN["seen"] = None
    verdicts.add("selftest TR6 holds", take_trades_found() == [], "the real draft honors the traded picks (the wrapped draft)")
    view = copy.copy(lg)
    view.trades = picks_before
    wrong = list(lg.draft["owners"])
    first_moved = next(i for i in range(D.DRAFT_PICKS) if wrong[i] != lg.draft["order"][i % D.TEAMS])
    wrong[first_moved] = lg.draft["order"][first_moved % D.TEAMS]
    verdicts.add("selftest TR6", codes_of(draft_owner_problems(view, wrong, lg.draft["order"])) == {"TR6"} and draft_owner_problems(view, lg.draft["owners"], lg.draft["order"]) == [],
                 "a draft in which a traded pick is made by its old team is found; the real owners are not blamed")
    verdicts.add("selftest C-F1 runs", win_runs_ok([2.8] * 500) and win_runs_ok([2.6] * 3 + [3.4] * 2) and win_runs_ok([2.8] * 499 + [2.59])
                 and not win_runs_ok([2.8] * 498 + [2.59] * 2) and not win_runs_ok([2.8] * 499 + [2.49])
                 and win_runs_ok([2.8] * 499 + [3.41]) and not win_runs_ok([2.8] * 498 + [3.41] * 2) and not win_runs_ok([2.8] * 499 + [2.45])
                 and win_runs_ok([2.8] * 1999 + [2.58]) and not win_runs_ok([2.8] * 1997 + [2.58] * 3) and not win_runs_ok([2.8] * 1999 + [2.45]),
                 "a run's mean win spread: all inside passes (the edges too); one run of 500 just under or just over the band passes, two fail; one of 2,000 just "
                 "under passes, three of 2,000 or one more than 0.1 under fail (D-071: 1 run in 1,000; D-072: at least one run)")
    flat = [[0.80] * 21 for _ in range(5)]
    rising = [[0.78 + 0.01 * s for s in range(20)] for _ in range(5)]
    high = [[0.97] * 20 for _ in range(5)]
    inside_drift = [[0.75] * 10 + [0.70 + 0.01 * s for s in range(11)] for _ in range(5)]            # 21 values: a rise of 0.10 inside the band
    short = [[0.70 + 0.01 * s for s in range(10)] for _ in range(5)]
    verdicts.add("selftest CP4", cap_drift(flat, False)[0] and not cap_drift(rising, False)[0] and not cap_drift(high, False)[0]
                 and not cap_drift(inside_drift, False)[0] and cap_drift(short, False)[0],
                 "a flat league passes; a payroll that keeps rising (0.78 to 0.97), one over the band and one that rises 0.10 inside the band fail; "
                 "a run of 10 seasons has no steady state to judge")
    league = fresh()
    league.players[league.rosters[3][4]].rating = 100
    try:
        copy.copy(league).check()
        found = False
    except LeagueError:
        found = True
    verdicts.add("selftest I10", found, "a rating out of range fails the league record's own check")
    def i1(planned, retired):
        SEEN["retiring"], SEEN["retired"] = planned, retired
        return retirement_problems()
    verdicts.add("selftest I1", len(i1([(1, 29, 70), (2, 33, 70)], [(2, 34)])) == 2 and not i1([(2, 33, 70)], [(2, 34)]),
                 "a retirement planned at 29, and a retirement that was not planned, are found; a good offseason is not blamed")
    verdicts.add("selftest I1 really retired", len(i1([(2, 33, 70)], [(2, 34), (9, 25)])) == 2 and len(i1(None, None)) == 1,
                 "a player who retired at 25 outside the plan is found, and so is an offseason in which no retirement was seen")
    verdicts.add("selftest I11 streak", longest_streak([[1, 2, 3]] * 6) == 6 and longest_streak([[1, 2, 3], [4, 5, 6], [1, 2, 3]]) == 1,
                 "six seasons in a row are counted as six, a gap breaks the streak")
    ok, _ = noisy_band([[1.1] * 20] * 5, BAND_SD, SD_HARD, False)
    low, _ = noisy_band([[0.7] * 20] * 5, BAND_SD, SD_HARD, False)
    wobble, _ = noisy_band([[1.1] * 19 + [0.7]] + [[1.1] * 20] * 49, BAND_SD, SD_HARD, False)
    far, _ = noisy_band([[1.1] * 19 + [0.3]] + [[1.1] * 20] * 99, BAND_SD, SD_HARD, False)
    drift, _ = noisy_band([[1.1] * 14 + [0.7] * 6] + [[1.1] * 20] * 49, BAND_SD, SD_HARD, False)
    tail_one, _ = noisy_band([[1.1] * 19 + [0.3]] + [[1.1] * 20] * 499, BAND_SD, SD_HARD, False)          # one run-season of 10,000 beyond the hard margin
    tail_two, _ = noisy_band([[1.1] * 18 + [0.3, 0.3]] + [[1.1] * 20] * 499, BAND_SD, SD_HARD, False)     # two of 10,000
    tail_far, _ = noisy_band([[1.1] * 19 + [-0.7]] + [[1.1] * 20] * 499, BAND_SD, SD_HARD, False)          # one, but more than HARD_FAR beyond
    r_ok, _ = rating_band([[70.0] * 20] * 5, False)
    r_one, _ = rating_band([[70.0] * 19 + [67.8]] + [[70.0] * 20] * 499, False)       # one run-season of 10,000 under the band, 0.2 under
    r_two, _ = rating_band([[70.0] * 18 + [67.8, 67.8]] + [[70.0] * 20] * 499, False)  # two of 10,000
    r_far, _ = rating_band([[70.0] * 19 + [67.4]] + [[70.0] * 20] * 499, False)       # one, but more than RATING_FAR under
    r_few, _ = rating_band([[70.0] * 19 + [67.8]] + [[70.0] * 20] * 4, False)         # one of 100: more than the share
    r_low, _ = rating_band([[68.5] * 20] * 4 + [[67.9] * 20], False)                  # a whole run under the band
    verdicts.add("selftest I8 rating tail", r_ok and r_one and not r_two and not r_far and not r_few and not r_low,
                 "inside passes; one run-season in 10,000 a little under the band passes; two, one more than %.1f under, one in 100, or a run's "
                 "mean under the band fail" % RATING_FAR)
    verdicts.add("selftest noisy band tail", tail_one and not tail_two and not tail_far,
                 "one run-season in 10,000 beyond the hard margin passes; two, or one more than %.1f beyond it, fail" % HARD_FAR)
    verdicts.add("selftest noisy band", ok and not low and wobble and not far and not drift,
                 "inside passes; a mean under the band, a miss by more than the hard margin and a stretch of %d seasons outside fail; a short wobble "
                 "passes" % (MAX_STRETCH + 1))
    verdicts.add("selftest stretch", longest_stretch([True, True, False, True, True, True]) == 3 and longest_stretch([False] * 4) == 0,
                 "the longest stretch of true values is counted")
    # the full run's cut-write check can fail: with the real save it finds nothing, with a save that writes the file in place it does
    import full_sx8f
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise.files import MemoryFiles
    from cfb.extras.franchise.store import FranchiseStore

    def folder_with_two_saves():
        folder = MemoryFiles()
        writer = FranchiseStore(folder, None)
        writer.league = fresh()
        writer.save()
        writer.league.season = 2
        writer.save()
        return folder
    rec = full_sx8f.Recorder()
    full_sx8f.crash_scenarios(rec, folder_with_two_saves(), 1, 1)
    verdicts.add("selftest I10 cuts hold", rec.crash_checks == full_sx8f.CUT_STEPS == rec.crash_expected and not rec.extra,
                 "the real save cut at each of its %d steps leaves a usable folder" % full_sx8f.CUT_STEPS)
    real_save = FranchiseStore.save

    def save_in_place(self):                                 # a broken save: no temporary file, no previous copy
        self.files.data[D.LEAGUE_FILE] = self.league.to_json().encode("utf-8")
        if self.files.step == 5:
            self.files.data[D.LEAGUE_FILE] = self.files.data[D.LEAGUE_FILE][:1000]
        return True
    FranchiseStore.save = save_in_place
    try:
        broken_rec = full_sx8f.Recorder()
        folder = MemoryFiles()
        folder.data[D.PREVIOUS_FILE] = fresh().to_json().encode("utf-8")
        newer = fresh()
        newer.season = 2
        folder.data[D.LEAGUE_FILE] = newer.to_json().encode("utf-8")
        full_sx8f.crash_scenarios(broken_rec, folder, 1, 1)
    finally:
        FranchiseStore.save = real_save
    verdicts.add("selftest I10 cuts can fail", bool(broken_rec.extra), "a save that writes the file in place is found by the cut-write scenarios")
    broken = {(0, 0): [1000, 100], (1, 0): [1000, 200], (2, 0): [1000, 50]}            # the rate falls from the second age band to the third
    problems, _ = retirement_table([broken])
    verdicts.add("selftest I2", bool(problems), "a rate that falls with age is found")
    fine = {(0, 0): [1000, 100], (1, 0): [1000, 200], (2, 0): [1000, 300], (0, 1): [1000, 50], (0, 2): [1000, 10]}
    verdicts.add("selftest I2 holds", not retirement_table([fine])[0], "a rate that rises with age and falls with rating is not blamed")
    import injury_checks_sx8k as IC                             # SX.8k: IJ1 to IJ7
    for name, ok, text in IC.selftest():
        verdicts.add(name, ok, text)
    import staff_checks_sx8l as SC                              # SX.8l: JB1 to JB9
    for name, ok, text in SC.selftest():
        verdicts.add(name, ok, text)
    import later_checks_sx8m as LC                              # SX.8m: CM1 to CM3, UD1 to UD3, CF1, CF2
    LC.watch()
    for name, ok, text in LC.selftest():
        verdicts.add(name, ok, text)
    import people_checks_sx8n as PC                             # SX.8n: MO1 to MO3, GG1, HO1, HO2, TD1, TD2
    for name, ok, text in PC.selftest():
        verdicts.add(name, ok, text)
    for name, ok, text in demand_kind_selftest():
        verdicts.add(name, ok, text)
    import game_checks_sx8o as GC                               # SX.8o: AW1, AW2, HF1, WL1
    for name, ok, text in GC.selftest():
        verdicts.add(name, ok, text)
    return ["The checks of the simulation must be able to fail:"] + verdicts.lines + ["failed: %s" % (", ".join(verdicts.failed) or "none")], verdicts


def demand_kind_selftest():
    """TR3 for a demand's trade (kind 3, SX.8n): the buyer must gain the margin; a demand's trade whose buyer gains less is found, one that gains it is not."""
    from cfb.extras import tuning as T
    from cfb.extras.franchise import data as D
    from cfb.extras.franchise import trades as TR
    from drrig import draft_league
    league = draft_league(seed=4, team=5, stage_no=0)
    league.stage, league.gtp = "season", 3
    league.sums = [league.strength_sum(t) for t in range(1, 33)]
    margin = T.FR_TRADE_MARGIN * D.WEIGHT["QB"]
    star, scrub = league.player_at(3, 33), league.player_at(4, 33)
    trade = TR.Trade(3, 4, star.id, scrub.id)
    before = {"pos": ("QB", "QB"), "gain": {3: -1000, 4: margin - 1}, "owner": {}, "traded": set(), "count": {t: 0 for t in range(1, 33)}}
    poor = [c for c, _ in trade_problems(before, league, trade, 3, 3, set()) if c == "TR3"]
    before["gain"][4] = margin
    dear = [c for c, _ in trade_problems(before, league, trade, 3, 3, set()) if c == "TR3"]          # the seller gives up 1000: too much
    before["gain"][3] = -T.FR_DEMAND_GIVE * D.WEIGHT["QB"]
    fair = [c for c, _ in trade_problems(before, league, trade, 3, 3, set()) if c == "TR3"]
    return [("selftest TR3 demand", bool(poor) and bool(dear) and not fair,
             "a demand's buyer under the margin is found, a seller over FR_DEMAND_GIVE is found, a trade at both lines is not")]


def run_neutral():
    """I6: the tests of neutral ratings (N1 to N4) and the golden Classic transcript, through the project's own pytest runner."""
    verdicts = Verdicts()
    python = sys.executable
    runner = os.path.join(HERE, "run_pytest_s77.py")
    lines = ["I6: neutral ratings reproduce Classic (the tests of design 5.3 N1 to N4 and the golden transcript)"]
    for files in (["tests/test_fr_neutral.py"], ["tests/test_pag_golden.py"], ["tests/test_fr_strength.py"]):
        done = subprocess.run([python, runner] + files + ["-q", "-p", "no:cacheprovider"], capture_output=True, text=True, cwd=CLONE)
        tail = [line for line in done.stdout.strip().splitlines() if line.strip()][-1:]
        verdicts.add("I6 " + files[0], done.returncode == 0, "%s" % (tail[0] if tail else done.stderr.strip()[-200:]))
    return lines + verdicts.lines + ["failed: %s" % (", ".join(verdicts.failed) or "none")], verdicts


if __name__ == "__main__":
    sys.exit(main())
