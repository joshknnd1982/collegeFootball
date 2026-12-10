# college-03: the teams, the players, the coaches and where the data comes from (rules r7, r13)

Written 2026-11-13 in the planning session. First research pass. Session C1.2 (college-07) confirms every line from the sources themselves and writes `spec\COLLEGE_TEAMS_RESEARCH.md` and `spec\COLLEGE_DATA_SOURCES.md`. Tags: SRC-OFFICIAL (the governing body's or the provider's own page or endpoint), SRC-SECONDARY (Wikipedia or the press), UNVERIFIED, MEASURED (tested by a live read-only request on 2026-11-13).

STATUS 2026-12-10, C1.2 DONE: every line was checked against the sources in `spec\COLLEGE_TEAMS_RESEARCH.part01.md` and `part02.md`, `spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md` and `part02.md` and `spec\COLLEGE_DATA_SOURCES.md`; where they differ, the research wins (D-1033), and the lines below carry a "C1.2:" note with the correction.

## 1. How many teams "all U.S. college football teams" is

- NCAA Football Bowl Subdivision (FBS): 138. SRC-OFFICIAL, the NCAA Directory API returned 138 records: https://web3.ncaa.org/directory/api/directory/memberList?type=12&division=I-FBS&sportCode=MFB
- NCAA Football Championship Subdivision (FCS): 128. SRC-OFFICIAL, same API with division=I-FCS.
- NCAA Division II: 161. SRC-OFFICIAL, division=II. (Wikipedia says 160.)
- NCAA Division III: 244. SRC-OFFICIAL, division=III.
- NAIA: 96. SRC-SECONDARY: https://en.wikipedia.org/wiki/List_of_NAIA_football_programs . C1.2: CONFIRMED, 96 in 9 conferences on the NAIA's own statistics site (SRC-OFFICIAL, spec\COLLEGE_TEAMS_RESEARCH.part01.md section 6).
- Junior colleges, NJCAA: about 50 (Division I 35, Division III 15). SRC-SECONDARY: https://en.wikipedia.org/wiki/2026_junior_college_football_season . C1.2: CORRECTED, 59 on the NJCAA's own team list (35 Division I, 15 Division III, 9 with no division named; SRC-OFFICIAL, spec\COLLEGE_TEAMS_RESEARCH.part01.md section 7.1).
- Junior colleges, California (3C2A, the former CCCAA): about 65. SRC-SECONDARY, same page. C1.2: CONFIRMED, 65 (the SCFA 35, the NCFC 30; SRC-OFFICIAL, spec\COLLEGE_TEAMS_RESEARCH.part01.md section 7.2).
- Sprint football (a weight-limited game): about 15. Club football: 14. The NCCAA no longer has football. C1.2: the Collegiate Sprint Football League has 10 in 2026 (the Midwest league not read); club football 13 (the NCFA's 2026 guide).
- Total: 671 NCAA schools; 767 with the NAIA; about 880 with the junior colleges; about 910 with sprint and club. C1.2: 891 with the junior colleges.

The order in which the game gets them (decision CD-4 in college-00): FBS and FCS in version 1.0 (266 schools, as real schools with real rosters, which is already more than the model game has); Division II, Division III and the NAIA in the versions after it (501 more); the junior colleges last (about 115), first as the place transfers come from. Sprint and club football are not planned. The team database, the save file and the menus are built for all levels from the first day, so a later level is a data update and a play-off bracket, not a rebuild.

## 2. The FBS in 2026: 10 conferences and 2 independents

Member names SRC-SECONDARY (https://en.wikipedia.org/wiki/List_of_NCAA_Division_I_FBS_football_programs), the count of each conference checked against the NCAA Directory (SRC-OFFICIAL).

- ACC (17): Boston College, California, Clemson, Duke, Florida State, Georgia Tech, Louisville, Miami (Florida), NC State, North Carolina, Pittsburgh, SMU, Stanford, Syracuse, Virginia, Virginia Tech, Wake Forest.
- American (14): Army, Charlotte, East Carolina, Florida Atlantic, Memphis, Navy, North Texas, Rice, South Florida, Temple, Tulane, Tulsa, UAB, UTSA.
- Big 12 (16): Arizona, Arizona State, Baylor, BYU, Cincinnati, Colorado, Houston, Iowa State, Kansas, Kansas State, Oklahoma State, TCU, Texas Tech, UCF, Utah, West Virginia.
- Big Ten (18): Illinois, Indiana, Iowa, Maryland, Michigan, Michigan State, Minnesota, Nebraska, Northwestern, Ohio State, Oregon, Penn State, Purdue, Rutgers, UCLA, USC, Washington, Wisconsin.
- Conference USA (10): Delaware, FIU, Jacksonville State, Kennesaw State, Liberty, Middle Tennessee, Missouri State, New Mexico State, Sam Houston, Western Kentucky.
- MAC (13): Akron, Ball State, Bowling Green, Buffalo, Central Michigan, Eastern Michigan, Kent State, Miami (Ohio), Ohio, Sacramento State, Toledo, UMass, Western Michigan.
- Mountain West (10): Air Force, Hawaii, Nevada, New Mexico, North Dakota State, Northern Illinois, San Jose State, UNLV, UTEP, Wyoming.
- Pac-12 (8): Boise State, Colorado State, Fresno State, Oregon State, San Diego State, Texas State, Utah State, Washington State.
- SEC (16): Alabama, Arkansas, Auburn, Florida, Georgia, Kentucky, LSU, Mississippi State, Missouri, Oklahoma, Ole Miss, South Carolina, Tennessee, Texas, Texas A&M, Vanderbilt.
- Sun Belt (14), the only conference with divisions. East: Appalachian State, Coastal Carolina, Georgia Southern, Georgia State, James Madison, Marshall, Old Dominion. West: Arkansas State, Louisiana, Louisiana Tech, South Alabama, Southern Miss, Troy, ULM.
- Independents (2): Notre Dame, UConn.

Conference title games (SRC-SECONDARY, https://fbschedules.com/college-football-conference-championship-games/): the Sun Belt plays East champion against West champion; the other nine play the first against the second of the standings. The exact tie-breakers of each conference are UNVERIFIED and are read from each conference's own page in C1.2. From the 2027 season the four power conferences stop playing title games (college-02 section 10), so the conference rules are data per season. C1.2: read and CONFIRMED, with who hosts (a neutral site for the ACC, Big 12, Big Ten, SEC and MAC; the higher team's home for the other five) and each conference's tie-breakers; the four power conferences each said 2026 is their last title game (spec\COLLEGE_TEAMS_RESEARCH.part01.md sections 3.2 to 3.4, D-1038).

The moves of 2026 (so C1.2 can check them): Boise State, Colorado State, Fresno State, San Diego State and Utah State from the Mountain West and Texas State from the Sun Belt to the Pac-12; Louisiana Tech to the Sun Belt; UTEP and Northern Illinois to the Mountain West; North Dakota State (to the Mountain West) and Sacramento State (to the MAC) up from the FCS. Announced: James Madison to the American by 2028. C1.2: CORRECTED, James Madison joins the American on 2027-07-01 (both conferences' releases of 2026-11-19); every 2026 move above is CONFIRMED on the new conference's standings.

## 3. The FCS and the lower levels

FCS, 13 conferences and independents (SRC-SECONDARY for names: https://en.wikipedia.org/wiki/List_of_NCAA_Division_I_FCS_football_programs ; counts checked against the NCAA Directory):

- Big Sky (13): Cal Poly, Eastern Washington, Idaho, Idaho State, Montana, Montana State, Northern Arizona, Northern Colorado, Portland State, Southern Utah, UC Davis, Utah Tech, Weber State.
- CAA Football (13): Albany, Bryant, Campbell, Elon, Hampton, Maine, Monmouth, New Hampshire, North Carolina A&T, Rhode Island, Sacred Heart, Stony Brook, Towson.
- SWAC (12, two divisions and a title game): Alabama A&M, Alabama State, Alcorn State, Arkansas-Pine Bluff, Bethune-Cookman, Florida A&M, Grambling State, Jackson State, Mississippi Valley State, Prairie View A&M, Southern, Texas Southern.
- Pioneer (11): Butler, Davidson, Dayton, Drake, Marist, Morehead State, Presbyterian, St. Thomas, San Diego, Stetson, Valparaiso.
- Patriot (10): Bucknell, Colgate, Fordham, Georgetown, Holy Cross, Lafayette, Lehigh, Richmond, Villanova, William and Mary.
- Southern (10): Chattanooga, The Citadel, East Tennessee State, Furman, Mercer, Samford, Tennessee Tech, VMI, Western Carolina, Wofford.
- Southland (10): East Texas A&M, Houston Christian, Incarnate Word, Lamar, McNeese, Nicholls, Northwestern State, Southeastern Louisiana, Stephen F. Austin, UTRGV.
- Missouri Valley Football (9): Illinois State, Indiana State, Murray State, North Dakota, Northern Iowa, South Dakota, South Dakota State, Southern Illinois, Youngstown State.
- Ivy (8): Brown, Columbia, Cornell, Dartmouth, Harvard, Penn, Princeton, Yale.
- Ohio Valley (8): Charleston Southern, Eastern Illinois, Gardner-Webb, Lindenwood, Southeast Missouri State, Tennessee State, UT Martin, Western Illinois.
- United Athletic (8): Abilene Christian, Austin Peay, Central Arkansas, Eastern Kentucky, North Alabama, Tarleton State, West Florida, West Georgia.
- Northeast (8): Central Connecticut, Duquesne, LIU, Robert Morris, Stonehill, Wagner, Mercyhurst, New Haven.
- MEAC (6): Delaware State, Howard, Morgan State, Norfolk State, North Carolina Central, South Carolina State.
- Independents: Merrimack, Chicago State (the NCAA Directory shows Chicago State under the Northeast: C1.2 settles it). C1.2: Chicago State is an independent in 2026 (its first season) and in the Northeast Conference from 2027, eligible for the FCS playoffs from 2027 (the NCAA's FCS manual; D-1037). Every FCS list and count above is CONFIRMED by the conferences' own pages; the Big South's two schools play in the Ohio Valley.

Division II, 16 conferences, 161 schools (SRC-OFFICIAL, NCAA Directory): Pennsylvania State Athletic 15, Northern Sun 14, SIAC 13, Great American 12, CIAA 11, Rocky Mountain 10, South Atlantic 10, Lone Star 10, Great Midwest 10, MIAA 10, Mountain East 10, Great Lakes Valley 9, Northeast-10 8, GLIAC 8, Conference Carolinas 7, Gulf South 3, one independent. C1.2: CONFIRMED; the one-school difference with Wikipedia is most likely Sul Ross State, marked as reclassifying to Division II (INFERRED); the game uses 161 (D-1037).

Division III, 29 conferences, 244 schools (SRC-OFFICIAL, NCAA Directory): from the Presidents' Athletic (12) and the Midwest (11) down to conferences of 6; the full list is one API call and goes straight into the team database.

NAIA, 9 football conferences, 96 schools (SRC-SECONDARY): Heart of America 15, Frontier 14, Kansas Collegiate 12, Mid-States 12, Great Plains 11, Sooner 9, Sun 8, Appalachian 7, Mid-South 6, two independents. C1.2: CONFIRMED on the NAIA's own statistics site (SRC-OFFICIAL), every member by name in spec\COLLEGE_TEAMS_RESEARCH.part01.md section 6.

Play-offs by level (SRC-SECONDARY, college-02 section 10): FCS 24 teams, Division II 32, Division III 40, NAIA 20 (2025). The Ivy League's and the SWAC's and MEAC's own postseason customs (the Celebration Bowl between the MEAC and SWAC champions) are read in C1.2. C1.2: the NAIA's 20 CONFIRMED for 2026; the Celebration Bowl and the playoffs' rules in spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md section 4; only the SWAC has an FCS title game.

## 4. Where the data comes from

The standing rules decide the order: official sources first (rule 0.32: "for college football the schools' own pages"), compared with a second reliable source, never an AI summary of a page, facts only, with the sources, the date and the terms recorded.

### 4.1 The team list: the NCAA Directory API

- https://web3.ncaa.org/directory/api/directory/memberList?type=12&division=I-FBS&sportCode=MFB (and I-FCS, II, III). No key. MEASURED: it answers with every football school, its conference, nickname, state, colours, the address of its athletics site, and an organisation ID.
- It is the base of the team database for the 671 NCAA schools. Its terms were not checked (C1.2). It has no stadium data. C1.2: the API answered 403 to a plain request this time; its own terms could not be read and NCAA.org's terms bar scraping, so no script reads it; the list was read by hand in its own search form, and the update script reads the conferences' pages instead (D-1041).
- The NAIA and the junior colleges have no such list that answered a request: their base lists come from Wikipedia's lists and each school's own site.

### 4.2 Rosters

- The schools' own athletics sites are the primary source and for Division III, the NAIA and the junior colleges the only complete one. MEASURED: three kinds of page. (1) Classic Sidearm pages: HTML with a block for each player and schema.org "Person" data. (2) New Sidearm pages: the roster inside the page's state data. (3) PrestoSports sites, with other paths. A page is 2 to 4 MB. The usual fields: number, name, position, class year, height, weight, hometown, high school. The NCAA Directory gives each school's site address, so the roster page can be found by script. Terms differ by school; the script obeys robots.txt and waits between requests, as the NFL game's does.
- ESPN's public JSON (no key; undocumented). MEASURED: one call lists 763 college teams; a roster call needs `?limit=400` or it stops at 100 players. Complete for the FBS, good for the FCS, patchy for Division II, about half empty for Division III, empty for the NAIA. Disney's terms forbid automated access and building a dataset from its products (SRC-OFFICIAL, https://disneytermsofuse.com/english/ ). So: usable at most as a private cross-check in the maintainer's work folder, never as the published source. Decision CD-9 (college-00). C1.2: narrowed, Disney's terms bar even a private data set, so no script reads ESPN at all (D-1041).
- CollegeFootballData.com API (JSON, version 5; SRC-OFFICIAL: https://api.collegefootballdata.com/api-docs.json , https://collegefootballdata.com/api-tiers , https://collegefootballdata.com/terms ). A free key gives 1,000 calls a month. It has teams with stadiums and capacities, rosters (a whole level in one call), games and results, records, head coaches, the history between two teams, recruiting and portal lists and rankings, for the FBS, the FCS, Division II and Division III; no NAIA, no junior colleges, no depth charts, no coordinators. Its terms allow use and private caching and forbid republishing the data as a dataset or a raw mirror. So: the second source for the comparison and the source of stadiums, schedules and results that are then written into the game's own files as facts; before the game publishes a roster file that was checked against it, the operator is asked (owner-needed only if he answers with conditions). It needs a free API key: an owner step (a sign-up), asked once in C1.2. C1.2: terms CONFIRMED (spec\COLLEGE_DATA_SOURCES.md section 2.3); CFBD stays a private cross-check and the published files hold facts from the schools' and conferences' pages (D-1041); the key asked once (Q-1001).
- stats.ncaa.org has rosters for all three NCAA divisions but refused every plain request (bot protection): not usable by script.
- The open data of the "cfbfastR" project on GitHub (rosters as files, updated weekly, no licence stated) comes from CollegeFootballData and ESPN, so their terms follow it.
- Player IDs: each source has its own (ESPN's athlete number is the most widely used). The college roster file needs an ID of its own for every player, made by the script and kept from pull to pull, with the sources' IDs beside it in the maintainer's private settlements file. Rule 0.34 forbids linking sources by look-alike names.

### 4.3 Depth charts

- No free API has college depth charts (ESPN answers "not supported" for college: MEASURED).
- The schools' weekly game notes (PDF) carry a two-deep for most FBS and many FCS teams. Below that, almost none.
- Ourlads publishes charts for about 134 FBS teams; they are its own editorial work and its terms were not found: a cross-check only. C1.2: CORRECTED, its terms (https://www.ourlads.com/tc/ ) forbid automated access and copying depth charts: Ourlads is not used at all (D-1041).
- So: FBS depth charts from the schools' game notes where they exist; everywhere else the game's staff model orders each position from the roster facts (class year, games started and played where a source has them), and the roster file says for each team whether its order is "from the school" or "by the staff model". Rule 0.30's sentence stands: no man is ever put at a position of another family.
- College rosters often give only a family ("OL", "DL", "DB", "ATH"). Rule 0.40 wants each real position on its own. The school's depth chart gives the exact place where one exists; where none does, the staff model assigns the place inside the family and the file marks it "assigned". C2.5 designs the college position list (the NFL game's 22, plus the nickel back and the edge or hybrid names college teams use).

### 4.4 Coaches

- Head coaches: the schools' pages, checked against CollegeFootballData. Coordinators (offense, defense, special teams): only the schools' staff pages and season articles; no free structured source (UNVERIFIED as a dataset). The update script reads each school's staff page; a settlements file holds the hand-checked ones. Rule 0.19: no typing of names.
- What each coach runs (his offense's and defense's style) is a football fact researched per team for the playbooks (college-05).

### 4.5 Schedules, results, stadiums, history

- The 2026 schedule and results: CollegeFootballData's games (or the conferences' own schedule pages), written into the game's own schedule file in the format the NFL game's calendar has, with the team IDs of the college database. Future schedules where the schools have published them; a generator for the rest (college-06).
- Stadium names, cities and capacities: CollegeFootballData's venues and the schools' pages. Facts.
- Rivalries and trophies, bowls, awards: section 6.
- Real history (past champions, all-time records): later, as a data file (CF-58).

### 4.6 Recruiting classes

- High school prospects are always made up by the game (decision CD-7): they are minors, and their ratings on the recruiting services are those services' own work. The game generates each class from name pools and from real numbers about where players come from (how many FBS players each state produces is a public fact, read in C1.2).

## 5. Real names: what is safe, and the one real risk

Not legal advice; the agent is not a lawyer (section 10 of the rule files).

- Facts are free. Names of schools, conferences, stadiums, bowls, trophies, awards and coaches, and a player's name, number, position, class, height, weight and hometown are facts; copyright does not protect them. What limits their use is each site's terms (section 4) and the right of publicity.
- School names: using a school's plain name to say which team is which is generally treated as far lower risk than its logos, word marks, mascot art or uniforms, which are licensed. This game has none of those. The README says the names are used descriptively and that no school, conference or the NCAA endorses the game.
- THE RISK, said plainly: real college PLAYERS in a game is exactly what the old NCAA Football video games were sued over. Two federal appeals courts ruled against the publisher in 2013 (Keller, 9th Circuit; Hart, 3rd Circuit; SRC-SECONDARY: https://www.espn.com/college-football/story/_/id/9525249/appellate-court-rules-ea-sports-sam-keller-case and https://www.crowell.com/en/insights/client-alerts/third-circuit-finds-that-use-of-a-college-football-player-s-likeness-in-a-video-game-violates-his-right-of-publicity ). Those games did not even print the names: they used the number, position, height, weight and home state. Today the publisher pays every player who opts in (reported at 600 dollars for the 2025 game and 1,500 for the later ones) and replaces every player who does not with a made-up one. A free, open-source, text-and-speech game with no pictures is much less like those games, and nobody is known to have tested such a case; but "free" is not a recognised exemption.
- The owner's rules already decide for real names (rules 0.19 and 0.32 for every football game, r13 for this one), on the same footing as the NFL game's rosters. The plan follows them, and builds four things that keep the risk small and let the owner change his mind in one step:
  1. The players are one data file apart from the program (as in the NFL game), so they can be changed or removed without a new program.
  2. The game can make every roster with made-up names at the same positions, class years and sizes ("made-up rosters" in the set-up of a dynasty and in Play Now). This is also what a brand-new level uses until its real rosters are researched.
  3. Removal on request: a line in the README, and a `removals.txt` the update script obeys, so a player who asks is replaced by a made-up man at once and stays so.
  4. Facts only: no photographs, no likeness, no ratings from a commercial game or a recruiting service; ratings are the game's own, from public facts.
- This is the one decision of the plan that only the owner can make (a public act with a legal side). It is asked once, before session C4.2 pulls the first rosters: real player names in the public repository (his rules as written), or made-up players by default with the real rosters fetched by each player's own copy of the game from the schools' pages on request. Recommended: the first, with the four safeguards, because it is what his rules say; the second is the safer one.

## 6. Names that are facts: bowls, rivalries, awards, polls

All SRC-SECONDARY from the pages named; C1.2 confirms each against the event's own page. Sponsor names are left out of the game's default words (they change every year and are trade marks); a customize file may add them. C1.2: confirmed against the events' own pages; the results are in spec\COLLEGE_TEAMS_RESEARCH.part02.md and spec\COLLEGE_SEASON_RULES_RESEARCH.part02.md.

### 6.1 The 2026-27 postseason

- The playoff (12 teams): first round 18 and 19 December 2026 on campus; quarterfinals in the Fiesta, Peach, Rose and Cotton Bowls; semifinals in the Orange and Sugar Bowls; the championship on 25 January 2027 in Las Vegas.
- The other FBS bowls (36): Salute to Veterans, Frisco Football Classic, San Juan, Boca Raton, Gasparilla, Myrtle Beach, Famous Idaho Potato, Puerto Rico, Cure, Independence, New Orleans, Armed Forces, Poinsettia, Frisco, New Mexico, Hawaii, Pinstripe, Fenway, Mayo, 68 Ventures, Cactus, Military, Holiday, Birmingham, Pop-Tarts, Alamo, Gator, Music City, ReliaQuest, Sun, Las Vegas, Texas, Citrus, First Responder, Arizona, Liberty. Each has conference tie-ins (the list with its tie-ins is in https://fbschedules.com/college-football-bowl-schedule/ and https://en.wikipedia.org/wiki/2026%E2%80%9327_NCAA_football_bowl_games ; two sources differ on a few, so the tie-ins are data to confirm). Some of these names ARE the sponsor (Pop-Tarts, ReliaQuest, 68 Ventures): C1.2 decides a plain name for each. C1.2: CONFIRMED, 36 bowls; plain names (D-1040): the Orlando Bowl (Pop-Tarts), the Hall of Fame Bowl (ReliaQuest), the Mobile Bowl (68 Ventures), the Charlotte Bowl (Duke's Mayo, the list's "Mayo"), the Idaho Potato Bowl; no official tie-in list for 2026 to 2031 exists; the table spec\college_bowls_2026.tsv.
- The Celebration Bowl: the MEAC champion against the SWAC champion (FCS).

### 6.2 Rivalry games and trophies (a first list; Wikipedia's list has 241)

Named games: the Iron Bowl (Alabama and Auburn), The Game (Michigan and Ohio State), the Army-Navy Game and the Commander-in-Chief's Trophy (Army, Navy, Air Force), the Red River Rivalry and the Golden Hat (Oklahoma and Texas), the Egg Bowl (Ole Miss and Mississippi State), the Apple Cup (Washington and Washington State), the Big Game and the Axe (California and Stanford), the Territorial Cup (Arizona and Arizona State), Clean Old-Fashioned Hate (Georgia and Georgia Tech), the Palmetto Bowl (Clemson and South Carolina), the Backyard Brawl (Pittsburgh and West Virginia), the Holy War (BYU and Utah), Bedlam (Oklahoma and Oklahoma State), the Lone Star Showdown (Texas and Texas A&M), the Third Saturday in October (Alabama and Tennessee), the Deep South's Oldest Rivalry (Auburn and Georgia), the Border War (Kansas and Missouri; also Colorado State and Wyoming for the Bronze Boot), the Sunflower Showdown (Kansas and Kansas State), Farmageddon (Iowa State and Kansas State), the Magnolia Bowl (LSU and Ole Miss), the War on I-4 (South Florida and UCF), the Shula Bowl (Florida Atlantic and FIU), the Rocky Mountain Showdown (Colorado and Colorado State), the Battle for Nevada and the Fremont Cannon (Nevada and UNLV), the Iron Skillet (SMU and TCU), the Battle for the Bones (Memphis and UAB), the Battle for the Belt (South Alabama and Troy), the South's Oldest Rivalry (North Carolina and Virginia), the Textile Bowl (Clemson and NC State).

Trophies: the Old Oaken Bucket (Indiana, Purdue), the Little Brown Jug (Michigan, Minnesota), Paul Bunyan's Axe (Minnesota, Wisconsin), the Paul Bunyan Trophy (Michigan, Michigan State), Floyd of Rosedale (Iowa, Minnesota), the Cy-Hawk Trophy (Iowa, Iowa State), the Heroes Trophy (Iowa, Nebraska), the Heartland Trophy (Iowa, Wisconsin), the Freedom Trophy (Nebraska, Wisconsin), the Broken Chair (Minnesota, Nebraska), the Illibuck (Illinois, Ohio State), the Land of Lincoln Trophy (Illinois, Northwestern), the Purdue Cannon (Illinois, Purdue), the Old Brass Spittoon (Indiana, Michigan State), the Land Grant Trophy (Michigan State, Penn State), the Jeweled Shillelagh (Notre Dame, USC), the Legends Trophy (Notre Dame, Stanford), the Megaphone (Michigan State, Notre Dame), the Victory Bell (UCLA and USC; Duke and North Carolina; Cincinnati and Miami of Ohio), the Keg of Nails (Cincinnati, Louisville), the Governor's Cup (Kentucky, Louisville), the Commonwealth Cup (Virginia, Virginia Tech), the Black Diamond Trophy (Virginia Tech, West Virginia), the Okefenokee Oar (Florida, Georgia), the Florida Cup (Florida, Florida State, Miami), the Golden Boot (Arkansas, LSU), the Battle Line Trophy (Arkansas, Missouri), the Chancellor's Spurs (Texas, Texas Tech), the Saddle Trophy (TCU, Texas Tech), the Bayou Bucket (Houston, Rice), the Milk Can (Boise State, Fresno State), the Oil Can (Fresno State, San Diego State), the Bridger Rifle (Utah State, Wyoming), the Beehive Boot (BYU, Utah, Utah State), the Wagon Wheel (Akron, Kent State), the Victory Cannon (Central Michigan, Western Michigan), the Bronze Stalk (Ball State, Northern Illinois), the Silver Spade (New Mexico State, UTEP), the Wooden Boot (Louisiana, ULM), the Royal Rivalry Trophy (James Madison, Old Dominion).

Source: https://en.wikipedia.org/wiki/List_of_NCAA_college_football_rivalry_games (text under CC BY-SA: the game takes the facts, the names, not the article's sentences). C1.2 completes the list for the FBS and the FCS, with the lower levels' rivalries when their level is built. C1.2: the table spec\college_rivalries_2026.tsv (328 pairs; Wikipedia's FBS table now has 242); CORRECTED, not played in 2026 by the schools' own schedules: the Backyard Brawl, Bedlam, the Iron Skillet, the Rocky Mountain Showdown, the War on I-4, the Textile Bowl, the Jeweled Shillelagh, the Chancellor's Spurs, the Black Diamond Trophy, the Freedom Trophy, the Broken Chair, the Land Grant Trophy, the Old Brass Spittoon, the Bridger Rifle and the Bronze Stalk; the Governor's Cup and the Victory Bell name several games, so a rivalry is keyed by its two schools (spec\COLLEGE_TEAMS_RESEARCH.part02.md section 2, D-1039).

### 6.3 Awards

- Players: the Heisman (most outstanding player), Maxwell and Walter Camp (player of the year), Davey O'Brien (quarterback), Doak Walker (running back), Biletnikoff (receiver), John Mackey (tight end), Outland (interior lineman), Rimington (center), Lombardi, Nagurski and Bednarik (defensive player), Butkus (linebacker), Jim Thorpe (defensive back), Lou Groza (kicker), Ray Guy (punter), Paul Hornung (most versatile), Burlsworth (best player who began as a walk-on), the Campbell Trophy (scholar-athlete), the Joe Moore Award (best offensive line).
- Coaches: the Broyles Award (assistant coach) and the coach-of-the-year awards (Eddie Robinson, AFCA, Bear Bryant, Bobby Dodd, Home Depot, Walter Camp, AP).
- All-American and All-Conference teams.
- Award names are facts but several are trade marks of the bodies that give them. The game says "the Heisman Trophy" as a broadcast does; the README's notice covers it; a customize file lets a player rename any award. C1.2 records each award's body and its own page. C1.2: done for the 25 NCFAA awards and the lower levels' (spec\COLLEGE_TEAMS_RESEARCH.part02.md section 3); the Bear Bryant, Bobby Dodd, Home Depot and AP coach awards were not found on an official page and are left out (D-1039).

### 6.4 Polls and their calendar (2026; SRC-SECONDARY, https://en.wikipedia.org/wiki/2026_NCAA_Division_I_FBS_football_rankings )

- AP Top 25: a preseason poll in mid August, then every week of the season, and a final one after the title game.
- Coaches Poll: a preseason poll in early August, then weekly, and a final one.
- Playoff committee rankings: five Tuesdays from early November, then the final ranking and the bracket on the Sunday after the conference title games.
- The game computes its own polls (college-06); "the A. P. poll" and "the coaches poll" as names are decided in C2.4e (default: "the media poll" and "the coaches poll", so no real body is said to have voted on a made-up season).

## 7. How big the data is

- Players a team (MEASURED on samples of ESPN's rosters, else estimated): FBS about 115 (the service academies up to about 190; the 105 limit has exceptions for players already there), FCS about 110, Division II and III about 100, NAIA about 100, junior colleges 80 to 90.
- Players in all: FBS about 15,900; FCS 14,100; Division II 16,100; Division III 24,400; NAIA 9,600; junior colleges 9,450. About 90,000, some 10 to 15 MB as text. Version 1.0 (FBS and FCS) holds about 30,000 players; the NFL game holds 2,590.
- What that means for the program: the roster file is split by conference or by team (one small file a team, loaded when needed), never one file read whole at start; the dynasty's save holds its own copy of the players and must stay quick to write (C2.5 measures: the NFL league file is JSON written whole at each save); menus that list men are by team and position, never the whole league; and the voices need a respelling entry for far more names (the NFL game's `respellings.txt` method, with the schools' own pronunciation guides as the source where they print one).
- Pulling it: FBS and FCS from the schools' pages, 266 pages at one every 10 seconds, under an hour; all levels about 880 pages, 2 to 4 hours and 2 to 3 GB of pages kept in the work folder. The real cost is three or four page readers, finding each school's roster address, and the hand-settled cases, every August and again in January when the transfers have moved.

## 8. What goes into which file of the game

The formats are designed in C2.5; this is the list.

- `teams.txt` (or one file a level): the team ID, the school's name, its spoken name, nickname, city, state, level, conference and division, stadium and capacity, the home-field value, the playbook styles of its coaches, its rivals with the game and trophy names, its sound-slot folder.
- `conferences.txt`: each conference's members by season, its rules (games, divisions, title game, tie-breakers), its bowl tie-ins.
- `rosters\<team>.txt`: one line a player (the game's own player ID, number, name, position, class year, redshirt flag, height, weight, home state), the depth order and whether it is the school's or the staff model's, and the version line with the date and the sources.
- `coaches.txt`: head coach and coordinators per team, with their styles.
- `schedule_<year>.txt`: the real games of that season with dates and neutral sites.
- `bowls.txt`, `awards.txt`, `rivalries.txt`: the names and tie-ins of section 6.
- `respellings.txt`, name pools for made-up players and prospects, `removals.txt`.
- The tool `game\tools\update_rosters.py` is written new for college (the NFL one reads NFL pages only), with `update_teams.py` for the team list. Both write a report of every change and never replace a good file with a failed pull (rule 0.32). The game's own "get the latest rosters" item downloads the checked files from the collegeFootball repository when the player asks.

## 9. Not verified yet

- The official counts of the NAIA, the NJCAA and the California junior colleges (their sites refused or said nothing). C1.2: settled (96, 59, 65).
- Chicago State's conference; the one-school difference in Division II. C1.2: settled (independent in 2026; INFERRED Sul Ross State).
- Each conference's tie-breaker rules. C1.2: read for nine FBS and five FCS conferences; the rest default (D-1038).
- How complete CollegeFootballData's rosters are below the FCS, and whether its player IDs match ESPN's.
- The terms of the NCAA Directory API, of Ourlads and of the school sites as a group. C1.2: read, except the Directory's own (403) (spec\COLLEGE_DATA_SOURCES.md).
- A free structured source for coordinators.
- Depth-chart coverage below the FBS (assumed near none).
- Roster sizes from an official report; the 90,000 total is an estimate.
- The publicity-rights and trade-mark points of section 5 are general principles, not rulings on a game like this one.

## 10. Added in the review of 2026-12-10: data the plan did not name

Each line is a field or a file that a feature added on 2026-12-10 needs. C1.2 finds and confirms the sources; C2.5 designs the formats. Everything here is UNVERIFIED until then.

- The place (CF-110), in the team record of section 8: a dome, open air or a roof that closes; grass or turf; the altitude; the time zone. CollegeFootballData's venue records are believed to carry these (UNVERIFIED); the schools' own pages are the published source (CD-9). C1.2: its record has dome yes or no, grass yes or no, elevation and time zone, and no value for a roof that opens; the starting file is spec\college_venues_2026.tsv (10 domes, none that opens, 17 stadiums above 1,000 m; D-1039).
- The kickoff's hour and the game's name, in `schedule_<year>.txt`: day or night, and the name where a game has one (a rivalry, a kickoff classic, a bowl).
- Who may play in the postseason (DY-64): a flag by team and season in `conferences.txt` or the team record, with the reason (reclassifying, a ban). The cases C1.2 must check for 2026: North Dakota State and Sacramento State (up from the FCS in 2026), Delaware and Missouri State (up in 2025), and any school under a postseason ban. C1.2: CORRECTED, schools moving up are bowl-eligible from 2026 (the Division I Cabinet, June 2026); no FBS ban found for 2026; in the FCS Florida A&M is barred and five schools are in transition (spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md sections 3.2 and 3.3, D-1036).
- Bowl eligibility's details (DY-64): how many wins over FCS teams count; the order in which 5-7 teams fill empty bowls. In the season's rules table. C1.2: one FCS win a year counts when the opponent averaged 56.7 grants-in-aid; the alternates go 6-7 with 13 games, then 5-7 (spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md section 3.1, D-1036).
- Team ratings (CF-99) and the power rating (CF-100): the game's own numbers, made by a script from public facts only (the last seasons' records, the points scored and allowed, the roster's class years and sizes, the players drafted), never from the model game or from a rating service. The script and its inputs are in the repository; C2.5 designs it and C4.3 runs it.
- Player types (CF-106): one short word in the roster line, assigned by the script from public facts (position, height, weight, and statistics where a source has them) and marked "assigned".
- How a school's name is said: a spoken form and a respelling for the voices for every school and nickname that a voice gets wrong, tested on the voices the game measures; the same for stadium and trophy names. The 266 names are checked by script against the respelling rules of CQ-27.
- The main rival of each school, first in its rivals list: the favourite school's quick game (CF-96) and the crew's talk use it.
- The data manifest (CF-113): `data_manifest.txt` in the repository's data folder: the date of the data, the season, and one line a file with its SHA-256. `update_rosters.py` and `update_teams.py` write it; the game's "get the latest" reads it first.
- Homecoming and senior day (CF-111) are not researched: the game picks them by rule (the last home game is senior day; a home game in October against a weaker opponent is homecoming).
- Favourite-school and custom files (CF-96, CF-107, CF-108) live in the player's folder, never in the program's, so an update or an uninstall never touches them (rule 0.10).
