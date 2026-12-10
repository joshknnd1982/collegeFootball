# COLLEGE_TEAMS_RESEARCH, part 1: the teams and the conferences

Session C1.2 of College Football, 2026-12-10 (phase CP1; college-07). This file confirms `college-03-teams-and-data.md` from the sources themselves: how many teams each level has, every conference with its members, divisions, title game and tie-breakers, the moves of 2026 and 2027, and the lists of the NAIA and junior-college teams that college-03 could not read. The season's rules are in `spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md`, the sources' terms in `spec\COLLEGE_DATA_SOURCES.md`.

The parts (each under 55 KB, read in order):

- Part 1 (this file): method, counts, the FBS, the FCS, Divisions II and III, the NAIA, the junior colleges, sprint and club football.
- Part 2: stadiums (roof, surface, altitude), rivalry games and trophies, awards; with the tables `spec\college_venues_2026.tsv` and `spec\college_rivalries_2026.tsv`.

## 1. Method

- The NCAA Directory (https://web3.ncaa.org/directory/), read 2026-12-10. Its API answered 403 (a bot shield) to a plain request this time, although the planning session read it; so the lead read the directory's own search form in the built-in browser (football, Division I, then II, then III, 100 a page) and wrote the rows down in page order (school, conference, division, reclassifying division, public or private, HBCU, state, region): 671 rows, no duplicates. The working table `work\c12\ncaa_dir\ncaa_directory_2026.tsv` stays in the gitignored work folder (the NCAA's terms bar republishing its site's content: `spec\COLLEGE_DATA_SOURCES.md`); this file holds the counts and names as facts. A script in the page asking the API directly was refused by the session's safety check and was not tried again.
- Each FBS and FCS conference's own 2026 standings page, saved raw and read as text (helpers A and B), compared with the directory.
- The NAIA's official statistics site (naiastats.prestosports.com, the NAIA's own link) and its 13 conference standings pages; the NJCAA's own football team list; the two California associations' standings pages; all read in the built-in browser (pages built by script) on 2026-12-10.
- The lead checked against the saved pages: every conference count against the directory (all equal), James Madison's date (the American's and the Sun Belt's releases of 2026-11-19), the four power conferences' last title games (their own pages), Chicago State (the NCAA's FCS manual lines 1054 to 1056), and two rivalry claims (part 2).
- Tags as in the rules research: SRC-OFFICIAL, SRC-SECONDARY, UNVERIFIED, INFERRED. Facts only; no page quoted at length.

## 2. How many teams (Q-1014)

- FBS 138, FCS 128, Division II 161, Division III 244: 671 NCAA schools with football in the directory. SRC-OFFICIAL (NCAA Directory, read 2026-12-10).
- NAIA 96: 94 teams in 9 football conferences (13 groups with the divisions) and 2 teams with no conference games (Faulkner, Andrew). SRC-OFFICIAL, https://naiastats.prestosports.com/sports/fball/2026-27/standings (the NAIA's statistics site, "2026 NAIA Football Standings", 96 rows) and its conference pages. The NAIA's own page says only "over 90 teams" (naia.org, SRC-OFFICIAL). This confirms college-03's 96 and its conference counts exactly.
- NJCAA 59 football teams in 2026-27: 35 marked Division I, 15 marked Division III, 9 with no division in the page's links. SRC-OFFICIAL, https://www.njcaa.org/sports/teams?sport=fball&season=2026-27 ("59 teams"). college-03's "about 50 (35 and 15)" is corrected to 59; its 35 and 15 hold for the teams the page marks.
- California community colleges (3C2A): 65 teams, 35 in the Southern California Football Association and 30 in the Northern California Football Conference. SRC-OFFICIAL, https://scfafootball.prestosports.com/sports/fball/2026-27/standings-conf ("2026 SCFA Standings") and https://notherncaliforniafootball.prestosports.com/sports/fball/2026-27/standings-conf (the address is spelled "nothern"; the page title says "2025 NCFC Standings" at the 2026-27 address, so the northern list may be the 2025 one: UNVERIFIED for 2026). The 3C2A's own sites answered 403. college-03's "about 65" is confirmed.
- Sprint football: 10 schools in the Collegiate Sprint Football League in 2026 (https://sprintfootball.com/, SRC-OFFICIAL); the Midwest league's count was not read. Club football: 13 clubs in the National Club Football Association's 2026 guide (https://ncfafootball.org/wp-content/uploads/2026/08/NCFA_2026_Team_Previews.pdf, SRC-OFFICIAL); college-03 said 14.
- Totals: 671 NCAA; 767 with the NAIA; 891 with the junior colleges; about 915 with sprint and club. INFERRED (sums).
- The one-school difference in Division II (161 in the directory, 160 on Wikipedia): the directory counts two schools that a list might leave out: Northeastern State (no conference) and Sul Ross State (Lone Star, marked as reclassifying to Division II). The likeliest cause is Sul Ross State's move from Division III (INFERRED; Wikipedia was not read). The game follows the directory: 161 (decision D-1037).

## 3. The FBS in 2026

### 3.1 Members (confirmed)

- All ten conferences' members and counts in college-03 section 2 are CONFIRMED by each conference's own 2026 standings page (SRC-OFFICIAL): ACC 17, Big Ten 18, Big 12 16, SEC 16, American 14, Sun Belt 14, MAC 13, Conference USA 10, Mountain West 10, Pac-12 8; and by the directory's counts (all equal). The SEC's standings page is built by script; its 16 names come from its school menu and the directory (Texas A&M from the directory).
- Notre Dame and UConn: in no conference's standings and the directory's only FBS schools with no conference (SRC-OFFICIAL by absence). Their own sites gave no readable page.
- Details: North Dakota State and Northern Illinois are affiliate (football-only) members of the Mountain West; Hawai'i and UTEP became full members on 2026-07-01 (the MW's own pages). The Pac-12 has nine full members since 2026-07-01, the ninth (Gonzaga) without football (its launch release). The Sun Belt alone has divisions: East (Appalachian State, Coastal Carolina, Georgia Southern, Georgia State, James Madison, Marshall, Old Dominion) and West (Arkansas State, Louisiana, Louisiana Tech, South Alabama, Southern Miss, Troy, ULM). SRC-OFFICIAL.
- The conferences' own short names (the game's spoken names are decided in C2.5): Pitt, UNT, Jax State, MTSU, NM State, WKU, Massachusetts (UMass), Miami (the MAC's, Ohio).
- Conference games a team in 2026 (wins plus losses on each standings page): ACC 9 for 12 teams and 8 for 5 (Boston College, Clemson, Florida State, Georgia Tech, North Carolina); Big 12 9; Big Ten 9; American, Conference USA, MAC, Mountain West and Sun Belt 8; Pac-12 7 plus a "Flex Week". SEC 9 (UNVERIFIED: only from a recap). SRC-OFFICIAL.

### 3.2 The 2026 title games (Q-1010)

Each conference names its champion in its own way (the playoff's own text says so). All ten played a title game on Friday 2026-12-04 or Saturday 2026-12-05. SRC-OFFICIAL, each conference's own pages:

- ACC: the top two by conference winning percentage; Wake Forest beat Miami 34-31, Bank of America Stadium, Charlotte (neutral). The ACC's own page calls it the last annual ACC title game.
- Big 12: Utah beat Texas Tech, AT&T Stadium, Arlington (neutral); the score is not in a saved official page. The Big 12 calls it its 25th and final title game.
- Big Ten: Indiana beat UCLA 31-21, Lucas Oil Stadium, Indianapolis (neutral); three teams were tied at 7-2. The Big Ten calls it the 16th and final one.
- SEC: Georgia beat Texas, Mercedes-Benz Stadium, Atlanta (neutral); the SEC's recap says 27-17, newspapers 34-17 (the SEC's page is the more official). The SEC calls it its 35th and final one.
- American: UTSA (the top team, host) beat UNT in overtime at the Alamodome; the headline says 39-38, the story 38-37.
- Conference USA: Jax State won 20-17 at Liberty (the top team hosts).
- MAC: Toledo beat Buffalo 17-16, Ford Field, Detroit (neutral).
- Mountain West: New Mexico (host) beat North Dakota State 30-27.
- Pac-12: Boise State (host) beat San Diego State 28-17.
- Sun Belt: the East champion Georgia Southern (host) beat the West champion Louisiana Tech 41-17; each division is won by the best conference winning percentage.

So college-03's "the Sun Belt plays East against West, the other nine the first against the second" is CONFIRMED; it adds who hosts: the ACC, Big 12, Big Ten, SEC and MAC play at a neutral site; the American, Conference USA, Mountain West, Pac-12 and Sun Belt at the higher team's home.

### 3.3 Tie-breakers (Q-1010), in plain words

All SRC-OFFICIAL from the conference's own document; the year of each document is given, as some are older than 2026.

- ACC (policy amended 2026-07-01): the top two by conference percentage; a team with fewer games counts as tied when it has the same wins or the same losses. Two teams: head-to-head, the SportSource ranking after the season, a draw. Three or more: the record among them when all played each other, else a team that beat all the others goes in (one that lost to all drops out), then the ranking, then a draw; restart after each step. https://s3.amazonaws.com/sidearm.sites/acc.sidearmsports.com/documents/2026/7/15/ACC_Football_Tiebreaker_Policy_Jully_2026.pdf
- Big Ten (2026): head-to-head; the record against all common conference opponents; against the common opponents in standings order; the combined conference percentage of all opponents; the SportSource rating; a draw by the commissioner. Three or more: the same chain after head-to-head among them; restart after each step. A team barred from the postseason cannot play. https://bigten.org/sports/2026/11/10/FB_1110261447.aspx
- Big 12 (the policy linked from its 2026 page, dated 2024): head-to-head; the record against common opponents; against the next-highest common opponent; opponents' combined conference percentage; wins in a 12-game season (one FCS win counted); the SportSource rating; a coin toss. https://s3.amazonaws.com/big12sports.com/documents/2025/11/4/Big_12_Football_2024_Tiebreaker_Policy.pdf
- Conference USA (document of 2024-09-19, the current link): head-to-head; common opponents; the record against the best teams; the average of four computer rankings; opponents' combined percentage; a coin toss. A team within one win of the leader with equal losses counts as tied. A team that is not bowl-eligible cannot play. The same steps choose the host. https://s3.amazonaws.com/sidearm.sites/conferenceusa.com/documents/2024/9/19/CUSA_FB_Championship_Game_Tiebreaker_Policy.pdf
- Mountain West (procedures of 2026-11-17): the top eligible team hosts. First: the tied team ranked highest in the playoff ranking of November 24 goes in if it wins its last game. Then: head-to-head; the playoff ranking or an average of four computer ranks; overall winning percentage (one FCS win); the record against the next-highest team or group; common opponents; a coin toss. Three or more: a mini round-robin, then the chain. https://s3.amazonaws.com/sidearm.sites/mountainwest.sidearmsports.com/documents/2026/11/17/MW_Football_Championship_Tiebreaking_Procedures.pdf
- Pac-12 (scenarios of 2026-11-15): the top two eligible teams, the top seed hosts. Two teams: head-to-head; the next-highest common opponent; all common opponents; the playoff ranking of the Tuesday before week 13; the SportSource rating; a coin toss. Three or more: head-to-head among them, common opponents, next-highest common opponent, opponents' combined percentage, SportSource, a coin toss. https://pac-12.com/news/2026/11/16/2026-pac-12-football-championship-game-scenarios.aspx
- American (2025 page; the 2026 PDF was not read): head-to-head; else the highest team in the playoff ranking that wins its last game; else an average of four computer metrics; in 2026 the same metrics pick the visitor. https://theamerican.org/news/2025/11/23/FOOTBALL_Tiebreaker.aspx
- MAC (2025 page; no 2026 document found): whether the tied teams played; whether one beat all the others; the record against common opponents. https://getsomemaction.com/news/2025/11/24/2025-mac-football-championship-game-tiebreakers.aspx
- Sun Belt (page of 2018, still its link): within a division: head-to-head, division record, the record against the next-placed team, common opponents from the other division, the playoff ranking or a computer average, overall FBS percentage, a coin toss. https://sunbeltsports.org/sports/2018/8/30/FB_Tie-Breakers.aspx
- SEC: not read (its 2024 announcement page is built by script; only its first paragraph was saved). UNVERIFIED.

For the game (decision D-1038): one general chain for every conference, head-to-head, then the record against common opponents, then against the best common opponent, then the game's own strength rating standing in for the outside rankings, then a draw by the seeded generator; each conference's file may reorder or skip steps, and the conferences above start with their own order. The real rankings (SportSource, playoff ranking, computer averages) are replaced by the game's own ratings (college-06's polls).

