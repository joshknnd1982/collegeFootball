# COLLEGE_DATA_SOURCES: every data source, its terms, and what the game does with it

Session C1.2 of College Football, 2026-12-10 (Q-1011, with the place data of Q-1018). college-03 section 4 named the sources; this file reads each one's own terms and robots file and says, for each, what the game may take from it. The terms were read in the saved pages (`work\c12\web_terms\`, one line each in its `SOURCES.tsv` with the address, date and SHA-256), never from a summary. Not legal advice: the agent is not a lawyer (rule files, section 10). Each finding is tagged; "plain reading" marks the agent's own reading of a clause.

## 1. The rule this file applies

Rules 0.19, 0.32 and 0.34: real names and rosters are facts; official sources first, a second source to compare, never an AI summary; the sources, the date and the terms recorded. And for this game (college-03 section 5, CD-9): facts only (names, numbers, dates, places), never a page's sentences, pictures, logos or ratings; the saved pages stay in the gitignored `work\`; the repository holds facts with their sources.

Three uses are kept apart below:

- Published: facts from the source go into a file in the public repository or the installer.
- Private cross-check: the maintainer's script reads the source in his own work folder to compare; nothing of it is published.
- Not used.

## 2. The sources one by one

### 2.1 NCAA.org and the NCAA Directory (web3.ncaa.org)

