# college-04: the features, with EA Sports College Football 27 as the model (rule r3)

Written 2026-11-13 in the planning session. First research pass. Session C1.3a (college-07) reads EA's own pages again, in full, and writes `spec\CFB27_FEATURE_RESEARCH.md`; this file is what the plan is built on until then.

STATUS 2026-12-11, C1.3a DONE: EA's pages were read again in full, by a person in a browser, with no copy kept (D-1042), and every feature has its verdict in `spec\CFB27_FEATURE_RESEARCH.part01.md` and `part02.md`, which are now the authority for verdicts (D-1043). No verdict of CF-01 to CF-114 moved; CF-34 and CF-42 are corrected; many items are widened with the model's concepts (research part 2 section 10); new items CF-115 to CF-119 are in section 12 below. Section 9 is answered (Q-1019).

## How to read this file

- Rule r3: the game must have as many of the features of EA Sports College Football 27 as possible. The standing rule 0.20 says the same for plays.
- What is taken from the commercial game is the IDEA of each feature (football and college-sport concepts: recruiting, a transfer portal, polls, a playoff). Its names, texts, ratings, numbers, art, music and recorded commentary are NOT copied. Where EA has a product name for a feature, this game uses a plain name of its own. The README and the About text carry the trademark notice ("EA Sports and College Football 27 are trademarks of Electronic Arts; this game is not made, endorsed or licensed by Electronic Arts, the NCAA, any conference or any school").
- This is an audio game: no pictures, no video, a blank window. Every feature is judged by what a blind player can hear and do with the keyboard. A feature that is only something to look at (uniforms, logos, stadium models, mascots dancing, camera angles) has no audio form and is listed as not built, with the reason.
- Verdicts: BUILD (in the first full release, 1.0), LATER (after 1.0, in the phase named), AUDIO FORM (built, but as sound or speech in place of a picture), NOT BUILT (with the reason).
- IDs: CF-nn. The requirements file of C1.5 carries every ID with its verdict, and a feature is finished only when its tests exist.
- Tags: SRC-OFFICIAL (an EA page), SRC-SECONDARY (another site), UNVERIFIED. Source keys are at the end.

## 1. Basic facts of the model

- Released 9 July 2026 for PlayStation 5, Xbox Series X and S, and for the first time PC (SRC-OFFICIAL, [FAQ], [WELCOME]).
- 138 playable teams: every FBS school of 2026, with North Dakota State and Sacramento State new (SRC-OFFICIAL, [DYN], [RATINGS]). FCS schools appear to be generic stand-ins, not real schools (UNVERIFIED). C1.3a: the 138 are the FBS programs ("all 138 FBS programs", [ABLE]; the ratings table holds only FBS schools, [RATINGS]); whether its FCS opponents are generic is not stated on any EA page read.
- Its modes: Play Now, Dynasty (alone or online with up to 32 people, up to 30 seasons), a single-player career from high school to the draft, a ranked online ladder, a card-collecting online mode, a mascot game, practice and skills training, and a create-a-school tool (SRC-OFFICIAL, [FAQ]). C1.3a: the FAQ does not name create-a-school; the model's created schools are made on a web site and imported ([DYN]). Paid progression was removed from the career and the online dynasty on 2026-07-11 ([TU-JUL]); a mobile card game also launched ([LAUNCH]).
- EA says more than 1,500 new plays and more than 300 real coaches (SRC-OFFICIAL, [LAUNCH]).

Where this game goes further than the model: rule r7 asks for all U.S. college teams, so the FCS schools are real here, and the lower levels follow (college-03).

## 2. The modes

- CF-01 Play Now: one game between any two teams. BUILD. Team choice by level, conference, then school, with letters to jump; home or away or a neutral field; the weather; the quarter length; the difficulty.
- CF-02 Dynasty: BUILD. Section 3 and college-06.
- CF-03 Dynasty with several human coaches: BUILD as "several coaches on one computer" (each person takes his turn at the same PC, each with his own school). LATER for play over the internet: the model's online league needs servers the project does not have; C2.4a looks at a simple way (a league file passed between players) and records the answer.
- CF-04 The player career (one player from high school to the draft): LATER (phase CP12, after 1.0). Section 4.
- CF-05 The ranked online ladder with real teams in tiers: NOT BUILT as online play. Its offline heart, "win the playoff with any team" as a short mode (pick a team, play the 12-team playoff), is BUILD: it is cheap once the playoff exists.
- CF-06 The card-collecting online mode with packs and paid items: NOT BUILT. It is an online shop with random paid items; the owner's games are free, offline and open source.
- CF-07 The mascot game (every player a mascot, silly physics): NOT BUILT. It is a visual joke. An audio joke mode may be proposed later; it is not owed.
- CF-08 Practice: BUILD. Open practice (run any play against any defense, no clock, no score, hear the description and the result as often as wanted) is the best way for a blind player to learn 300 plays. The skills trainer becomes a spoken tutorial of the keys and menus. Mini-games: LATER, as small drills (two-minute drill, red zone, field goal practice).
- CF-09 Create a school: BUILD (section 6).
- CF-10 A trophy room (every rivalry trophy, bowl trophy and award the player has won, across all his dynasties): BUILD as a spoken list in the main menu.