### 3.4 From 2027

- The ACC, Big Ten, Big 12 and SEC each say their 2026 title game is the last, because of the 24-team playoff; none has said how it will name its champion from 2027. SRC-OFFICIAL: https://theacc.com/news/2026/11/9/acc-announces-2026-football-championship-game-will-be-final-annual-game.aspx , https://bigten.org/news/2026/11/9/2026-marks-the-final-discover-big-ten-football-championship-game.aspx , the Big 12's page of 2026-12-02, https://www.secsports.com/news/2026/11/sec-football-championship-game-to-conclude-historic-35-year-run-as-college-football-playoff-expands . Default for the game from 2027 (D-1038): the champion is the top of the standings after the tie-breakers.
- The other six: no statement found that they stop or keep their title game. Default: they keep it (UNVERIFIED).
- James Madison joins the American on 2027-07-01 (first announced 2026-10-12 as "no later than 2028-07-01", moved up by both conferences on 2026-11-19). SRC-OFFICIAL, https://theamerican.org/news/2026/11/19/general-james-madison-to-join-american-conference-on-july-1-2027.aspx and the Sun Belt's release of the same day. college-03's "by 2028" is corrected. So the 2027 Sun Belt has 13 football members and the American 15 (INFERRED).
- In 2027 the ACC names nine conference games for 16 teams and eight for one, by rotation (its own release). SRC-OFFICIAL.
- No other 2027 football move was found for Conference USA, the MAC, the Mountain West or the Pac-12.