- Terms (https://www.ncaa.org/terms-of-service/ , the page says 2025; SRC-OFFICIAL): section 4 bars robots, spiders, scraping and harvesting and any access faster than a person's; section 9 bars capturing or collecting any part of the site without written consent; section 1 says the NCAA owns or licenses the site's data and statistics and allows a download for personal, non-commercial use only. robots.txt allows all paths with `Crawl-delay: 10`; the terms are the stricter text.
- The Directory (web3.ncaa.org): its page and its robots file answered 403 to plain requests (a bot shield), so its own terms could not be read; the NCAA-wide terms above are the only NCAA text found. SRC-OFFICIAL for the 403.
- This session: the lead read the Directory's own search form in the built-in browser, page by page, as a person does, and wrote the rows down (part 1 of the teams research, section 1). A script in the page calling the API was refused by the session's safety check and not tried again.
- Plain reading and use (decision D-1041): no script of the game or of the maintainer reads NCAA.org or the Directory. The facts read by hand (which schools play football at which level, and their conferences) are published as facts: they are also on every conference's own page, which is where the update script reads them (section 2.6). The Directory's working table stays in `work\`. Its figures (671 schools; 138, 128, 161, 244) are quoted as counts with their source.
- NCAA.org's PDFs read for the rules (the Division I manual's copy, the FCS manual, the award book, the sport codes): read once for research, each cited by address and page; no text copied.

### 2.2 NCAA.com

- Terms (https://www.ncaa.com/tos , SRC-OFFICIAL): sections 4 and 6 bar reproducing, publishing, transmitting or exploiting its content and redistributing downloaded material without permission. robots.txt blocks a list of AI and data-collection crawlers from the whole site (its "AI Training Bots" and "Data Collection Bots" groups), the session's own vendor's crawlers among them; general agents may read most paths.
- This session: a few NCAA.com news pages were read once each for research (the FCS realignment page, title-game reports), by the fetch tool and the helpers; each is cited by address.
- Use (D-1041): not used by any script. The facts read (Chicago State's status, the SWAC title game) are cited facts.

### 2.3 CollegeFootballData.com (CFBD)

- Terms effective 2026-08-12 (https://collegefootballdata.com/terms , SRC-OFFICIAL): the API with a personal key is the intended route; scraping and excessive polling are barred (section 4); private caching, storing and keeping the responses are allowed, also after access ends; commercial use is allowed; reasonable portions of the facts may be shown as part of a larger product; the key may not be put in a public repository or in client code (section 2). Section 5 bars publishing the data "as a standalone dataset or bulk download", a raw feed, a public mirror or a substitute API, and presenting it as official NCAA, conference or school data. Section 8 grants no rights to names as trade marks or to players' names or likenesses. Derived outputs (analyses, ratings, models) may be published.
- Tiers (https://collegefootballdata.com/api-tiers , SRC-OFFICIAL): a free key with 1,000 calls a month; paid tiers with more. robots.txt allows all.
- What it has (its API documentation, version 5.34.2, SRC-OFFICIAL): teams, venues (name, city, state, time zone, latitude, longitude, elevation, capacity, year built, grass yes or no, dome yes or no), rosters, games, results, records, coaches, recruiting and portal lists, rankings; FBS, FCS, Division II and III; no NAIA, no junior colleges, no depth charts, no coordinators.
- Plain reading and use (D-1041): a private cross-check and a source of facts (stadium places, schedules, results) that the game writes into its own files mixed with the schools' facts, never a file that is substantially a copy of CFBD's records. The key stays in the maintainer's per-user settings, never in the repository (rule 0.15 and its terms). Whether a published roster file that was checked against CFBD counts as "a standalone dataset" is the question for the operator (section 3).
- Contact (section 14 of its terms): an e-mail address hidden on the page by a protection script, or the public community chat linked there (https://discord.gg/Eb3ex5a); the operator is Rad Sports Analytics LLC. Nothing was sent (rule: public acts wait for the owner).

### 2.4 ESPN and other Disney sites (the SEC's site too)

- Terms (https://disneytermsofuse.com/english/ , last updated 2024-05-24, SRC-OFFICIAL): section 2.B item x bars access, copying or extracting by robot, spider, script or other automated means, for AI tools, data mining or scraping, and building any collection of data, data set or database; the only exception is search-engine indexing that robots.txt allows. The licence is personal and non-commercial. secsports.com links to the same terms; its robots file blocks AI crawlers.
- Use (CD-9, confirmed): not used by any script, not even as a private cross-check (college-03's "at most a private cross-check" is narrowed: the terms bar building even a private data set). Facts read by a person on an ESPN or SEC page (a score in a recap) may be cited as SRC-SECONDARY or SRC-OFFICIAL with the address, as this research did for the SEC title game.

### 2.5 The schools' own sites (Sidearm Sports, PrestoSports and others)

- Sidearm Sports' terms, linked from every Sidearm school and conference site checked (https://sidearmsports.com/sports/2022/12/7/terms-of-service , SRC-OFFICIAL): 2.1 the content is for personal, non-commercial use; 2.2 no modifying, publishing, reproducing or distributing it; 2.3 copying or storing it for other than personal use needs prior written permission; 4.2 non-commercial use only. No sentence names robots or scraping. Three school sites (Alabama, Boise State, Montana; one of each kind) share one robots pattern: the roster pages are not blocked, with a `Crawl-delay: 30` for general agents (lead-checked: the line belongs to the general `User-agent: *` block on Alabama's file).
- PrestoSports (many smaller schools, the NAIA's statistics site, the California associations): its terms pages answered 403 to the fetch tool; the NAIA stats site's robots file asks `Crawl-Delay: 10` and blocks only admin paths (SRC-OFFICIAL). Its pages opened in the built-in browser.
- Plain reading: the schools' rosters are the schools' own content; the platform's terms bind its visitors to personal use. Facts (a player's name, number, position, class, height, weight, hometown) are not protected by copyright, but the terms of use are a contract question, not a copyright one. So publishing the real rosters in the public repository rests on the owner's decision of Q-1000 (college-03 section 5), which this finding is added to. A script that reads the schools' pages obeys robots.txt and its crawl delay, reads one page at a time, names itself honestly, and stores pages only in the work folder.
- Use (D-1041): the schools' pages are the published source of rosters, coaches and stadium facts, as rule 0.32 says ("for college football the schools' own pages"), subject to Q-1000's answer (the default of that question stands: asked before C4.2).

### 2.6 The conferences' own sites

- Each conference's standings, members and championship pages are the source of the team list by season (the update script `update_teams.py`, C4.1). Most run on Sidearm (its terms above); the SEC's is a Disney site (2.4: read by a person only; its 16 members are also in the NCAA's and the other sources' lists).
- Use: published facts (members, divisions, title-game rules), read slowly, one page at a time.

### 2.7 The NAIA

- naia.org's policy page (https://www.naia.org/policy , SRC-OFFICIAL): its materials may not be copied, republished or distributed; personal use only; no public or commercial reuse without written permission. robots.txt allows all. The football standings and rosters are on the PrestoSports site naiastats.prestosports.com (2.5).
- This session: the 96 teams were read from naiastats's standings pages in the built-in browser (teams research part 1, section 6).
- Use (D-1041): the team list as facts; rosters as the schools' own facts (2.5) when the NAIA level is built (C12.2).

### 2.8 The NJCAA and the California associations

- NJCAA: robots.txt allows all; its pages are built by script (an empty shell to a plain request); no terms page was found. The 59 teams were read on its own team list in the built-in browser.
- California (3C2A, SCFA, NCFC): 3C2A's own sites answered 403 in the browser; the two football associations' standings on PrestoSports opened. Their terms were not read.
- Use: the team lists as facts; built at C12.3.

### 2.9 Wikipedia and the Wikimedia sites

- Licence and terms (https://en.wikipedia.org/wiki/Wikipedia:Copyrights and https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use , SRC-OFFICIAL): the text is under CC BY-SA 4.0 (attribution and share-alike for the text); facts contributed to the projects "may be reused freely without attribution" (the terms' licence section); automated use must not be abusive or unapproved and must follow the robot policy (a named client, slow requests).
- This session: helper G's first requests got 429; following the robot policy it then used a client with an honest name, one request every 4 to 5 seconds (no private data in the name). The stadium lists, the rivalry list and a few single articles were read.
- Use (D-1041): published facts (stadiums, capacities, surfaces, rivalry pairs, names and trophies), never the articles' sentences. Tagged SRC-SECONDARY; where an official page exists the official one wins.

### 2.10 The U.S. Geological Survey's elevation service

- https://epqs.nationalmap.gov/ : a U.S. government service; its data is in the public domain (a work of the U.S. government; the service's own terms page was not read: UNVERIFIED). 29 points asked, 2 timed out.
- Use: published elevations in `spec\college_venues_2026.tsv`, marked "elevation USGS".

### 2.11 Ourlads

- Terms (https://www.ourlads.com/tc/ , SRC-OFFICIAL): a section on prohibited scraping, automated access, data extraction and competitive use forbids any robot, script or AI system reading or copying its content, and names depth charts: no systematic copying or monitoring of NFL or NCAA depth charts to build or update another site, database or product; "publicly viewable" is not permission; no reproduction without written consent.
- Use (D-1041): NOT USED, not even as a cross-check (college-03 section 4.3 corrected). College depth charts come from the schools' own game notes or the game's staff model.

### 2.12 The bowls, Bowl Season and the playoff

- Bowl Season (bowlseason.com) and most bowls' sites run on Sidearm (2.5); the playoff's site (collegefootballplayoff.com) was read for its rules. Their terms were not read one by one. Use: published facts (names, dates, stadiums, cities, the playoff's format); the game says no sponsor's name by default (D-1040).

### 2.13 The award bodies (NCFAA and each award's site)

- Read by a person for each award's body and dates. Use: the award names as facts (several are trade marks: the README's notice; a customize file may rename any). No player names in the repository from these pages (Q-1000).

## 3. Questions left (Q-1011)

- CFBD: whether a published roster or stadium file built from the schools' pages and checked against CFBD is allowed. Default (D-1041): the game publishes only facts from the schools' and conferences' pages, CFBD is a private cross-check, and the question is asked through CFBD's public contact before C4.2 publishes the first roster file, at the owner's word (a public act, rule 0.8). Owner-needed only if the operator answers with conditions.
- The NCAA Directory's own terms and PrestoSports' terms: not readable (403). Nothing of ours depends on them (no script reads them).
- The schools' permission for their roster facts: the platform's terms say personal use; the owner's decision of Q-1000 covers it.

## 4. What this session put into the repository

- `spec\college_venues_2026.tsv`: facts from Wikipedia (CC BY-SA text; facts reusable freely) and the USGS (public domain).
- `spec\college_rivalries_2026.tsv`: pairs, names and trophies from Wikipedia (facts), and the 2026 meeting checked on the schools' own schedules (facts, the address of each).
- `spec\college_bowls_2026.tsv`: names, dates, stadiums and cities from Bowl Season (facts), tie-ins from the bowls' pages and Wikipedia (facts), the 2026 matchups (facts).
- The teams research's lists of the NAIA, NJCAA and California teams: names and conferences as facts.
- Not put in: the NCAA Directory's working table, any saved page, any transcript, any player's name.

## 5. Not verified

- The terms of the NCAA Directory, PrestoSports, the NJCAA, the California associations, Bowl Season, the playoff's site and each award's site.
- The USGS service's own terms page.
- Whether any school has its own terms that differ from Sidearm's (three checked: none).
