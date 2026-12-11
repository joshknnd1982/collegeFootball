# college-06: Dynasty mode (rule r4)

Written 2026-11-13 in the planning session. This is the plan and the list of what the Dynasty must have. The design itself is written in the sessions C2.4a to C2.4e (`spec\COLLEGE_DYNASTY_DESIGN.md`, in parts), each reviewed by a fresh reviewer who simulates the rules over many seasons. The build is phase CP7.

Read with: college-01 (what the NFL game's Franchise has), college-02 section 10 (the real rules of rosters, eligibility, the portal and the playoff), college-03 (the data), college-04 section 3 (the features of the model game, CF-11 to CF-63).

## 1. What a Dynasty is

The player is a coach at a college. He recruits players out of high school, keeps or loses the ones he has, hires assistants, plays or simulates twelve games a season, chases a conference title, a bowl and the playoff, answers to an athletic director, and does it again next year with a roster that has aged a year, lost its seniors and its early draft entries, and gained a new class. It lasts as many seasons as he wants. Other schools' coaches do the same by the same rules.

It replaces the NFL game's Franchise. The word "Franchise" leaves the college game's menus; "Dynasty" takes its place (F9, Dynasty).

## 2. From the Franchise to the Dynasty, module by module

The Franchise is 53 modules and about 17,000 lines (college-01 section 3.3). What happens to each group:

Kept, with the league's size and words changed:

- The saved league record, the store and its safe writes, the slots, the backups (`league.py`, `store.py`, `files.py`, `kept.py`). The save gets a new marker and starts at format 1 of its own; an NFL franchise file is refused with one plain sentence, never converted.
- The mode object, the weekly flow, the menus frame, the to-do list and the news (`mode.py`, `weekly.py`, `menus.py`, `news.py`).
- People: morale, promises, the wish to leave (`people.py`): the base of the transfer risk.
- The staff, the job rating and the goal (`staff.py`): the base of the coach, the coordinators, the athletic director's goals and the carousel.
- Aging, progression, ratings, camp focus, team strength, workload (`aging.py`, `ratings.py`, `strength.py`): the base of class years, development and practice plans.
- Injuries (`injuries.py`, `injury_flow.py`, `injury_pools.py`): kept, with wear and tear added.
- Honors, history, records (`honors.py`, `history.py`): the base of awards, All-Americans and the record book.
- The real roster and the depth chart (`real_roster.py`, `depth.py`, the lineup and usage modules): kept, sized for 105 men and the college positions.
- Renaming players, the roster menus, the in-game roster update.

Replaced:

- The draft and undrafted men, compensatory picks: by recruiting (section 5) on the way in and by graduation and the NFL draft on the way out (section 4).
- Contracts, the salary cap, tags, re-signing: by scholarships and the roster limit, and by the program budget with its name-image-likeness money (sections 6 and 7).
- The free agent market and in-season signings: by the transfer portal (section 6) and walk-ons.
- Trades: gone. College has none.
- The practice squad and squad moves: by the redshirt and the scout team (section 4).
- Injured reserve: by "out for the season" and the medical hardship year (section 4).
- The NFL calendar and its 17 games, the 14-team play-offs, the NFL tie-breakers, the Super Bowl: by the college calendar (section 3), conference standings and title games, polls, bowls and the playoff (section 8).
- The Hall of Fame: by the school's ring of honor and retired numbers, and the coach's own career record.

New, with no Franchise base:

- Conferences as data, custom conferences and realignment (section 9).
- Recruiting, pipelines, school grades, visits, signing days (section 5).
- The athletic director, the budget, facilities and support staff (section 7).
- Polls and the committee's rankings, the bowl selection, the playoff's seeding (section 8).
- The coaching carousel across hundreds of schools (section 7).
- A league of hundreds of teams and dozens of games a week (section 10).

## 3. The calendar of a Dynasty year

The stages, in order. Each is a place in the weekly flow with its own menu items and its own to-do list; the player can simulate through any of them. Dates and counts are data per season (college-02 section 10: the 14-week season, the portal window and the playoff's size all change in 2027).

1. Preseason: the athletic director's goals; the budget (staff, facilities, name-image-likeness money); support staff; scouting of prospects; the depth chart and redshirt plans; the playbook; the preseason polls; the non-conference schedule may be changed here and only here.
2. Week 0 and the regular season: twelve games and the bye weeks. Each week: the practice plan, the recruiting hours, visits on home-game weeks, the game, the other games' results, the polls, the news, injuries, the Heisman watch.
3. Conference championship week: the title games; the carousel opens (coaches fired); coordinators may be let go.
4. The selection: the committee's final ranking, the playoff bracket, the bowl pairings.
5. Bowl season and the first rounds of the playoff: the early signing period; coordinators hired; the awards and the Heisman ceremony; job offers to the player.
6. The playoff to the championship game.
7. The season's recap: the final polls, the record book, the goals judged, the budget for next year, the coach's level and points.
8. Players leaving: graduation, early entries to the NFL draft, the risk-of-leaving list and the last talks.
9. The transfer portal window: who entered, who the player goes after, who he encourages to leave.
10. February signing day; the class rankings.
11. The offseason: position changes, training results and progression, spring practice, the new class arrives, cuts to the roster limit, conference changes take effect, the new schedule.
12. The new year begins at stage 1. Every player is a class year older.

## 4. The players

- DY-01 Class years: freshman, sophomore, junior, senior, with the redshirt and, where it applies, the extra year. Each player has a clock (seasons used, years since enrolling) run by the eligibility model of his season: "four seasons in five years, with the redshirt" today, and the age-based five-year model for those who enroll from fall 2027 (college-02 section 10). Both are built; the season's rule table says which applies to whom. C1.2 (D-1034): the age-based rule is already in the 2026-27 manual (Bylaw 12.6, effective 2026-08-01): the men on rosters in 2026 keep the better of the two rules, modelled as five years with up to four played for the classes of 2025 and earlier; a man who first enrolls from fall 2027 has only the five-year clock, with no seasons counted.
- DY-02 The redshirt: a player who appears in at most four regular-season games keeps the season (postseason games do not count). The player marks men to redshirt; the game counts each man's games and warns before the fifth ("playing him now burns his redshirt"). A redshirt who wanted to play becomes a transfer risk. C1.2 (D-1034): the redshirt is gone under the age-based rule; the old four-game rule is not in the 2026-27 manual (UNVERIFIED) and matters only for the transition men who keep the old rule, so DY-02 applies to them only and fades out with them.
- DY-03 The roster limit: 105 in the FBS; the limits of the other levels from C1.2. After signing day the roster is cut to the limit: walk-ons and the bottom of the depth chart first, the player choosing.
- DY-04 Leaving: seniors graduate; juniors and third-year men with a high rating may declare for the NFL draft (the player may talk a man into staying, with odds said); a simple draft model names each man's round, the school's drafted-players count goes into its grades.
- DY-05 Progression: each man has a development trait (four levels) that is hidden until scouted or seen; he improves in the offseason by trait, age, playing time, the staff's quality and the facilities, and a little in season from practice. A few players are late bloomers and a few are busts: the hidden gem and the bust of recruiting.
- DY-06 Position changes in the offseason, inside what a body can do (a safety to linebacker, a tackle to guard), each with a cost in rating that is said before the player decides.
- DY-07 Practice plans by the week for a man or a group: full, limited, none, a week off: experience against wear and injury risk (CF-44).
- DY-08 Wear and tear: hits add wear to a man during a game and through a season; wear lowers his play a little and raises his injury risk; rest and a good training staff remove it. Said on the roster in a word ("fresh", "worn", "banged up").
- DY-09 Injuries: the NFL game's injury model with college lengths; "out for the season" in place of injured reserve; the medical hardship year (a season-ending injury early in a season gives the year back: rule read in C1.2); a hurt man's place is filled from the depth chart (C1.2, D-1034: medical hardship waivers are eliminated under the age-based rule; the year back applies only to the transition men who keep the old rule, whose conditions were not read: UNVERIFIED). Rule 0.40's first part (injured reserve by the league's rules) is met by this: college has no injured reserve, and the README says so.
- DY-10 Suspensions: targeting's rest-of-game ejection and its carry-over by the season's count (CR-56); fighting's next half (CR-64). The depth chart skips a suspended man and the crew says why.
- DY-11 Abilities and composure in their simple form (CF-47, CF-48).
- DY-12 The depth chart at every position, the player's order kept (rules 0.30, 0.34), formation packages, key-down players, automatic substitution styles; the computer teams' staffs order theirs by the staff model.
- DY-13 Walk-ons: generated players who fill the roster's last places at no scholarship cost; one may turn out good (and win the walk-on award).
- DY-14 Rule 0.34's practice squad: college's "like list" is the scout team and the redshirts. It needs no signing: DY-02 and DY-13 cover it, and the rule's third part (the depth order moved man by man) is kept as built.
- DY-15 Rule 0.34's audited free agents: college has no free agents. Its like is the transfer portal (section 6), whose players in a running dynasty are the dynasty's own. Whether the REAL portal's entries of the current winter are researched as a starting list is decided in C2.4d (default: no; the real rosters as pulled already hold the transfers who arrived). C1.2 (D-1035): the window is ten days from the first business day after January 1 (January 4 to 13 in 2027), with the manual's exceptions (a team still playing, aid cut, the head coach leaving).

## 5. Recruiting

- DY-16 A class of made-up prospects each year (decision CD-7: never real minors): about 4,000 for the FBS, with more for the lower levels when they are built, generated from name pools, positions in real proportions, home states in the real proportions of where college players come from, a star rating of one to five, hidden true ratings and a hidden development trait. Junior college prospects are a small second list.
- DY-17 The board: the player follows a limited number of prospects (the size is designed in C2.4b; the model game's is not known). Each week he has hours by his school's standing and his staff; a cap of hours on one prospect.
- DY-18 Actions: scout (reveals true ratings step by step, and gem or bust), contact, offer a scholarship (a limited number a year), pitch what the prospect cares about, sway what he cares about, bring him for a visit on a home-game week.
- DY-19 What a prospect cares about: three of the school grades (DY-36) and one deal-breaker; nearness to home counts by real distance (the school's and the prospect's home coordinates).
- DY-20 Pipelines: regions where a school and each coach have a standing; hiring an assistant brings his.
- DY-21 Stages: open, top five, top three, a spoken commitment (still open to a flip by a top-three school), a firm commitment, then signing in December or February.
- DY-22 Name-image-likeness offers to prospects from the budget (section 7), with an expected amount by stars and position.
- DY-23 The other schools recruit by the same rules through a fast model (hundreds of schools cannot each run the full weekly loop: C2.4b designs the short form and proves by simulation that classes rank as real classes do: the top schools take most five-star players, with surprises).
- DY-24 By ear: recruiting is the most screen-heavy part of the model game, so it is designed for listening first. One list of "my board" with each prospect in one sentence (name, position, stars, state, stage, my place); one key for the next thing worth doing; a weekly "do it for me" item; and full automatic recruiting for a player who only wants to coach. The design session tries a whole recruiting week by script and counts the keys and the seconds of speech.
- DY-25 Signing days as events the crew announces: who signed, the class's national and conference rank.

## 6. Keeping the roster, and the transfer portal

- DY-26 Each man has reasons to stay or go: playing time against what he was promised (counted from real snaps), money against his expected amount, his deal-breaker grade, a coaching change, nearness to home, the draft.
- DY-27 After the season the "risk of leaving" list says each man at risk and why, and the player may spend persuasion (a talk, a promise, money) with the odds said.
- DY-28 The portal window (its length is the season's rule: college-02 section 10): the men who left every school are one list; their true ratings are known; they choose fast, on money, playing time and standing. The player goes after them with the hours and money he has left; a league setting caps transfers a team.
- DY-29 A coaching change opens the portal for that school's players for 15 days (the real rule).
- DY-30 The player may encourage his own men to transfer to free places.
- DY-31 Not modelled: tampering. It is a rules violation in real life and has no fair game form; recorded as left out.

## 7. The coach, the director, the budget

- DY-32 The coach: made with no typing needed; starts as a head coach or a coordinator; has a level, points and abilities along paths (recruiting, motivating, tactics, and the paths that open later); a prestige and a career record that follow him from school to school.
- DY-33 The athletic director: three goals at a time, some for one season and some for several; he is patient, balanced or impatient; meeting goals adds budget and security, missing them heats the seat; the seat's heat is said in a word whenever the player asks.
- DY-34 The carousel: each year coaches are fired by their directors, retire by age, and are hired away; coordinators become head coaches; the player gets offers that fit his prestige and may ask about an open job; a first-year coach is safe. Real coaches' names start the dynasty; made-up ones come up after them.
- DY-35 The budget: yearly points from the school's grades, the season's results and the goals; spent on the coordinators (won by bidding against other schools), the support staff, the facilities (five levels, yearly upkeep) and the players' money. An "advise me" item and an automatic mode. Real money figures (the revenue-sharing cap of about 20 million dollars) are flavour for the crew; the game counts in points.
- DY-36 The school's grades, about fourteen (playing time, title contender, exposure, facilities, stadium, campus life, academics, tradition, the coach's prestige, the coach's stability, the conference, nearness to home, the path to the pros, and one settled in C1.3a). Some are fixed facts of the school at the start (from research: stadium size, conference), most move with results. Starting values are the game's own, from public facts (a school's record over ten years, its stadium's size, its drafted players), never copied from the model game.

## 8. Standings, polls, the postseason, awards

- DY-37 Conference standings with each conference's own tie-breakers, read from the conferences' pages (college-03) and held as data; divisions where a conference has them.
- DY-38 Conference title games by each conference's rule and season (the power conferences' games end in 2027 if the dynasty follows real rules).
- DY-39 The polls: a media poll and a coaches' poll of 25, preseason and weekly, and the committee's rankings on their calendar. The poll model is designed in C2.4e: voters with memory (a preseason view that fades), wins and losses, who was beaten and where, margin with a cap, the conference's strength. Its test: over many simulated seasons the polls behave as real ones do (an unbeaten power team is not behind a two-loss one; teams fall after a loss by a believable amount).
- DY-40 The selection: the playoff field by the season's format (12 teams with the 2025 or the 2026 bids; 24 teams from 2027), seeds, byes, first-round games on campus, the bowls that hold the later rounds. The player chooses at the start of a dynasty: "follow the real rules as they change" (default) or fix one format.
- DY-41 Bowl eligibility (six wins; 5-7 teams fill empty places) and bowl pairing by the conference tie-ins.
- DY-42 The lower levels' own play-offs when their level is built (FCS 24 teams in 1.0).
- DY-43 Awards: the weekly Heisman watch, the finalists and the ceremony; every award of college-03 section 6.3 by a stat-and-team model; All-American and All-Conference teams; freshman honours; coach of the year.
- DY-44 History: every season of the dynasty (records, champions, poll finishes, award winners, the class ranks), the school's and the conference's record book for a game, a season and a career, the rivalry series and where each trophy is, the coach's career, the drafted players.
- DY-45 The weekly radio show (CF-62): the crew previews the player's game, names the top games of the week, reads the poll and the Heisman watch; scores from the other games at the breaks and at halftime of the player's game (the other games are simulated to that point first, so the scores are true). C1.4: the real calls read the other scores at the breaks and the half, the conference first, then the ranked teams, and the station's post-game named the next opponent and the kick-off time (`spec/RADIO_COLLEGE_FOOTBALL_STYLE.md` sections 3 and 7).

## 9. Conferences and schedules

- DY-46 The real conferences of the starting season, as data.
- DY-47 Custom conferences: before any season the player may move any school to any conference, add or remove divisions, set the number of conference games, the title game and the protected rivalries. The computer also realigns now and then by simple rules if the player turns that on (off by default).
- DY-48 Schedules: the first season plays the real schedule of its year (college-03 section 4.5); later seasons use real published future games where known and a generator for the rest: each conference's rotation and protected games, non-conference games by region, rivalry and standing, at most one FCS opponent, neutral-site games, the bye weeks, the season's length rule.
- DY-49 The player may change his non-conference games in the preseason.
- DY-50 Promotion of a school between levels (an FCS school moving up) is not built in 1.0; recorded as a later idea.

## 10. A league of hundreds: speed and size

The NFL game simulates 15 other games a week for 32 teams. A college week has about 69 FBS games and 64 FCS games; with every level, about 440. And each offseason moves 30,000 players and 4,000 prospects.

- DY-51 Other games are simulated by a fast model from the two teams' unit ratings, the place and the weather, giving a score and a box score that fit the full engine's (C2.5 measures what the NFL game's "simulate the other games" costs a game and sets a budget: a week of the whole league in a few seconds on the owner's PC, a whole offseason in well under a minute, with spoken progress when anything takes more than two seconds).
- DY-52 Depth of simulation by distance from the player: his conference and his opponents in full detail (stats for awards and the record book); the rest of his level in box-score detail; other levels, when present, in scores and records only unless he asks to follow them.
- DY-53 The save: split so that a save during the season does not rewrite 30,000 players (C2.5 designs it: the league file, the players by team, the history); written safely as today; its size and write time measured with a budget.
- DY-54 Long-run health, proved by soaks before the mode is called done (the method of the NFL game's SX.8 sessions): over 20 and 50 seasons the talent does not drain or inflate, the top schools change slowly but do change, a small school can rise with good recruiting but not in two years, the average ratings by class year hold, scores and stats stay in their bands, no team runs out of players at a position, the carousel's firing rate matches the real one, and the save never grows without bound.

## 11. Several coaches

- DY-55 More than one person in one dynasty on one PC, each with a school: the week waits for each coach's turn; a game between two of them is played by both at the keyboard (offense and defense menus in turn, each hidden from the other only by honour) or simulated.
- DY-56 Play over the internet: not in 1.0. C2.4a records whether passing the league file between players is worth building.

## 12. Words, keys, help

- Every Dynasty menu follows the rules already in force: one master key list (0.24), a description for every position and choice (0.25), each position on its own in the lists of men (0.40), the depth order moved man by man (0.34), T never used for anything but the timeout during a game (0.22), stand-in keys (0.38), no sentence said twice (0.28), a log line for every action (0.15), a CHANGELOG item with "How to test" for every part (0.29, 0.39).
- A Dynasty guide for players: `game\README_college_rules_and_dynasty.md`, replacing the NFL game's rules-and-franchise guide.
- A spoken time budget: how long a full week of a dynasty takes to hear when the player does everything himself, and when he automates recruiting. The NFL game measured this for its Franchise (SX.8p); the Dynasty has far more to say, so the budget is set in C2.4a and checked in C7.12.

## 13. The design sessions and what each must prove

- C2.4a The frame: the calendar, the save, the stages, the league's size and the fast simulation, several coaches, the spoken time budget.
- C2.4b Recruiting: the class generator, the hours, the actions, the other schools' fast model. Proof: a 20-season simulation of the rules where class ranks and the spread of talent stay believable.
- C2.4c The players through the years: eligibility, redshirts, progression, leaving, the roster limit, wear, the draft model. Proof: ratings by class year hold over 20 seasons; no position runs dry.
- C2.4d The portal, the money, the budget, the director, the coach and the carousel. Proof: transfers a team per year and the firing rate sit near the real ones; no budget strategy wins every time.
- C2.4e Standings, polls, the selection, bowls, the playoff, awards, history, the weekly show. Proof: the poll and selection tests of DY-39 and DY-40 on thousands of simulated seasons.
- Each design is reviewed by a fresh reviewer told to write his own simulation of the rules (the lesson of the NFL game's SX.8: five major faults were found that way, three of which only a many-season simulation shows).

The build sessions (CP7) and their models and efforts are in college-07.

## 14. Added in the review of 2026-12-10 (DY-57 to DY-67)

Found missing in a second pass. Each names the session that designs and the session that builds it; college-07 lists them by session.

- DY-57 The Dynasty's settings, as one spoken list at the start and at any time after: the difficulty; the quarter length; injuries, wear and tiring; how fast players improve; how often players transfer; how hard recruiting is; whether the coach can be fired; the transfers a team may take; follow the real rules as they change or freeze one year's (CD-11); real or made-up rosters; whether players may be edited; whether the computer realigns conferences; and one switch each for automatic recruiting, budget, depth chart and practice plans. C7.11 was to build "the Dynasty's settings" with no list of them; this is the list. Design C2.4a (the defaults), build C7.11.
- DY-58 The coach's contract in a simple form: its years, an extension offered after good seasons, and the buyout that is said when another school hires him or his director lets him go. It decides when the seat is judged and what a move costs the budget. A coordinator's contract is one line. Design C2.4d, build C7.9.
- DY-59 A coach who starts as a coordinator calls only his own side of the ball. The computer's head coach decides fourth downs, timeouts and the other side; the player may ask to be heard ("go for it") and is told the odds that the head coach agrees. Design C2.4d, build C7.9.
- DY-60 Team needs by ear: one item says, position by position, who leaves after this season (seniors, likely draft entries, men at risk), who is committed, and where the roster will be short. Recruiting and the portal can be sorted by need. A warning comes before each signing day when a position would be left with fewer than two men. Build C7.6.
- DY-61 Prospects with no fixed position ("athletes") get their position from the player when they sign. Early enrollees join in January, take part in spring practice and are a little further along in their first fall. Design C2.4b, build C7.6.
- DY-62 Weekly honours: the nation's and each conference's players of the week (offense, defense, special teams, freshman), named in the weekly show; they count in the award races. Build C7.3.
- DY-63 Projections: each week from the committee's first ranking, "if the season ended today": the playoff bracket and the player's team's likely bowl, and in one sentence what his team needs ("win out and you are in"). Design C2.4e, build C7.3.
- DY-64 Who may play in the postseason, as data by team and season: a school in its reclassifying years, or under a ban, plays its season but goes to no bowl and no playoff (and to no title game where its conference says so). Bowl eligibility has details the plan did not name: how many wins over FCS teams count toward the six, and the order in which 5-7 teams fill empty bowls (the real order uses an academic rate; the game uses its own plain order and says so). C1.2 reads the rules from the official pages; the flags are in college-03 section 10; build C7.3. C1.2 (D-1036): bowl-eligible means FBS wins at least equal to losses, one FCS win counting when that opponent averaged 56.7 grants-in-aid; alternates 6-7 with 13 games, then 5-7; reclassifying schools are eligible from 2026; the 2026 ban list is Florida A&M and the five FCS transition schools; the academic rate stays at 930 for every team (spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md section 3).
- DY-65 Future non-conference games as agreements: a home-and-home pair or a neutral-site game for later seasons is made in the preseason and kept in the save; when a conference change forces a cancellation the cost in budget is said first. It widens DY-48 and DY-49. Build C7.10.
- DY-66 What cannot be undone asks once, with "no" as the first answer, and says the cost: cutting a player, burning a redshirt (DY-02 already warns), dismissing a coordinator, leaving for another school, retiring. Deleting a dynasty follows rule 0.23. The last roster move of a stage can be taken back until the stage ends. Build C7.11.
- DY-67 Real people and made-up news. With real players' names in the game (CQ-1), the news, the crew and the reports say only what the simulation's football produced: games, statistics, injuries on the field, awards, depth-chart moves, transfers, commitments. The game never invents trouble off the field (studies, discipline, arrests), a quote, or a private fact for a named player or coach, real or made-up. Academic and discipline systems are therefore NOT BUILT, and this line is here so that no later session adds them by habit. A test scans the news and crew pools for such words. Design C2.4d, test C7.12.

## 15. Added in C1.5 (DY-68 to DY-72)

Requirements of sections 2, 3 and 12 above that had no ID, found when the requirements were merged on 2026-12-11 (`spec\COLLEGE_REQUIREMENTS.part05.md` section 10, D-1053).

- DY-68 The Franchise's NFL parts leave the player's path: trades are gone; the draft, contracts, the cap, the market, the practice squad, injured reserve, the NFL calendar and the Hall of Fame are replaced as section 2 says (the ring of honor and retired numbers in the Hall's place). Design C2.4a, build C7.1; the no-NFL-word test is switched on for the Dynasty's area.
- DY-69 The Dynasty's own save: a new save marker at its own format 1; a saved NFL franchise is refused in one plain sentence and never converted (section 2). Design C2.4a, build C7.1.
- DY-70 The twelve stages of a Dynasty year in order (section 3), each with its menu items and to-do list, simulated through on request, its dates and counts from the season's rules year. Design C2.4a, build C7.1.
- DY-71 The Dynasty guide for players, `game\README_college_rules_and_dynasty.md`, which replaces the NFL game's rules-and-franchise guide (section 12). Build C7.11.
- DY-72 A spoken time budget for a Dynasty week, by hand and with recruiting automated, set in C2.4a and kept by a test in C7.12 (section 12; risks R-3 and R-13).