### 3.5 The moves of 2026 (confirmed)

Every school college-03 names as moving in 2026 appears in its new conference's 2026 standings (SRC-OFFICIAL): Boise State, Colorado State, Fresno State, San Diego State, Utah State and Texas State in the Pac-12; Louisiana Tech in the Sun Belt; UTEP and Northern Illinois in the Mountain West; North Dakota State in the Mountain West (football only) and Sacramento State in the MAC, both up from the FCS. Both may play in 2026 bowls (season rules part 1 section 3.2).

## 4. The FCS in 2026

### 4.1 Members (confirmed)

- 13 conferences, 126 members, and 2 independents: 128. Every list and count in college-03 section 3 is CONFIRMED by the conference's own 2026 standings page (SRC-OFFICIAL): Big Sky 13, CAA 13, SWAC 12, Pioneer 11, Patriot 10, Southern 10, Southland 10, Missouri Valley 9, Ivy 8, Ohio Valley 8, United Athletic 8, Northeast 8, MEAC 6. The NCAA's FCS manual gives the same counts and "Independent (2)". [PCM] printed pages 21 to 24 (`spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md` section 1.2).
- Chicago State (Q-1014): an independent in 2026, its first season (3-8, no conference games), in the Northeast Conference for football from 2027, eligible for the FCS playoffs from 2027. The NCAA manual lists it among the two independents (lead-checked, lines 1054 to 1056); the NCAA Directory and the NEC's standings page already show it under the NEC (0-0 in the conference). SRC-OFFICIAL, [PCM] page 22; https://www.ncaa.com/news/football/article/2026-06-19/making-sense-fcs-conference-realignment ; https://www.gocsucougars.com/sports/football/schedule/2026 . For the game (D-1037): independent in 2026, NEC from 2027.
- Merrimack: independent since leaving the NEC in 2024; no conference games in 2026. SRC-OFFICIAL.
- The Big South has no football schedule of its own: Charleston Southern and Gardner-Webb play in the Ohio Valley, the two leagues sharing one bid (a partnership through 2030). SRC-OFFICIAL, NCAA.com realignment page; [PCM] page 21.
- The SWAC's divisions: East and West. SRC-OFFICIAL, the SWAC's standings page.
- Schools in transition in 2026 (no FCS playoff): New Haven and Mercyhurst (NEC, eligible 2028), West Georgia (United Athletic, 2028), West Florida (United Athletic, 2029). So the NEC has 6 eligible schools and the United Athletic 6. SRC-OFFICIAL, [PCM] pages 22 and 23. East Texas A&M, Lindenwood, Stonehill and UTRGV are eligible since 2025.
- Left the FCS: North Dakota State (Mountain West), Sacramento State (MAC), Saint Francis (PA) (to Division III). UC Davis plays Big Sky football while in the Mountain West in other sports. SRC-OFFICIAL, NCAA.com realignment page.
- Warning for the update script: pioneerfootballleague.com is not the league's site (a spam domain); the Pioneer Football League is https://pioneer-football.org/ (helper B).

