# COLLEGE_SEASON_RULES_RESEARCH, part 2: the bowls of 2026-27

Session C1.2, 2026-12-10. Part 1 has the method, the sources and the rules of bowl eligibility and the playoff. This part confirms college-03 section 6.1, settles the plain names of the bowls whose only name is a sponsor's (Q-1015), and describes the table `spec\college_bowls_2026.tsv`.

## 1. Sources

- [BS] Bowl Season (the bowls' association), the 2026-27 schedule: https://bowlseason.com/sports/bowl/schedule/ , read 2026-12-10, SRC-OFFICIAL: every game's name, date, stadium and city. Bowl Season's list of the bowls' own sites: https://bowlseason.com/sports/2020/9/23/bowl-games .
- The bowls' own sites (about 40 home pages and 20 inner pages, each address in `work\c12\web_bowls\SOURCES.tsv`), SRC-OFFICIAL where they state a tie-in.
- The ACC's announcement of its bowl lineup, 2026-06-03: https://theacc.com/news/2026/6/3/football-acc-announces-2026-bowl-season-schedule.aspx (two of its sponsor names are out of date).
- Secondary: https://fbschedules.com/college-football-bowl-schedule/ and Wikipedia's "2026-27 NCAA football bowl games" and single-bowl articles (tie-ins, the 2026 matchups, past names).
- The College Football Playoff's pages for the six playoff bowls (part 1 section 1.2).

## 2. The count (college-03 section 6.1 CONFIRMED)

- 36 FBS bowls outside the playoff, every name of college-03's list on Bowl Season's schedule; the six playoff bowls (Fiesta, Cotton, Peach and Rose as quarterfinals; Orange and Sugar as semifinals); four first-round games on campus; the championship on 2027-01-25 in Las Vegas: 11 playoff games. SRC-OFFICIAL, [BS], [CFPS].
- Team places: 72 in the 36 bowls and 12 in the playoff, 84. INFERRED (Wikipedia says 84 postseason places, SRC-SECONDARY).
- The Celebration Bowl (FCS, MEAC against SWAC) on 2026-12-12 in Atlanta; no other FCS bowl. SRC-OFFICIAL ([BS], https://www.thecelebrationbowl.com).
- Since 2025: the LA Bowl and the Detroit bowl are gone; the San Juan Bowl and the Puerto Rico Bowl are new; the Poinsettia Bowl is back; the former Xbox Bowl is the Frisco Football Classic; the former Rate Bowl is the Cactus Bowl in Tempe. SRC-SECONDARY (Wikipedia), the names and places SRC-OFFICIAL ([BS]).
- Places with two bowls: Orlando, Camping World Stadium (the Orlando Bowl and the Citrus Bowl; the Cure Bowl is at the Acrisure Bounce House); Tampa, Raymond James Stadium (Gasparilla and Hall of Fame); Frisco, Ford Center at The Star (Frisco Football Classic and Frisco Bowl); San Diego, Snapdragon Stadium (Poinsettia and Holiday). SRC-OFFICIAL.
- Today's sponsor names that differ from the ACC's June page: the Holiday Bowl's sponsor changed (its own release of 2026-12-03) and the Sun Bowl's too ([BS] and its own site). The Texas Bowl's stadium is written "Reliant Stadium" by Bowl Season and the bowl; it is the stadium's name before 2014, today NRG Stadium (INFERRED; the table says NRG Stadium with the note).

## 3. Plain names (Q-1015)

The game's default words never say a sponsor (college-03 section 6: they change every year and are trade marks; a customize file may add them). For most bowls the plain name is the name without the sponsor in front (the "Holiday Bowl", the "Sun Bowl", the "Arizona Bowl", the "Celebration Bowl", the "Rose Bowl", the "Cotton Bowl"). Four bowls have only a sponsor's brand as their name; decision D-1040 gives them these plain names:

- 68 Ventures Bowl, Mobile, Alabama: "Mobile Bowl". Its first name (1999) was the Mobile Alabama Bowl; every later name was a sponsor's. SRC-OFFICIAL, the bowl's history page https://68venturesbowl.com/about/mission-history/ .
- ReliaQuest Bowl, Tampa: "Hall of Fame Bowl", its own name from 1986 to 1995 (then a sponsor's). SRC-OFFICIAL, https://reliaquestbowl.com/sports/2024/8/5/about-the-bowl.aspx . ("Tampa Bowl" was not taken: the Gasparilla Bowl is in Tampa too.)
- Pop-Tarts Bowl, Orlando: "Orlando Bowl". All its past names were sponsors' except one that was the Citrus Bowl's old name, which would confuse. SRC-SECONDARY (Wikipedia's history). It and the Citrus Bowl share a stadium; the names stay distinct.
- Duke's Mayo Bowl, Charlotte: "Charlotte Bowl" (its working title before its first game was the Queen City Bowl; every played name was a sponsor's). SRC-SECONDARY.
- Also: the "Famous Idaho Potato Bowl" is named by its sponsor, a state commission's brand; plain name "Idaho Potato Bowl" (D-1040). "Cure" (the Cure Bowl) is a charity's word, not a company's, and stays.

## 4. Tie-ins

- No official list of the conferences' bowl partners for the new cycle (2026 to 2031) was found on any conference's or bowl's page. SRC-OFFICIAL by absence. The tie-ins are a pattern, not a rule: in 2026 several matchups differ from the stated tie-in (San Juan, Salute to Veterans, Frisco Football Classic, Puerto Rico), because the rebuilt Pac-12's old places are still filled by former Pac-12 schools.
- Stated on the bowl's own page or release (SRC-OFFICIAL): Celebration (MEAC and SWAC), San Juan (ACC and Sun Belt), Mobile (Sun Belt and the MAC or Conference USA), Military (ACC and American), Hawaii (Mountain West and Pac-12), Holiday (the former Pac-12 and the ACC), Hall of Fame (SEC and Big Ten), Texas (Big 12 and SEC), Citrus (the top Big Ten and SEC teams outside the playoff bowls), Arizona (Mountain West and MAC); Salute to Veterans (Sun Belt and MAC, a page that looks stale).
- From Wikipedia only (SRC-SECONDARY): Alamo, Birmingham, Boca Raton, Cactus, Charlotte, Cure, Fenway, Frisco Football Classic, Gator, Idaho Potato, Independence, Music City, Orlando, Pinstripe, Poinsettia, Puerto Rico, Sun.
- Not found (only the 2026 matchup is known): Armed Forces, First Responder, Frisco Bowl, Gasparilla, Liberty, New Mexico, New Orleans, and the Las Vegas Bowl's present rule. UNVERIFIED.
- The 2026 matchups are in the table (from Wikipedia and the bowls' pages; the field was named on 2026-12-06). North Dakota State, a school moving up from the FCS, plays in the Arizona Bowl: the reclassifying schools' eligibility of part 1 section 3.2 in practice. SRC-SECONDARY.

For the game (D-1040): each bowl has its plain name, its city and stadium, its date order, and a list of the conferences it prefers in order (from the column above; "any" where not found); the game's bowl selection (college-06) fills the places from the eligible teams, the bowl's preferred conferences first, then by the game's ranking, then any eligible team, never leaving a bowl empty while an eligible team is home. The real 2026 pairings are not needed by a dynasty that starts in 2026 (its season is the game's own); a "play the real 2026 bowls" quick-game list may use them (C2.4e decides).

## 5. The table

`spec\college_bowls_2026.tsv`, 43 rows (the 36 bowls, the 6 playoff bowls, the Celebration Bowl): plain_name, sponsored_name_2026 (the record of today's names; the game does not say them), date, stadium, city, state, tie_ins_and_2026_matchup (plain words, the tie-in and its source kind, then the 2026 teams), cfp, tag. Dates, stadiums and cities are SRC-OFFICIAL from [BS]; the tie-ins carry their own tags.