## 3. Dynasty, feature by feature

The design is in college-06. This is the list to cover.

### 3.1 Set-up and flow

- CF-11 A dynasty lasts as many seasons as the player wants (the model: 30). BUILD, no limit.
- CF-12 Set-up: which rosters (the real ones of the newest file), the conferences as they are or changed, the league's rules, the coach. BUILD.
- CF-13 Twelve regular-season games; the conference games are fixed; the other games can be changed before the season. BUILD.
- CF-14 Simulate a game, a week, to a chosen week, or the rest of a season; a quick simulation inside a game (to the next time the player's side has the ball, or to the end). BUILD (the NFL game has most of it).
- CF-15 The calendar of a year: preseason; week 0 and the regular season; conference championship week; bowl season with the early signing day and the Heisman ceremony; the playoff; the end-of-season recap; players leaving; the transfer portal; position changes; training results; signing day; the new season. BUILD. The exact order is settled in C1.3a and C2.4a.
- CF-16 Commissioner tools (add and remove coaches, auto-pilot for an absent coach): BUILD only for the several-coaches form of CF-03.

### 3.2 The coach

- CF-17 Create a coach with no typing needed (rule 0.19): choose a name from lists or type one, an alma mater, a style. Start as head coach, offensive coordinator or defensive coordinator. BUILD.
- CF-18 Coach levels, and points that buy abilities along paths (recruiter, motivator, tactician and mixtures of them, then higher paths for program builders). BUILD, with the game's own names and numbers, spoken as a list: each ability says what it does and what it costs.
- CF-19 The coach's prestige (from titles, awards, results, firings) and his stability at a school. BUILD.
- CF-20 The 300 real head coaches and coordinators (rule r13). BUILD: researched from the schools' own pages (college-03).
- CF-21 Computer coaches with their own tendencies who adapt during a game. BUILD as play-calling profiles per coach style (the NFL game's calling tables are the base).
- CF-22 Paid coach levels and paid bonus paths: NOT BUILT. Nothing in this game is for sale.

### 3.3 The athletic director and the job

- CF-23 Three goals at a time from the athletic director, for one season or several: titles, rivalry wins, a recruiting class rank, in-state recruits, wins, a ranked finish, All-Americans. The director is patient, balanced or impatient. Meeting goals protects the job and pays budget. BUILD. The NFL game's "job rating and goal" (`staff.py`) is the base.
- CF-24 The coaching carousel: after the regular season coaches are fired, retire and move; the player may be offered other jobs, may ask for one, may be fired. First-year coaches are protected. BUILD.
- CF-25 Coordinators: fire in championship week, hire in bowl season by bidding budget against other schools; free coordinators cost nothing and are weaker. BUILD.

### 3.4 The program's budget

- CF-26 A yearly budget in points, refreshed at the end of the season, not carried over. Income from the school's standing (conference, exposure, stadium, tradition), from the season's results and from the director's goals. Spent on staff, facilities and the players' name-image-likeness money. BUILD, with an "advise me" item that proposes a split and an automatic mode.
- CF-27 Support staff with levels, hired before the season, who make recruiting hours, training, health or fundraising better. BUILD.
- CF-28 Facilities in five levels with yearly upkeep; they lower practice wear and injuries. BUILD.

### 3.5 Recruiting high school players

- CF-29 A class of about 4,100 made-up prospects a year (never real minors), each with a position, a home state, a star rating from one to five, and what he cares about. BUILD.
- CF-30 A recruiting board of a limited size; weekly hours by the school's standing; a cap of hours on one prospect. BUILD.
- CF-31 Actions that cost hours: learn about him (scouting shows his true ratings and whether he is a hidden gem or a bust), contact him, offer a scholarship, make a pitch that matches what he cares about, try to sway what he cares about. BUILD.
- CF-32 School grades (about 14: playing time, contender, exposure, facilities, stadium, campus life, academics, tradition, the coach's prestige and stability, the conference, nearness to home, the path to the pros). Each prospect has a deal-breaker grade; below it he never signs. BUILD.
- CF-33 Pipelines: regions where a school or a coach recruits better. BUILD.
- CF-34 Stages: open, top five, top three, a spoken commitment that another top-three school can still flip, a firm commitment. BUILD. C1.3a: a firm commitment is final unless his deal-breaker is broken before signing day, and a spoken commitment on signing day signs (D-1044; research part 1, CF-34).
- CF-35 Campus visits on game weeks: a win helps, a rival visiting the same week is said. BUILD.
- CF-36 Name-image-likeness offers to prospects: an expected amount by stars and position; offering under it costs interest. BUILD.
- CF-37 Automatic recruiting for a player who does not want to do it. BUILD: one switch, and "do this week for me".
- CF-38 Class rankings, the early signing day and the February signing day as spoken events. BUILD.

### 3.6 Keeping the roster, and the transfer portal

- CF-39 At the season's end each player's money is set; a "risk of leaving" list says who may go and why (money, playing time, a broken deal-breaker, the draft); one last chance to persuade each. BUILD.
- CF-40 The transfer portal: about 2,000 players a cycle; a short window; their true ratings are known; a setting for how many transfers a team may take; the player's own men can be encouraged to leave. BUILD. Real portal entries are not tracked at the start of a dynasty: the portal fills from the dynasty's own events.
- CF-41 Promises of playing time checked against real snap counts. BUILD (the NFL game counts usage).

### 3.7 The players

- CF-42 Class years (freshman to senior), the redshirt (at most four games, once in a career), graduation, leaving early for the NFL draft, and from 2027 the five-year model (college-02 section 10). BUILD. C1.3a: corrected by C1.2's D-1034: from 2026-27 Division I eligibility is by age, and the redshirt remains only for players in transition.
- CF-43 Progression in the offseason by a development trait and by training; weight gain; position changes. BUILD (the NFL game's progression is the base).
- CF-44 Weekly practice plans for a player or a group: full, limited, none, a week off; experience against wear and injury risk. BUILD.
- CF-45 Wear and tear by body part within a game and through a season; an injury report; a setting for how many injuries. BUILD (the NFL game's injuries are the base; wear is new).
- CF-46 The depth chart at every position, formation substitutions that are kept, automatic substitution styles (keep them fresh, normal, ride the starters). BUILD (rules 0.30, 0.34, 0.40 already require most of it).
- CF-47 Player abilities in levels, physical ones that need a rating and mental ones (clutch, road games, leadership), hot and cold streaks, the coach's talk that resets a cold player (three a game). BUILD in a simple form: a short list of abilities that change the outcome models, each said in plain words on the roster.
- CF-48 Composure: twelve kinds of pressure moments (a rivalry, a first start, a freshman on the road, prime time, senior night, extreme weather, a championship, facing his old team). BUILD: they shift a few numbers and the crew talks about them.

### 3.8 Conferences, schedules, rivalries

- CF-49 Custom conferences: move any school to any conference each offseason; divisions on or off; how many conference games; a title game or not; protected opponents. BUILD.
- CF-50 Real future schedules where they are published, real neutral-site games, and a generator for the rest. BUILD (college-03).
- CF-51 Rivalries and their trophies (the model has more than 160 trophies): the game and the trophy are named before and after, the result is kept in the history. BUILD: names of games and trophies are facts; the list is researched (college-03).
- CF-52 Conference tie-breakers: head-to-head, common opponents, ranking. BUILD.

### 3.9 The postseason, polls, awards, history

- CF-53 A media poll of 25 and the playoff committee's rankings, each week they are published. BUILD: a poll model written for the game; F-key or menu to hear the top 25 and where the player's team stands. A coaches' poll is added if C1.3a confirms the model has one, and may be added anyway. C1.3a: the model's pages name a media top 25 and the committee's ranking and no coaches' poll; this game adds its own coaches' poll anyway (Q-1027).
- CF-54 The playoff: 12 teams with first-round games on campus and byes, by the rules of the season (college-02 section 10: the 2025, 2026 and 2027 formats). BUILD, with the format as a league rule the player can choose.
- CF-55 Conference championship games and the whole bowl season with its tie-ins. BUILD: real bowl names are facts; sponsor names are left out by default (they change yearly and are trademarks).
- CF-56 The Heisman: a weekly watch list, four finalists, a ceremony. AUDIO FORM: the crew announces the finalists and the winner in a short ceremony.
- CF-57 The other awards (about 21 categories and more), All-American and All-Conference teams, the recruiting class rankings. BUILD. Award names are facts; the list is in college-03.
- CF-58 History: every season of the dynasty, team and player records for a game, a season and a career, the champions; the model also holds real history back to 1869. BUILD for the dynasty's own history; real past champions LATER as a data file.
- CF-59 Players leave for the NFL draft; the school's count of drafted players is kept. BUILD: a simple draft model names the round. Export to another game: NOT BUILT (the model does not export a dynasty's class either).

### 3.10 The school and its home field

- CF-60 School grades that change with results (CF-32 uses them). BUILD.
- CF-61 The toughest places to play: a ranked home-field value per stadium that makes road games harder (false starts, a harder snap count, a harder kick) and a crowd that swells and falls with the game. AUDIO FORM and BUILD: the crowd bed's level follows the game (the stadium sounds of the NFL game are the base), the visiting offense has a higher chance of a false start and a delay, and the crew says so. Stadium names and capacities are researched facts (college-03).
- CF-62 A weekly news network with previews, recaps and stories about the player's team. AUDIO FORM: the radio crew's weekly show (college-06). C1.4: no weekly show was among the studied broadcasts, but the school network's two-hour pre-game had the moves one needs (a look at the opponent with the series history, keys to the game, other scores, the polls); the radio study passes them to C2.6 (`spec/RADIO_COLLEGE_FOOTBALL_STYLE.md` sections 3 and 7).
- CF-63 A weather report before each game, weather by region and month that changes during the game. BUILD: rain, snow, wind, heat and cold change the kick, pass and fumble numbers; the crew reports it; rain and wind are sound beds.

## 4. The player career (LATER, phase CP12)

The model: make a player, play up to five high school games whose big moments earn scholarship offers, sign with a school, then live week by week (studies, leadership, public image, fitness, practice drills that earn the coach's trust), win the job, play only his own snaps with a grade for each, take awards, transfer or stay, and leave for the draft with a legacy score. Eight positions in the model: quarterback, halfback, wide receiver, tight end, edge rusher, middle linebacker, cornerback, free safety (SRC-SECONDARY, [CP-RTGPOS]).

- CF-64 All of that as an audio career: BUILD in CP12, after 1.0. It needs a new way to play (one player's choices on each snap, spoken quickly) that deserves its own design session and its own listening tests. The Dynasty does not wait for it.
- CF-65 Paid skill points: NOT BUILT.

## 5. On the field

### 5.1 Playbooks and schemes (details in college-05)

- CF-66 One playbook for every team, built around what that team really runs, and style playbooks. The model's offensive styles (SRC-SECONDARY, [CFBGG-PB]): air raid, a fast spread with tight splits, multiple, option, pistol, power spread, pro style, run and shoot, spread, spread option, veer and shoot. Defensive families: 3-2-6, 3-3-5, 3-4, 4-2-5, 4-3, multiple, each played as man, man pressure, shell, zone, zone pressure or multiple (31 defensive books, SRC-OFFICIAL [GP]). BUILD: every style as the game's own playbook, every team mapped to a style from researched facts about its coaches' schemes. The service academies' flexbone and the wing-T are added although the model has no book of that name.
- CF-67 Run concepts: power, counter, trap, wham, duo, inside and outside zone, veer, midline and triple option, speed option, zone read, jet sweeps. Run-pass options where the defense's read decides. Option routes. Wildcat and trick packages. BUILD (rule 0.20: every real play and every play of the model, as concepts).
- CF-68 Signature formations of real teams: BUILD as formation names in a team's playbook where the formation is a football fact.

### 5.2 Before the snap

- CF-69 Offense: audibles, hot routes, formation shifts and motion, protection calls, hurry-up and no-huddle. BUILD as short menus on the keys the NFL game already has (O for formation and tempo, R for the receiver, the audible menu). Tempo matters far more in college: C2.3 designs it first.
- CF-70 Defense: press or back off, shade inside or outside, commit to the pass or the run, double a receiver, show blitz, stunts, zone depth. BUILD as a short adjustments menu (the NFL game has L for the blitzer; this widens it).
- CF-71 Saved sets of adjustments applied with one key (the model: ten carried into a game). BUILD: up to ten named presets, each said in one sentence.
- CF-72 The coach's two dials: gap discipline and aggression (more penalties and faster tiring when aggressive). BUILD.

### 5.3 Playing the snap

- CF-73 Stick skills (timed catches, tackle types, the stiff arm, the sneak meter, pass placement, the kick meter): the model's hands-on control. This game is turn-based like Jim Kitchen's, and stays so. AUDIO FORM where a timed key adds something a blind player can enjoy without sight: the kick (a rising tone, press at the right moment) and the option pitch (give, keep or pitch on a sound cue) are designed and tried in C2.3 as OPTIONAL settings, off by default until the owner has heard them. Everything else: NOT BUILT as real-time control; its effect lives in the outcome models.
- CF-74 Coach mode (the computer plays the snap, the person calls the plays): this IS the game's normal way to play. Its options are BUILD: let the computer call my defense, call my offense, suggest a play (the W key exists), set the primary receiver (the R key exists).

### 5.4 Settings

- CF-75 Four levels of difficulty. BUILD.
- CF-76 Quarter length, the play clock on or off, a faster clock, the coin toss, injuries, tiring, wear, how often each penalty is called. BUILD.
- CF-77 Sliders for the person's side and the computer's side (pass accuracy, blocking, catching, ball security, interceptions, tackling, kicking). BUILD as a spoken list with Left and Right; they scale the outcome models.

## 6. Create a school

- CF-78 Make a new school: its name, its nickname, its city and state (which sets nearness to home for recruits and the weather), its conference, its stadium name and size, its playbook style, its rivals (up to five), its roster (generated, each man with a position and class year) and its history lines. Put it into a dynasty in place of any school. BUILD.
- CF-79 The look of the school (logos, uniforms, field art, stadium models, crowd colours): NOT BUILT: nothing to see.
- CF-80 The school's sound: the model lets a creator layer chants, band pieces, sound effects and a fight song on game events. AUDIO FORM and BUILD: this is the natural home of the owner's rules 0.14 and 0.31. Every school has sound slots (its fight song, its touchdown sound, its first-down chant, its third-down noise, its entrance) that play the player's own files when he puts them in the school's folder; the project ships none that it has no rights to.

## 7. Sound and broadcast

The model's recorded commentary, real announcers, licensed music and recorded bands are not copied and not imitated. What is taken is the list of things a broadcast does.

- CF-81 A broadcast crew that remembers earlier plays and the season, tells rivalry stories, previews the matchup at the start of a drive, gives scores from other games at the breaks and at halftime, and follows the Heisman race. BUILD: the made-up radio crew of rule 0.27, with new made-up names for the college game, modelled on real college radio broadcasts (rule 0.33, session C1.4). C1.4 DONE: five whole college radio broadcasts studied (D-1051). Measured: the class year, the home town, the coach as Coach, the polls, the conference race and other games' scores are the college moves; rivalry, traditions, students and the award race are rare during play and kept for the sign-on, the half and the final. The guide is `spec/RADIO_COLLEGE_FOOTBALL_STYLE.md`; the crew's kind (neutral or home) is Q-1045 for C2.6.
- CF-82 A sideline reporter for injuries, weather and momentum. BUILD (the NFL game has one). C1.4: every studied network had a sideline reporter, with short reports on a player's health, the weather and the crowd, and the coach at the half (guide sections 3 and 5).
- CF-83 A halftime show with the other games' scores "in progress" or "final". BUILD: in a dynasty the other games of the week are simulated to halftime first, so the scores are true. C1.4: confirmed by the calls: the scores of other games come at the breaks and the half, never during a play, and the half's scoreboard names the conference first, then the ranked teams (guide section 3).
- CF-84 A second announcing team: BUILD as a second made-up crew with other voices, chosen by chance or by the size of the game. LATER if the first crew's lines take all the time.
- CF-85 Crowd: team chants, kickoff chants, the student section, themed crowds. AUDIO FORM: generic crowd beds and swells made by the project; team chants only as slots for the player's own files (CF-80).
- CF-86 Bands, fight songs, drumlines: slots for the player's own files; a made drumline cadence from the game's tone generator may be proposed in the sound session (rule 0.31 decides: nothing plays unless the player or the developer adds it). C1.4: how much a crew talks about the band depends on the call (none on the 2010 school network, about ten times an hour on the 1946 national call, a halftime feature on the HBCU network); the guide's band move is for a crew set to talk about it, and the music stays the player's slot.
- CF-87 Team entrances, mascots, traditions: AUDIO FORM: one sentence from the crew about a school's tradition before a home game, from a researched list of facts, and a sound slot. C1.4: traditions came up less than once an hour during play, so one sentence before the kick-off of a home game is the right size (guide section 5).
- CF-88 Separate volumes for the commentary, the crowd, the band, the field sounds and the menus. BUILD (F11 exists; add the new groups).
- CF-89 A stadium announcer and a referee over the microphone. BUILD (the NFL game has the referee).

## 8. Summary of what is not built, and why

- Online ranked play, the card mode, paid items of any kind: the game is free, offline, open source.
- The mascot game and everything that is only a picture: nothing to hear.
- Real-time stick control: the game is turn-based by design; two optional timed moments are tried.
- EA's own names, texts, ability names, ratings and numbers; recorded commentary, licensed music, logos, uniforms: never copied.
- Export to the NFL game: not owed; a note for a later idea (a college player's name and position could seed the owner's NFL Football 4 draft class).

## 9. What the first pass could not confirm

C1.3a settles these from EA's pages or records them as unknown:

C1.3a: settled in `spec\CFB27_FEATURE_RESEARCH.part01.md` section 3 (Q-1019 answered). In short: the model plays the FBS only; it names a media poll and the committee's ranking; EA states no bowl list, tempo choices, quarter-length values, board size, offer cap, penalty list, pregame or postgame show, salary or contract length; it has a stadium announcer as sound and a yearly coach-point award per job.

- Whether the model's FCS teams are real; its list of bowls; whether it has a coaches' poll by name.
- The exact order of the offseason weeks and the number of portal weeks.
- The size of the recruiting board, the scholarship offer cap, the full list of pitches and deal-breakers, the pipeline regions.
- The model's tempo options, option play types, trick plays, quarter-length choices and full penalty list.
- Whether the model has a full pregame and postgame show and a stadium announcer.
- Coach contract lengths and salaries.

## 10. Source keys

EA's own pages (SRC-OFFICIAL), all under https://www.ea.com/games/ea-sports-college-football/college-football-27/ :

- [FAQ] faq
- [WELCOME] news/welcome-to-college-football-27
- [DYN] news/college-football-27-dynasty
- [RTG] news/college-football-27-road-to-glory
- [GP] news/college-football-27-gameplay
- [PRES] https://www.ea.com/games/ea-sports-college-football/news/college-football-27-presentation
- [RATINGS] news/college-football-27-team-ratings
- [TOUGH] news/college-football-27-toughest-places-to-play
- [LAUNCH] https://careers.ea.com/news/college-football-27-launch
- [ABLE] https://www.ea.com/able/resources/ea-sports-college-football/college-football-27 (EA's accessibility page: its list of volume sliders and menu narration is useful for this game)
- The title updates of July, August, September and October 2026 under news/.
- The College Football 26 deep dives (baseline for what 27 kept): https://www.ea.com/games/ea-sports-college-football/college-football-26/news/cfb26-campus-huddle-dynasty-deep-dive and .../college-football-26-campus-huddle-gameplay-deep-dive

Other sites (SRC-SECONDARY):

- [CFBGG-PB] https://collegefootball.gg/playbooks/
- [CP-RTGPOS] https://clutchpoints.com/gaming/college-football-27-all-road-to-glory-positions-templates
- https://dynastycentral.gg/college-football-27/dynasty-guides/how-to-start-a-dynasty and .../recruiting-guide
- https://clutchpoints.com/gaming/college-football-27-dynasty-guide
- https://collegefootball.gg/how-each-teams-recruiting-hours-are-determined-in-cfb-27/
- https://en.wikipedia.org/wiki/EA_Sports_College_Football_27

The pages were read through a tool that summarizes, so every number of the model in this file is "as reported once". C1.3a: every page above was read again in full on 2026-12-11, in a browser as a person reads, because EA's robots file reserves its rights against scraping and text and data mining (D-1042); the dates and the added pages (EA's help article on recruiting, a fan site's recruiting guide) are in the research file's section 2. The numbers do not matter for the build: the game's own numbers are designed and calibrated in its own sessions (college-06), never taken from the model.

## 11. Added in the review of 2026-12-10 (CF-90 to CF-114)

A second pass over the plan found features that a college football game by ear needs and that sections 2 to 7 did not name. Most are not copies of anything in the model game: they are the audio forms of what a sighted player simply reads off a screen (a box score, team ratings, a long list he can scan), and the ways to play that keep a long game short. Each has a verdict and the session that carries it (college-07, "The review of 2026-12-10"). C1.5 takes them into the requirements with the others.

### 11.1 Ways to play

- CF-90 A single season: one team, one real season (the schedule, standings, polls, the title game, a bowl or the playoff) with no recruiting, no budget and no offseason. BUILD. It is the Dynasty's frame with the offseason switched off and an end after the last game. Why: the NFL game let a player play one season; when the Classic mode leaves (CD-5) the college game would have nothing between one game and a whole career. Design C2.4a, build C7.3.
- CF-91 Listen to a game: the computer runs both teams and the radio crew calls the whole game. Pause, a faster or slower pace, skip to the next score or the next quarter. In a dynasty any other game of the week can be listened to. AUDIO FORM of the model's watch mode, BUILD. It costs little, and it is the project's best test of the broadcast by ear. C6.3b.
- CF-92 Two players at one keyboard in Play Now: each calls his own side in turn, as DY-55 does inside a dynasty. BUILD if C2.1 finds that "the computer's side" is one seam in the engine; LATER if it is spread about. C0.3 records what the NFL base has today. C2.1: not one seam (about 80 to 95 places in 22 files), but DY-55 needs the same work in C7.11, so CF-92 is built there with it, first heard 0.5.0 (D-1069); the secret call and the T key's owner are asked on GitHub (Q-1047, Q-1048).
- CF-93 Play only part of a game: only my offense, only my defense, or only the key moments (third and fourth downs, the red zone, the last two minutes of a half, overtime). The rest is simulated, and the crew says in two or three sentences what happened. BUILD. It widens CF-14. Why: a whole game by ear is long, and a season is twelve of them. C6.3b for Play Now, C7.1 for the dynasty's week.
- CF-94 The length of a game, said: C0.3 measures how many minutes a whole game takes to hear today at the default settings; the quarter-length menu then says the minutes ("about 25 minutes") and has a short-game preset. BUILD. C6.3a.
- CF-95 The spring game: after spring practice in a dynasty's offseason, the first team of the player's own roster against the second. No result counts; injuries from it are a setting, off by default. It is the first hearing of the new class. LATER, unless C2.4c finds it nearly free.
- CF-96 A favourite school: asked once at the first start and never required. Play Now starts on it; its score is read first among the scores from other games; "quick game" plays it against its main rival with three presses of Enter. BUILD. C6.3a.

### 11.2 Hearing what a screen shows

- CF-97 Statistics by ear. In a game, at any time: the box score (team totals, then each side's leaders in passing, rushing, receiving, defense and kicking), the drive summary and the scoring summary; after the game the same, with the player of the game. In a season or a dynasty: the leaders of the nation and of the conference by category, the teams ranked on offense and defense, one player's season and career lines. BUILD. Always a list read by category with letters to jump, never a table. C6.3b for the game, C7.3 for the season.
- CF-98 Results as text files: when the player asks, a game's summary (box score, scoring plays, drives) and in a dynasty a season's report (schedule and results, standings, poll finish, awards, the recruiting class) are written as plain text into his own folder, to read with his screen reader or to send to a friend. BUILD. C6.3b, C7.3.
- CF-99 Team ratings in every team choice: overall, offense, defense and special teams (the game's own numbers from public facts, college-03), the style of its offense and defense, its conference and last season's record; in a dynasty its poll rank. One sentence, said after the school's name when the player stops on it. BUILD. C4.1 and C4.3.
- CF-100 Who is favoured: before a game the crew names the favourite and by about how many points, from the game's own power rating (the same rating the fast simulation and the polls use: DY-51, DY-39). In a dynasty the week's menu says the chance in a word (heavy favourite, toss-up, long shot). BUILD. C2.5 designs the rating, C6.1 writes the words.
- CF-101 Sound cues in place of a scoreboard: a short made sound for a first down, a flag, a turnover, a score, the Two-Minute Timeout and a review, each with its own switch and one switch for all; and a field-position cue before a play (one or two words such as "midfield" or "red zone", or a short tone whose place between the left and the right speaker runs from one goal line to the other). AUDIO FORM, OPTIONAL. Rule 0.31 holds (the score cue is not a celebration and is off by default) and so does rule 0.40 (one whistle). Which cues are on by default is settled by the owner's ear at gate G4. Design C2.6, build C6.2.
- CF-102 Long lists by ear. Every list longer than a page (266 schools, 105 players, about 4,000 prospects, about 2,000 portal players, the record book) has the same five things: the count said first ("42 players"), letters to jump, a filter (position, class year, state, stars, conference), a sort order the player chooses, and find by name with typed letters (as N finds a play today). BUILD once, as one list component in C4.1, used by every later menu. Rule 0.28 part 2 (everything is found) depends on it at this size.
- CF-103 "What is different from the N. F. L. game": one help page and one guide file that say the twenty or so differences a player will notice (one foot in bounds, overtime, the clock after first downs, targeting, the kickoff, no trades, recruiting, polls and bowls). BUILD. C3.8 for the rules, C7.11 for the Dynasty.
- CF-104 A braille display: the owner's objective sends all text to speech, and that is what is built. Whether the same text should also go to a braille display through the screen reader (for deaf-blind players) is the owner's choice: question CQ-80. NOT BUILT unless he asks.

### 11.3 The game around the game

- CF-105 The player's own playbook and call sheets: he builds a playbook from every play (add, remove, order), saves several by name, and marks plays for situations (third and short, third and long, the red zone, the goal line, the two-minute drill, backed up near his own goal). In that situation the play menu offers his marked plays first. It grows out of the favourites (F, plus and minus) and the W key. BUILD. C5.3.
- CF-106 Player types by position (the football idea: a pocket passer or a runner at quarterback, a power back or a quick one, a slot receiver, a press corner): the game's own short list and names, said on rosters and on prospects in one or two words. They feed the option and keeper models and the scheme fit (college-05 section 5). BUILD. C2.5 defines the list, C4.3 assigns from public facts, C7.6 gives them to prospects.
- CF-107 Edit a team outside a dynasty: a player's name, number, position inside his family, class year and ratings within bounds; saved as a custom roster that Play Now and a new dynasty can use and that an update of the real rosters never overwrites. BUILD. C4.3.
- CF-108 Share by file: a created school (CF-78), a custom roster (CF-107), a playbook (CF-105), a custom conference set-up (CF-49) and a coach are each one small text file in the player's folder that another player can put into his. A damaged or foreign file is refused in one sentence (the NFL game's healing code). BUILD. This is the offline answer to the model's online sharing. C7.10.
- CF-109 A scouting report on the next opponent in a dynasty's week: its record and rank, its styles, what it calls most on first and on third down, its three best players, who is hurt, and its weakness in one sentence. BUILD. C7.1 for the facts, C7.11 for the words.
- CF-110 The place as data: a dome or open air (no weather in a dome), grass or turf, the altitude (kicks carry farther and visitors tire a little sooner in the mountains), the hour of the kickoff (day or night: the temperature, and a night crowd is louder). BUILD. The fields are in college-03 section 10. C6.2.
- CF-111 College moments the crew and the crowd mark: homecoming, senior day, a rivalry trophy changing hands, the win that makes a team bowl eligible, a coach's milestone win, and the crowd on the field after a big upset at home (a swell of the crowd bed and two sentences; no celebration sound, rule 0.31). AUDIO FORM. C6.1 and C6.2.
- CF-112 A new version, on request: F9, About says the installed version and, when the player asks, whether GitHub has a newer release and what its changelog section says. Never by itself (rule 0.15). BUILD if the NFL base lacks it; C0.3 records that. C4.5.
- CF-113 Data updates that stay small: the repository's data folder has a manifest (the data's date and one hash a file). "Get the latest rosters, teams and schedule" downloads only the files that changed, checks every hash, never replaces a good file with a bad one, and says in one sentence when there is no network. BUILD. With one file a team (college-03 section 8) a whole download would be hundreds of requests each time. Design C2.5, build C4.5.
- CF-114 Saves that outlive test builds: from test build 0.3.0 on, a dynasty saved by an older build is opened and mended by every newer one (rule 0.32 part 4), or refused in one plain sentence that names the build that can still open it. A test opens one kept save of every published build. BUILD. Testers play a dynasty for weeks; a build that orphans it loses the tester. C7.1 sets the rule, C7.4, C7.13 and C8.3 test it.

## 12. Added in C1.3a (CF-115 to CF-119)

Concepts of the model that no item above covered, found when EA's pages were read in full on 2026-12-11. The full text, sources and dates: `spec\CFB27_FEATURE_RESEARCH.part02.md` section 8.

- CF-115 The coach experience speed: a dynasty setting of three speeds that applies to every coach, the computer's too. BUILD. C2.4a.
- CF-116 A real play clock for the person's calls, with a warning tone before the cutoff (the model's coach mode closes the talk to the quarterback at 15 seconds and warns with a sound). OPTIONAL, off by default; C2.3 designs it with tempo; the owner's ear at gate G4 keeps or drops it (D-1043).
- CF-117 Growth by hand: the coach spends a player's growth points himself. LATER (after 1.0). C2.4c records it.
- CF-118 Spoken hints, off, on or adaptive. LATER unless C6.3a finds it cheap.
- CF-119 Who is on the field, before the snap: one key reads the eleven men with their wear in a word, Enter swaps one, another key puts the starters back. BUILD. Design C2.3, built with the depth chart (rules 0.30, 0.34); keys in the master list (rule 0.24), never T.

## 13. Added in C1.5 (CF-120 to CF-125)

Requirements the plan held in `college-05` and `college-03` without an ID, found when the requirements were merged on 2026-12-11 (`spec\COLLEGE_REQUIREMENTS.part05.md` section 10, D-1053). Each now has its line, its session and its test in the requirements.

- CF-120 The computer coach's game management under college rules: fourth downs, the try and the two-point choice, overtime, the late clock, kicks, accepting or declining penalties, routs, resting starters (`college-05` section 10.1). BUILD. Design C2.3, build C5.3, fit in C5.4; the W key's suggestion uses the same tables.
- CF-121 The outcome models calibrated to college numbers, level by level: the gap between unequal teams, kicking by distance, the option and run-pass-option models (`college-05` section 6). BUILD. Design C2.3, build C5.4, with the published rates and stated defaults while there is no CollegeFootballData key (Q-1043).
- CF-122 The defensive calls of college football: the base fronts (4-2-5, 3-3-5, 3-2-6, the tite and three-high forms), coverages, pressures, the read tags against the option, field and boundary alignment (`college-05` section 3.6, D-1049). BUILD. Design C2.3, build C5.1.
- CF-123 College special-teams plays and choices: the sky kick, the surprise onside kick, the kick-off fair catch, the rugby and shield punts, the quick kick, the swinging gate, the jumbo package (`college-05` section 3.7, D-1050). BUILD. Design C2.3, build C5.1; the kicking rules themselves are C3.5's.
- CF-124 A plain description of every new play, front and choice (rule 0.25, at most 35 words), the glossary's college words and the plays guide made from them (`college-05` section 7). BUILD. C5.6.
- CF-125 Names said right: the spoken form and the voices' respelling of every school, nickname, stadium and trophy that a voice gets wrong, and of players' names by rule, the schools' printed guides and the customize file (`college-03` section 10, Q-1017). BUILD. Design C2.5, build C4.1 and C4.3.