### 4.2 Champions, the title game, the bids (Q-1010)

- Only the SWAC has a title game: the East and West division champions, at the home of the champion with the better conference record; 2026: Prairie View A&M beat Alabama A&M 59-57 in three overtimes on Saturday 2026-12-05 at Panther Stadium, Prairie View. SRC-OFFICIAL (NCAA.com, citing the SWAC); the site from a local TV report (SRC-SECONDARY). Its tie-breaker for seeding (as NCAA.com prints it from the SWAC): head-to-head; the record against common opponents; the division record; the FCS coaches poll; the NCAA FCS simple rating; point difference among the tied; point difference against the best common opponents; a coin flip. SRC-SECONDARY (the SWAC's own page answered 500).
- The other twelve name their champion by the standings; co-champions share the title, and a tie-breaker decides only the playoff bid (SRC-OFFICIAL, each league's own page): Pioneer (head-to-head; common opponents; the next-highest common opponent; strength of victory; strength of schedule; a coin toss; in 2026 Butler and Dayton were co-champions and Dayton got the bid); Ohio Valley (only an eligible school; head-to-head; common opponents; next-highest; a points system weighted by the opponents' ranks; a four-metric average rank); Ivy League (head-to-head; with three or more, the record among them, a four-metric average rank, a draw); Patriot League (head-to-head; down the standings; common out-of-league opponents; the FCS committee metric; a vote of the uninvolved athletic directors); Big Sky (the best head-to-head record among the tied; then the best average of the selection committee's metrics). CAA (2025 page: head-to-head, then common opponents), Missouri Valley (only a 2011 document), Southern, Southland, Northeast and United Athletic: their 2026 written rules were not found (UNVERIFIED). For the game: the general chain of section 3.3, deciding the bid only.
- The MEAC champion is the team with the best conference record; it and the SWAC title-game winner play the Celebration Bowl (season rules part 1 section 4.1). SRC-OFFICIAL (NCAA.com).

## 5. Division II and Division III

### 5.1 Division II: 16 conferences and one independent, 161 schools

From the NCAA Directory, 2026-12-10 (SRC-OFFICIAL); every count of college-03 section 3 is CONFIRMED: Pennsylvania State Athletic 15, Northern Sun 14, Southern Intercollegiate (SIAC) 13, Great American 12, Central Intercollegiate (CIAA) 11, South Atlantic 10, Rocky Mountain 10, Mountain East 10, Mid-America Intercollegiate (MIAA) 10, Lone Star 10, Great Midwest 10, Great Lakes Valley 9, Northeast-10 8, Great Lakes Intercollegiate (GLIAC) 8, Conference Carolinas 7, Gulf South 3 (Delta State, Valdosta State, West Alabama; no playoff bid), and Northeastern State with no conference. Sul Ross State (Lone Star) is marked as reclassifying to Division II. The members by name are in the directory's list (work folder); C4.1's team script reads them from the conferences' pages.

### 5.2 Division III: 29 conferences and one independent, 244 schools

From the NCAA Directory (SRC-OFFICIAL): Presidents' Athletic 12, Midwest 11, North Coast 10, NESCAC 10, Minnesota Intercollegiate (MIAC) 10, Middle Atlantic 10, Ohio Athletic 9, Northern Athletics Collegiate 9, Massachusetts State Collegiate (MASCAC) 9, College Conference of Illinois and Wisconsin (CCIW) 9, Wisconsin Intercollegiate 8, USA South 8, Southern California Intercollegiate (SCIAC) 8, Southern Athletic 8, Old Dominion 8, Northwest 8, New Jersey Athletic (NJAC) 8, NEWMAC 8, Michigan Intercollegiate (MIAA) 8, Liberty League 8, Empire 8 8, Conference of New England 8, Centennial 8, American Rivers 8, Landmark 7, Heartland Collegiate 7, Upper Midwest 6, Southern Collegiate 6, American Southwest 6; Keystone College with no conference. The NJAC's eight include Christopher Newport, Salisbury and Vermont State Castleton (football-only members). Brevard (USA South) is marked as reclassifying within Division III. All 29 conferences had a playoff bid in 2026, the NESCAC for the first time (the NCAA's release of 2026-11-15). college-03's "29 conferences, 244 schools" is CONFIRMED.

## 6. The NAIA: 9 conferences, 96 teams

SRC-OFFICIAL, https://naiastats.prestosports.com/sports/fball/2026-27/standings and the conference pages it links, read 2026-12-10 in the built-in browser. Names from the site, with its state marks written one way (a state in brackets tells schools of one name apart; the site's "St. Mary-Woods" is Saint Mary-of-the-Woods, its "OUAZ" Ottawa University Arizona). Every count of college-03 section 3 is CONFIRMED.

- Appalachian Athletic (7): Reinhardt (Ga.), Pikeville (Ky.), Union Commonwealth, Kentucky Christian, Bluefield (Va.), Point, Rio Grande.
- Frontier (14). East: Montana Tech, Rocky Mountain (Mont.), Dickinson State, Dakota State, Mayville State, Valley City State, Montana State-Northern. West: College of Idaho, Eastern Oregon, Carroll (Mont.), Montana Western, Simpson (Calif.), Southern Oregon, Arizona Christian.
- Great Plains Athletic (11): Morningside, Dordt, Midland, Northwestern (Iowa), Concordia (Neb.), Mount Marty, Hastings, Dakota Wesleyan, Doane, Briar Cliff, Waldorf.
- Heart of America (15). North: Grand View, William Penn, St. Ambrose, Culver-Stockton, Graceland, Peru State, Mount Mercy, Clarke. South: Benedictine (Kan.), Baker, MidAmerica Nazarene, Missouri Valley, William Woods, Central Methodist, Missouri Baptist.
- Kansas Collegiate (KCAC, 12). Bissell: Southwestern, Friends, McPherson, Kansas Wesleyan, Sterling, Saint Mary. Kessinger: Ottawa (Kan.), Evangel, Tabor, Avila, Bethel (Kan.), Bethany (Kan.).
- Mid-South (6): Lindsey Wilson, Campbellsville, Georgetown (Ky.), Cumberland (Tenn.), Cumberlands (Ky.), Bethel (Tenn.).
- Mid-States Football Association (12, a football-only league). Mideast: Indiana Wesleyan, Taylor, Saint Francis (Ind.), Lawrence Tech, Madonna, Defiance. Midwest: Marian, Olivet Nazarene, Saint Xavier, St. Francis (Ill.), Saint Mary-of-the-Woods, Judson.
- Sooner Athletic (9): Louisiana Christian, Ottawa (Ariz.) (the site's "OUAZ"), Wayland Baptist, Texas Wesleyan, Oklahoma Panhandle State, Nelson, Arkansas Baptist, Langston, Texas College.
- The Sun (8): St. Thomas (Fla.), Keiser, Ave Maria, Southeastern (Fla.), Florida Memorial, Warner, Webber International, Thomas.
- No conference games in 2026 (2): Faulkner, Andrew.

The NAIA's all-sport conference lists (naia.org) differ from these football counts because they count every sport; the Mid-States Football Association is not one of the NAIA's 20 all-sport conferences.

## 7. The junior colleges

### 7.1 NJCAA: 59 teams

SRC-OFFICIAL, https://www.njcaa.org/sports/teams?sport=fball&season=2026-27 , read 2026-12-10 in the built-in browser; by region as the page lists them; (I) and (III) are the division the page's own links name, (-) none named.

- Region II: Northeastern Oklahoma A&M (I). Region III: Erie (III), Hudson Valley (III). Region IV: College of DuPage (III). Region V: Cisco (I), New Mexico Military Institute (I).
- Region VI (Kansas): Butler (I), Coffeyville (I), Dodge City (I), Garden City (I), Highland (I), Hutchinson (I), Independence (I).
- Region IX: Northwest College (-). Region X: Louisburg (III), Sandhills (-). Region XI: Ellsworth (I), Iowa Central (I), Iowa Western (I), Northeast (Neb.) (-). Region XII: Delta College (-), Hocking (III).
- Region XIII: Central Lakes-Brainerd (III), Minnesota North-Mesabi Range (III), Minnesota North-Vermilion (III), Minnesota State Community and Technical (III), Minnesota West (III), North Dakota State College of Science (III), Rochester (III).
- Region XIV (Texas): Blinn (I), Kilgore (I), Navarro (I), Trinity Valley (I), Tyler (I). Region XV: Monroe University-Bronx (-), Nassau (III). Region XVII (Georgia): Central Georgia Tech (I), Georgia Military College (I), Gordon State (-). Region XVIII: Pacific Northwest Christian (-), Snow (I). Region XIX: Salem (III), Sussex County (III), Thaddeus Stevens (-). Region XXI: CT State (-).
- Region XXIII (Mississippi, 14, all I): Coahoma, Copiah-Lincoln, East Central, East Mississippi, Hinds, Holmes, Itawamba, Jones, Mississippi Delta, Mississippi Gulf Coast, Northeast Mississippi, Northwest Mississippi, Pearl River, Southwest Mississippi.

The NJCAA's football conferences (named in its Sport Codes: ICCAC, KJCCC, MACCC, NFC, SWJCFC and independents, [NJSC] page 53) were not read team by team. UNVERIFIED (C12.3).

### 7.2 California: 65 teams

SRC-OFFICIAL, the two associations' standings pages of section 2 (the northern list possibly 2025's).

- Southern California Football Association (35). National Division: Northern League (Mt. San Antonio, Ventura, Allan Hancock, Citrus, Long Beach, Moorpark, Santa Ana, Santa Barbara), Central League (Golden West, Cerritos, Pasadena City, Fullerton, Bakersfield, Canyons, East Los Angeles), Southern League (Saddleback, Riverside, Southwestern, San Diego Mesa, Chaffey, El Camino, Mt. San Jacinto, Palomar). American Division: Metro League (Antelope Valley, Victor Valley, Desert, LA Southwest, LA Valley, Compton), Pacific League (San Bernardino Valley, Grossmont, Santa Monica, Glendale, West LA, LA Pierce).
- Northern California Football Conference (30). National Division: Bay 6 (San Mateo, Foothill, San Francisco, De Anza, Santa Rosa, San Jose), Norcal (Sierra, Butte, Diablo Valley, Redwoods, Laney, American River), Valley (Fresno, Modesto, Sequoias, Monterey Peninsula, Sacramento City, Reedley). American Division: Golden Coast (Shasta, Hartnell, Coalinga, Merced, Cabrillo, Gavilan), Pacific 7 (Feather River, Siskiyous, Los Medanos, Chabot, San Joaquin Delta, Contra Costa).

## 8. Sprint and club football

- Collegiate Sprint Football League, 2026 (10): Army, Caldwell, Chestnut Hill, Cornell, D'Youville, Mansfield, Molloy, Navy, Penn, St. Thomas Aquinas; joining later: New York Tech (from fall 2027), Bellarmine and Quincy (from 2027-07-01, from the Midwest Sprint Football League). SRC-OFFICIAL, https://sprintfootball.com/ . Not planned for the game (college-03 section 1).
- National Club Football Association, 2026 guide: 13 clubs in two divisions (Division I Great Lakes East 4; Division II Great Lakes West 3, Mid-Atlantic North 3, Mid-Atlantic South 3). SRC-OFFICIAL. Not planned.
