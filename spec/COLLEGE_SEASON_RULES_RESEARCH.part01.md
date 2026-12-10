# COLLEGE_SEASON_RULES_RESEARCH, part 1: the players' rules and the postseason

Session C1.2 of College Football, 2026-12-10 (phase CP1; college-07). This file holds the season's rules that a dynasty needs and that the rulebook of C1.1 does not hold: rosters and aid, eligibility, redshirt and medical hardship, transfers, signing, the academic rule that can bar a team, the NFL draft, the season's length and dates, bowl eligibility, who may not play in the 2026 postseason, the College Football Playoff of 2026 and of 2027, the play-offs of the FCS, Division II, Division III, the NAIA and the junior colleges, and the aid rules of every level. The teams and conferences are in `spec\COLLEGE_TEAMS_RESEARCH.part01.md` and the next parts; the sources' terms in `spec\COLLEGE_DATA_SOURCES.md`.

The parts (each under 55 KB, read in order):

- Part 1 (this file): sources and method, Division I players' rules, the FBS postseason and season frame, the lower levels.
- Part 2: the bowls of 2026-27, their plain names and tie-ins.

## 1. Sources and method

### 1.1 Method

- Every page was saved raw into `work\c12\` (gitignored) with its address, time and SHA-256 in that folder's `SOURCES.tsv` files, and read there as text; pages built by script were read in the built-in browser from the page's own table, never from a tool's summary (B-P171, B-T178). PDF tables were read again in raw order (`pdftotext -raw`, B-T177).
- Seven research helpers (Tier 2) each took one topic (FBS conferences, FCS conferences, the lower levels, Division I players' rules, the FBS postseason, the bowls, rivalries and awards, the sources' terms and stadiums). The lead checked every claim that changes the plan against the saved page itself (B-T179): the bowl-eligibility bylaw (manual PDF page 306, raw), the eligibility changes (Eligibility 101 lines 204 to 244), the June 2026 Cabinet actions (lines 193 to 195), the 24-team playoff (lines 229 to 266 of the stripped page), the FCS field (manual lines 576 to 705 and 1054 to 1056), the bowl names, James Madison's date and the four power conferences' last title games.
- Tags: SRC-OFFICIAL (the governing body's or the school's or conference's own page or document), SRC-SECONDARY (a newspaper, a reference site), UNVERIFIED (said by one weak source or a search summary only), INFERRED (the lead's reading or arithmetic). Dates are 2026 unless said.
- Copyright: facts, numbers, addresses and the rules in plain words; no page is quoted at length. The pages stay in `work\`.

### 1.2 Sources (short names used below)

- [DIM] 2026-27 NCAA Division I Manual, pages stamped 9/4/26, 414 pages. The NCAA's own download was unreachable (its shop lists the PDF as sold out; the legislative site answers Access Denied); the copy read is the NCAA's document as a member school posted it: https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/ualbanysports.com/documents/2026/9/15/NCAA_Division_I_Manual_2026-27.pdf (linked from https://ualbanysports.com/documents/2026/9/15/NCAA_Division_I_Manual_2026-27.pdf), SHA-256 begins 54B05742FFD7. Page numbers below are printed numbers; the PDF page is printed + 11. Tagged SRC-OFFICIAL (school-hosted copy).
- [E101] NCAA, "Division I age-based eligibility rules: Eligibility 101": https://www.ncaa.org/sports/2026/6/23/ncaa-division-i-age-based-eligibility-rules-eligibility-101.aspx , no date shown, read 2026-12-10.
- [NAGE] NCAA news, 2026-06-23, "Division I adopts age-based eligibility model": https://www.ncaa.org/news/division-i-adopts-age-based-eligibility-model/
- [NTW] NCAA news, 2026-10-07, new transfer windows: https://www.ncaa.org/news/division-i-cabinet-approves-new-transfer-windows-in-several-sports/
- [NTP] NCAA news, 2026-02-27, football transfer-window penalties: https://www.ncaa.org/news/2026/2/27/media-center-di-cabinet-endorses-football-proposal-for-transfer-window-penalties.aspx
- [HQA] NCAA, questions and answers on the House settlement, updated 2026-05-29: https://ncaaorg.s3.amazonaws.com/governance/d1/legislation/May2026D1Gov_PhaseEightSetQuestionandAnswer.pdf
- [B15] NCAA, 2024-25 Division I Bylaw 15 (kept for schools that do not opt in): https://ncaaorg.s3.amazonaws.com/governance/d1/legislation/2026-27/2024-25D1GMS_Bylaw15.pdf
- [APR] NCAA, Academic Progress Rate page: https://www.ncaa.org/what-we-do/research/academic-progress-rate/ ; [APRN] NCAA news 2026-05-05: https://www.ncaa.org/news/2026/5/5/media-center-division-i-student-athletes-increase-academic-success.aspx
- [NFLD] NFL Football Operations, draft rules: https://operations.nfl.com/calendar-events/nfl-draft/nfl-draft-rules
- [CAB] NCAA news, 2026-06-24, Division I Cabinet actions (the FBS season and bowl items are inside a release titled after a soccer item): https://ncaa.org/news/2026/6/24/media-center-di-cabinet-remands-two-semester-mens-soccer-proposal-to-oversight-committee-for-further-review.aspx
- [P57] NCAA news, 2026-05-08, the 5-7 bowl proposal: https://www.ncaa.org/news/media-center-di-fbs-proposal-would-allow-conferences-more-flexibility-to-fulfill-bowl-game-agreements/
- [OC3] FBS Oversight Committee report, 2026-03-19: https://ncaaorg.s3.amazonaws.com/committees/d1/fbsfboc/MAR2026D1FBSOC_Report.pdf ; [OC5] its report of 2026-05-07: https://ncaaorg.s3.amazonaws.com/committees/d1/fbsfboc/MAY2026D1FBSOC_Report.pdf
- [CFP12] College Football Playoff, 12-team format (shows the 2026-27 bracket): https://collegefootballplayoff.com/sports/2024/5/29/12-team-format ; [CFP24] 24-team format: https://collegefootballplayoff.com/sports/2026/11/9/24-team-format ; [CFPS] 2026-27 schedule: https://collegefootballplayoff.com/news/2026/6/1/26-27-broadcast-sked.aspx . Pages built by script; read from the saved HTML with tags stripped.
- [NCS] NCAA.com, 2026-12-06, the CFP schedule: https://www.ncaa.com/news/football/article/2026-12-06/2026-27-college-football-playoff-schedule-dates-tv-channel-sites ; [NSS] NCAA.com, the 2026 season start: https://www.ncaa.com/news/football/article/2026-08-24/college-football-schedule-when-does-2026-college-football-season-start
- [PCM] NCAA 2026-27 Division I Football Championship (FCS) Pre-championship Manual: https://ncaaorg.s3.amazonaws.com/championships/sports/football/d1/2026-27D1MFB_PreChampManual.pdf ; [FCSF] NCAA release, 2026-11-22, the FCS field: https://www.ncaa.com/news/football/article/2026-11-22/2026-ncaa-division-i-football-championship-field-announced
- [D2T] NCAA release, 2026-11-15, the Division II field: https://www.ncaa.com/news/football/article/2026-11-15/teams-announced-2026-ncaa-dii-football-championship ; [D2B] Division II bracketing, dated 10/28/2026: https://ncaaorg.s3.amazonaws.com/championships/sports/football/d2/2026-27D2MFB_BracketingInitiatives.pdf ; [D2E] NCAA.com, 2026-08-06: https://www.ncaa.com/news/football/article/2026-08-06/everything-know-about-2026-dii-football-championship
- [D3F] NCAA release, 2026-11-15, the Division III field: https://ncaa.com/news/football/article/2026-11-15/ncaa-diii-football-committee-selects-championship-field ; [D3S] NCAA.com bracket page, 2026-12-05: https://www.ncaa.com/news/football/article/2026-12-05/2026-diii-football-championship-bracket-schedule-scores
- [NFM] NAIA 2026 Football Championship Series manual: https://www.naia.org/wp-content/uploads/2026/10/2026-NAIA-FCS-Manual.pdf ; [NFF] NAIA, the 2026 field: https://www.naia.org/news/football/four-first-round-matchups-a-dozen-top-seeds-slated-for-2026-naia-football-championship-series/ ; [NFC] https://www.naia.org/sports/football/championships/ ; [NHB] NAIA Handbook 2025-2026: https://www.naia.org/wp-content/uploads/2026/05/2025_Official_Handbook.pdf
- [NJSC] NJCAA 2026-27 Sport Codes (saved by C1.1, `work\c11\web_njcaa\`), football pages 53 to 56.
- [D2P] NCAA, Division II partial-scholarship model (equivalency chart, no date): https://www.ncaa.org/sports/2014/9/25/division-ii-partial-scholarship-model.aspx ; [D3R] NCAA, 2026-27 Division III Summary of NCAA Regulations: https://ncaaorg.s3.amazonaws.com/compliance/forms/d3/2026-27/2026-27D3Comp_SummaryofNCAARegulations.pdf
- [MICH] NCAA news 2025-08-15 (Michigan infractions): https://www.ncaa.org/news/2025/8/15/media-center-overwhelming-evidence-shows-impermissible-scouting-scheme-in-michigan-football-program.aspx ; [FAMU] Florida A&M, 2026-04-10: https://famuathletics.com/news/2026/4/10/famu-football-receives-ncaa-apr-penalties-university-outlines-path-forward.aspx
- Secondary: [FSC] FootballScoop, 2026-08-18, the new start dates: https://www.footballscoop.com/2026/08/18/ncaa-finalizes-new-start-date-fbs-fcs-football-seasons ; [FBH] fbschedules.com, the Hawaii exemption: https://fbschedules.com/college-football-schedule-2026-the-hawaii-exemption-and-week-zero/ ; [NDV] a North Dakota news page of 2026-06-26 on NDSU's bowl eligibility (saved as `ndsu_valleynews`).

## 2. Division I: the players' rules for 2026-27

### 2.1 Roster and athletics aid

- Roster limit 105 in football, one number for the FBS and the FCS, for every school in a defendant conference of the House settlement (ACC, Big Ten, Big 12, Pac-12, SEC) or that opts in. Bylaw 17.2, [DIM] printed pages 194 and 195. SRC-OFFICIAL.
- A "designated student-athlete" (a player kept on under the settlement) does not count toward the 105; the limit itself is never more than 105. [HQA] PDF page 13; [DIM] 17.2.2.2. SRC-OFFICIAL.
- The roster is filed no later than the day before the first game that counts for championship selection, or December 1, whichever is earlier (17.2.1). A rostered man may be replaced only for set reasons: a season-ending injury or illness after filing and before the first game, a midyear withdrawal (transfer, professional draft), eligibility used up between terms, permanent ineligibility, entering a professional draft while full time (17.2.5). In football a man replaced at midyear may still play in the second term, so in a bowl or the playoff (17.2.5.1). A man whose career ended by medical disqualification leaves the count from the next roster year (17.2.2.4); a man with a season-ending injury before filing may rehabilitate off the count (17.2.2.3). [DIM] printed pages 195 to 197. SRC-OFFICIAL.
- No team aid limit at all for these schools: the 2026-27 manual holds no scholarship count or equivalency cap for any sport; Bylaw 15 only limits one person's aid to the cost of attendance (15.1, with a Pell Grant exception 15.1.1). [DIM] printed page 158; [HQA] question B2. SRC-OFFICIAL.
- A school that does not opt in is not bound by the 105; its roster size is set by its conference or itself; if it gives aid above the old 2024-25 team limits it is bound by the settlement, roster limit included; a conference may set a lower limit, but not below the sport's 2024-25 scholarship limit. [HQA] questions A11, A15, A16, B2, D6. SRC-OFFICIAL.
- The old team limits that remain the line for such a school: FBS 85 counters (15.5.6.1); FCS 63 equivalencies and 85 counters (15.5.6.2), a need-based program with no athletics aid (the Ivy League's kind) allowed (15.5.6.2.1). [B15] document pages 20 and 21; [HQA] question B8 repeats the 63 for an FCS school that does not opt in. SRC-OFFICIAL.
- The FCS minimum for counting as a bowl win: an FCS opponent must have averaged at least 56.7 football grants-in-aid a year over a rolling two years (section 3.1). [DIM] 18.7.2.1.1, printed page 295; [HQA] question B7. SRC-OFFICIAL.
- Which schools opted in, school by school: not read (no list was found in this session). Default for the game: every FBS school and every FCS school with athletics aid plays at 105 and unlimited aid; the Ivy League and the Pioneer Football League give no athletics aid (C1.3a decides how the model shows it). INFERRED.
- Limit on the number of new players a team may sign a year: none in the 2026-27 manual (the old initial-counter limit lived in the team limits that no longer bind). Not found as a present rule. SRC-OFFICIAL by absence.

### 2.2 Eligibility: the age-based five years

- The rule in the manual, Bylaw 12.6 and 12.6.1, "Revised 6/24/26 effective 8/1/26": a player's eligibility for practice and games is limited to five years. The five years begin at the earlier of: the regular term in which he first enrolls full time at a college (in the United States or abroad), or the start of the regular academic year right after his 19th birthday; a man who turns 19 on or after September 1 starts at the next academic year unless he enrolls earlier. [DIM] printed pages 43 and 44. SRC-OFFICIAL.
- The clock does not stop for sitting out, redshirting or transferring. It stops only for service in the armed forces, an official religious mission or foreign aid service of the U.S. government, each only when the person plays no organized competition then (12.6.6, 12.6.6.3), and for pregnancy with medical papers (12.6.7). No waiver of the five years exists (12.6.8). [DIM] printed pages 44 and 45; [E101]. SRC-OFFICIAL.
- Gone under the new model, by the NCAA's own list: seasons of competition, the athletics redshirt rules, delayed-enrollment rules, sport-specific enrollment timelines, the academic nonqualifier season limits; and the waivers for medical hardship, extension, season of competition, athletics activity and delayed enrollment. [E101], lead-checked in the saved page (lines 204 to 244). SRC-OFFICIAL.
- The change over: the Division I Cabinet approved the model on 2026-06-23 (final the next day). From fall 2027, a player who first enrolls full time has only the age-based rule. Everyone else (current players with eligibility left after 2025-26, and first-time full-time enrollees of 2026-27) gets whichever is better for him: the old rule (four seasons of competition within five years) or the age-based one. A man who used his last season in 2025-26 gets nothing more. Waiver requests under the old rules for events in or before 2025-26 had to reach the NCAA by 2026-07-31. [NAGE], [E101]. SRC-OFFICIAL.
- So "five for five" is not exact: a man who enrolls by the academic year after his 19th birthday generally has up to five years; a later start can leave fewer. [E101]. SRC-OFFICIAL.
- A draft of 2026-05-29 also started the clock at high-school graduation; the adopted text has only enrollment and the 19th birthday. SRC-OFFICIAL (an NCAA draft document posted by a third party), read and set aside.

For the game (college-06 DY-01, DY-02, DY-09; decision D-1034): a player's eligibility is a five-year clock from the earlier of his first full-time enrollment and the year after he turns 19; there are no seasons of competition to count, no redshirt and no medical hardship year in a dynasty that starts in 2026 for players who first enroll from fall 2027; the men already on 2026 rosters keep the better of the two rules, which the game models as five years with up to four played (the old rule) for the classes of 2025 and earlier.

### 2.3 Redshirt and medical hardship

- The redshirt is eliminated under the age-based model; the NCAA's May draft says the football and wrestling redshirt exceptions no longer matter because a player may play the maximum games in each of his five years. [E101]; the draft of 2026-05-29, PDF page 2. SRC-OFFICIAL.
- The old football rule (a number of games a man could play and keep the season) is not in the 2026-27 manual and was not read in any saved official text. The plan's "four regular-season games" (DY-02) stays UNVERIFIED; it still matters only for the transition players who choose the old rule.
- Medical hardship waivers are eliminated; the old conditions (when the injury happened, how many games played) were not read in an official text. A search summary said "three games or 30 percent, injury in the first half of the season"; UNVERIFIED.
- Related rules that stay: the roster's injury items of section 2.1 (17.2.2.3 and 17.2.2.4).

### 2.4 Transfers

- The window in the manual: the player gives written notice and completes the transfer education module during January 2 to 16; Figure 13-1 gives 2027-01-02 to 2027-01-16 for the FBS and the FCS. Bylaw 13.1.1.4.3 (revised 4/27/26), [DIM] printed page 57; Figure 13-1, printed page 123 (read raw). SRC-OFFICIAL.
- A later change: on 2026-10-07 the Division I Cabinet approved, for football (FBS and FCS) "moving forward", a ten-day window beginning the first business day after January 1. [NTW], lead-checked in the saved page (line 190). SRC-OFFICIAL. In 2027, January 1 is a Friday, so the first business day is Monday January 4 and the ten days are January 4 to 13 (INFERRED). The release does not say whether the 2026-27 window already uses it; the manual was stamped before the vote. Default for the game: the October rule (D-1035).
- The school enters the player in the national transfer database within two business days of the notice or the module, whichever is later. [DIM] 13.1.1.4.3, printed page 57. SRC-OFFICIAL.
- Exceptions: a team still in a postseason game on or after January 12: five days in a row from the day after its last game (13.1.1.4.3.1); aid cut, cancelled or not renewed: 30 days (13.1.1.4.3.2); the school drops football: any time (13.1.1.4.3.3); the head coach leaves: up to 15 days in a row within January 3 to June 30, starting five days after a new head coach is hired or announced on or after January 2, or on the 31st day when no coach is named within 30 days and that day falls after January 2; both triggered between January 2 and June 15 (13.1.1.4.3.4). [DIM] printed pages 57 and 58. SRC-OFFICIAL.
- Playing at once: a four-year transfer is eligible to play if he would have been academically eligible at the old school; no year in residence (14.5.5). [DIM] printed page 148. SRC-OFFICIAL. No limit on how many times a man may transfer was found.
- A school that plays, signs or rosters a man who did not come through the window: the head coach is barred until half the season's maximum games are played and the school is fined 20 percent of the sport's budget (13.1.1.4.9, for transfers on or after 2026-02-25); more if the school fails to apply it (13.1.1.4.9.1). [DIM] printed page 59; [NTP]. SRC-OFFICIAL. The game never lets a school take a man outside the window, so it needs no penalty.

### 2.5 Signing

- The manual speaks of an "athletics aid agreement" and a "settlement related benefits agreement" signed in fixed periods (13.02.13) and bars any letter-of-intent program with other dates (13.9.3). [DIM] printed pages 50, 51, 91 and 92. SRC-OFFICIAL. An NCAA statement that the National Letter of Intent itself ended was not found; UNVERIFIED. The game says "signs with" and never names the letter.
- Football periods for high-school, prep-school and two-year-college prospects (13.02.13.1): early period from the Wednesday (7 a.m.) before the first Saturday in December through the following Friday; midyear two-year-college transfers may first sign that same Wednesday; regular period from the first Wednesday (7 a.m.) in February. Figure 13-2 for 2026-27: early period 2026-12-02 to 2026-12-04; regular period from 2027-02-03, its end set by the school's aid policy. Four-year transfers in the database may sign from January 2, 7 a.m. (13.02.13.2(c)). [DIM] printed pages 50, 51 and 124 (Figure 13-2, read raw). SRC-OFFICIAL.
- A written offer of aid needs the prospect registered with the NCAA Eligibility Center (13.9.2). [DIM] printed page 91. SRC-OFFICIAL.

### 2.6 The academic rule that can bar a team

- A team needs a multi-year Academic Progress Rate of at least 930 to play in the postseason ("currently 930"; the maximum is 1,000). [APR]. SRC-OFFICIAL. Penalties, with the loss of postseason play, resumed in 2025 and continue. [APRN]. SRC-OFFICIAL.
- In the manual: a team that fails the academic performance program is ineligible for postseason play as the program's policies set (14.8.1.2); a penalized team must meet the factors three years in a row to leave the penalties (14.8.1.1.3); a school that has not filed its APR by the deadline may enter no team in postseason play, bowls included (14.01.6.1 to 14.01.6.3). [DIM] printed pages 125, 150 and 151. SRC-OFFICIAL. The penalty tiers below 930 are in the program's own policy, not read.
- For the game (DY-64): every team's APR is modelled as a hidden number that almost always clears 930; a team under it cannot play in a bowl or the playoff. The real teams barred in 2026 are in section 3.3.

### 2.7 The NFL draft and going back to school

- The NFL's rule: a player must be three years out of high school and must have used up his college eligibility before the next college season, or have the league's approval to enter early. [NFLD]. SRC-OFFICIAL.
- The NCAA's rule (12.2.3.2.5, football): a man may enter the NFL draft once before his first full-time enrollment and once after, if he is not drafted; after entering he keeps his eligibility only if he tells his athletics director in writing, within 72 hours after the NFL's declaration date, that he is going back. Revised 4/15/26. [DIM] printed page 39. SRC-OFFICIAL. The 2027 calendar dates were not found (the NFL page shows the deadlines without a day).
- A man who enters the draft while full time may be replaced on the roster count (17.2.5(e)); a man may ask a professional league about his draft value without losing eligibility (12.2.3.1). [DIM] printed pages 38 and 197. SRC-OFFICIAL.

## 3. The FBS postseason and the season's frame

### 3.1 Bowl eligibility (DY-64, Q-1018)

Read by the lead in [DIM] printed page 295 (PDF page 306, raw order), Bylaw 18.7.2. SRC-OFFICIAL:

- 18.7.2.1, revised 6/24/26: a "deserving team" has a number of wins against FBS opponents at least equal to its overall losses; ties do not count.
- 18.7.2.1.1: one win a year against an FCS opponent counts, only when that opponent averaged at least 56.7 football grants-in-aid a year over a rolling two years.
- 18.7.2.1.2: a team that loses its conference championship game stays a deserving team.
- 18.7.2.1.3, revised 6/24/26 and 6/30/26: when there are too few deserving teams, all deserving teams go first, then alternates in this order: (a) a team that would have qualified but its one FCS opponent missed the 56.7 average and a waiver was denied; (b) a team that played 13 regular-season games and went 6-7 with six counting wins; (c) a team with at least five counting wins and at most seven losses whose multi-year APR allows postseason play. If a team accepts a bid and cannot play, the replacement comes from FBS schools whose multi-year APR allows postseason play.
- 18.7.2.2: a team plays only one bowl a year, except games of the College Football Playoff.
- The June 2026 change: the APR no longer decides the ORDER of the 5-7 alternates; the 930 minimum stays. [CAB] (lead-checked, line 194); [OC3] page 2 names the bylaw 18.7.2.1.3-(d). How the 5-7 teams are then ordered is not in the manual text; the FBS Oversight Committee's May proposal gives the choice to the conference with an unfilled bowl tie-in ([P57], [OC5] item 1, "informational"); not confirmed as adopted. UNVERIFIED.
- For the game (decision D-1036): "bowl-eligible" means FBS wins at least equal to losses, with one FCS win counted when the opponent's program gives full aid (every FCS team in the game with athletics aid counts, the Ivy League and the Pioneer League do not); a 6-7 team with 13 games and the 5-7 teams fill the remaining places in that order, the 5-7 teams ordered by the conference with the open place, else by record and then the game's strength rating.

### 3.2 Who may play: reclassifying schools (Q-1018)

- Changed in June 2026: the Division I Cabinet made schools moving from the FCS to the FBS eligible for bowl games from the 2026 season, when they meet the deserving-team rule and every FBS sponsorship and reclassification requirement. [CAB], lead-checked (line 195). SRC-OFFICIAL. The committee described the proposal (No. 2026-31) as covering bowls "or games in the College Football Playoff" ([OC5] item 2); the Cabinet's own words name only bowls. The playoff part: UNVERIFIED.
- So North Dakota State (Mountain West, football only), Sacramento State (MAC), Delaware and Missouri State (Conference USA) may play in 2026 bowls if they are deserving teams; pages written before the vote that call them ineligible are stale. [CAB] SRC-OFFICIAL; [NDV] SRC-SECONDARY.
- Whether a reclassifying school may play in its conference's title game: no official statement found. A conference's own policy may bar it (the Conference USA tie-breaker bars a team that is not bowl-eligible: teams research part 1 section 3.3). Default: allowed.
- For the game: no team is barred for reclassifying; `college-03` section 10 is corrected (decision D-1036).

### 3.3 Who may not play in the 2026 postseason (Q-1018)

- FBS: no 2026 postseason ban found. Michigan (infractions decision of 2025-08-15) was given a fine equal to its postseason revenue share for 2025 and 2026 instead of a ban. [MICH], SRC-OFFICIAL. Akron (FBS, APR 914) was barred in 2025 and got a waiver to play in 2026: SRC-SECONDARY (an ESPN headline only). The NCAA's searchable APR database, which lists every team penalized, was not opened.
- FCS: Florida A&M is ineligible for the 2026 postseason under APR penalties (its own announcement, [FAMU], SRC-OFFICIAL). Alabama A&M and Mississippi Valley State were reported with the same level of penalty (SRC-SECONDARY, the page was gone, HTTP 410; UNVERIFIED); Alabama A&M played the 2026 SWAC title game, so a waiver or a different penalty is likely (INFERRED).
- FCS schools in transition, barred from the FCS playoffs in 2026 (an asterisk in the NCAA's manual): New Haven and Mercyhurst (Northeast Conference, eligible 2028), West Georgia (United Athletic, eligible 2028), West Florida (United Athletic, eligible 2029); Chicago State (first season, independent in 2026, eligible 2027). [PCM] pages 22 and 23; NCAA.com's realignment table. SRC-OFFICIAL.
- For the game (DY-64): a "postseason ban" list per season in the data file, 2026: Florida A&M only (FCS playoffs and the Celebration Bowl); the FCS transition schools as above; the list is checked again in each season's update.

### 3.4 The College Football Playoff, 2026-27 (12 teams)

- The field: five conference champions with automatic bids (ACC, Big Ten, Big 12, SEC, and the highest-ranked champion of the American, Conference USA, MAC, Mountain West, Pac-12 and Sun Belt) and seven at-large teams. Seeds 1 to 4 are the four highest-ranked teams and get byes; seeds 5 to 12 play the first round at the higher seed's stadium; a champion ranked outside the top 12 goes in at the bottom; no reseeding and no change to avoid rematches. The No. 1 seed picks its quarterfinal bowl, then No. 2 and No. 3; the bracket pairs 1 with 8 or 9, 4 with 5 or 12, 2 with 7 or 10, 3 with 6 or 11. [CFP12]. SRC-OFFICIAL. It is the third and last season of the 12-team format. [NSS].
- The 2026 field (Selection Day, Sunday 2026-12-06): 1 Georgia, 2 Utah, 3 Notre Dame, 4 Wake Forest, 5 Texas, 6 Tennessee, 7 Miami, 8 BYU, 9 Indiana, 10 Texas Tech, 11 Iowa, 12 Boise State. [CFP12], [NCS]. SRC-OFFICIAL.
- First round: Friday 2026-12-18 Indiana at BYU; Saturday 2026-12-19 Iowa at Tennessee, Boise State at Texas, Texas Tech at Miami. Quarterfinals: Fiesta Bowl Wednesday 2026-12-30 (Utah); Friday 2027-01-01 Cotton Bowl (Notre Dame), Peach Bowl (Georgia), Rose Bowl (Wake Forest). Semifinals: Orange Bowl Thursday 2027-01-14 (Rose winner against Peach winner), Sugar Bowl Friday 2027-01-15 (Cotton winner against Fiesta winner). Championship: Monday 2027-01-25, Allegiant Stadium, Las Vegas, 7:30 p.m. Eastern. [CFPS], [CFP12], [NCS]. SRC-OFFICIAL.
- Later title games: 2028 New Orleans (January 24), 2029 Tampa Bay (January 22), 2030 Miami Gardens (January 21). [CFPS]. SRC-OFFICIAL.

### 3.5 The College Football Playoff from 2027-28 (24 teams)

- Decided and published (not a proposal), read by the lead in [CFP24] (stripped page lines 229 to 266): from the 2027 season the field is 24 teams: four automatic bids for the ACC, Big Ten, Big 12 and SEC champions, one automatic bid for the highest-ranked team from the American, Conference USA, MAC, Mountain West, Pac-12 or Sun Belt, and 19 at-large teams. Seeds 1 to 8 get byes and host a second-round game on campus; seeds 9 to 16 host seeds 17 to 24 in the first round on campus; 16 campus games; the quarterfinals and semifinals are played in the six CFP bowls (Cotton, Fiesta, Orange, Peach, Rose, Sugar); 23 games in all; the title game stays at its host city. SRC-OFFICIAL.
- Note on the wording: the page says the sixth bid goes to the highest-ranked "team" of those six conferences, not "champion". Each conference names its own champion ([CFP24] line 243). Default for the game: the highest-ranked champion of those six (D-1036); C1.3a and the season update check the word.
- The four power conferences each announced that their 2026 title game is their last (ACC, Big Ten, Big 12, SEC, each on its own site): teams research part 1 section 3.2. How they name a champion from 2027 is not yet said.
- The dates of the 24-team rounds are not in the page text (its fact-sheet PDF answered a script shell). Default: the first round on the weekend after the last regular-season Saturday, the second a week later, then the bowls as in 2026-27 (C2.4e designs it).

### 3.6 The season's length and dates

- 12 regular-season games at most (17.13.6.1; revised 6/25/25, effective 8/1/26); a player plays at most 12 a year (17.13.6.1.2). Exempt: a spring game, one conference championship game, one bowl or the playoff games, and others (17.13.6.2.1). [DIM] printed pages 226 and 227. SRC-OFFICIAL. A game in Hawaii, Alaska or Puerto Rico does not count against the limit (17.13.6.2(f)), so Hawaii and its visitors may play 13: SRC-SECONDARY ([FBH]); in 2026 San Jose State plays 13.
- First game, 2026: FBS not before the Thursday before Labor Day (17.13.4.1); FCS not before the Thursday 13 weeks before the FCS selection date. [DIM] printed page 224. SRC-OFFICIAL. In practice FCS games began Thursday 2026-08-27, FBS Week 0 was Saturday 2026-08-29, Week 1 Thursday 2026-09-03 to Monday 2026-09-07. [NSS]. SRC-OFFICIAL.
- From the 2027 season (17.13.4.1 "Revised 6/24/26 effective 8/1/27"): FBS not before the Thursday before the Saturday 14 weeks before the first Saturday in December. The Cabinet's words: a standard FBS season of 14 total weeks ending the week after Thanksgiving, up to 12 games. [DIM] printed page 224; [CAB] (lead-checked, line 193); [OC3] page 3. SRC-OFFICIAL. FootballScoop lists the FBS first Thursdays 2027 to 2031 as August 26, 24, 23, 29 and 28, and the FCS as August 19, 17, 16, 22 and 21 (SRC-SECONDARY, [FSC]; INFERRED to agree with the rule, the lead checked 2027: the first Saturday of December 2027 is December 4, 14 weeks earlier is Saturday August 28, the Thursday before is August 26).
- Last regular-season game: not after the second Saturday (or the following Sunday) of December, except the spring game and postseason games (17.13.5). [DIM] printed pages 224 and 225. SRC-OFFICIAL.
- Conference title games of 2026 were played Friday 2026-12-04 and Saturday 2026-12-05, the playoff field named Sunday 2026-12-06. Teams research part 1 section 3; [CFP12]. SRC-OFFICIAL.
- No NCAA bylaw on conference title games was read (the old rule of 12 members and two divisions was relaxed in 2016; UNVERIFIED). Each conference decides how its champion is set ([CFP24]).

## 4. The levels below the FBS: play-offs and aid (Q-1030)

### 4.1 FCS

- Field of 24: 11 conference champions with automatic bids and 13 at-large teams; 16 seeds, the top 8 with byes who host the second round; seeds 9 to 16 host the 8 unseeded teams in the first round, paired mostly by distance, teams of one conference kept apart in round one unless they did not meet in the season; every game to the semifinals at the higher seed's field. [PCM] printed pages 13, 14 and 16 (lead-checked: "a field of 24 teams", "Eleven", "13 at-large spots"); [FCSF]. SRC-OFFICIAL. NCAA.com's bracket and selection pages say 14 at-large; that is a leftover, 11 + 13 = 24.
- The 11 conferences with an automatic bid in 2026: Big Sky, CAA, Ivy League, Missouri Valley, Northeast, Ohio Valley, Patriot, Pioneer, Southern, Southland, United Athletic. The MEAC and SWAC did not apply. [PCM] page 14. SRC-OFFICIAL. The Ivy League's champion has played since 2025.
- Dates 2026-27: selection Sunday 2026-11-22; first round 2026-11-28; second round 2026-12-05; quarterfinals 2026-12-11 and 12; semifinals 2026-12-19; championship Monday 2027-01-11, 7:30 p.m. Eastern, FirstBank Stadium, Nashville. Tentative 2027-28: selection 2027-11-21, rounds 11-27, 12-04, 12-10 and 11, 12-17 and 18, final 2028-01-10. [PCM] page 10. SRC-OFFICIAL.
- 2026 seeds 1 to 8: Montana State, Tarleton State, South Dakota State, Lamar, Stephen F. Austin, Youngstown State, South Dakota, Mercer. [FCSF]. SRC-OFFICIAL.
- The Celebration Bowl: the SWAC title-game winner against the MEAC champion (the best conference record), Saturday 2026-12-12, noon Eastern, Mercedes-Benz Stadium, Atlanta; 2026: South Carolina State against Prairie View A&M. NCAA.com, SRC-OFFICIAL; the bowl's own site, SRC-OFFICIAL. Whether a MEAC or SWAC team may be chosen at large for the playoff: not stated; UNVERIFIED (default: no).
- Aid: as section 2.1 (105 and no team limit for opted-in schools; 63 equivalencies and 85 counters for a school that does not opt in; no athletics aid in the Ivy League and the Pioneer League).

### 4.2 Division II

- Field of 32, four super regions of 8, seeds 1 to 4 in each and four unseeded, no byes; 15 conferences with an automatic bid and 17 at-large chosen with the NCAA Power Index; the Gulf South (3 football schools) has no automatic bid. [D2T], [D2B] pages 1 and 2. SRC-OFFICIAL.
- Dates: 2026-11-21, 11-28, 12-05 (regional finals), 12-12 (semifinals on campus), final Saturday 2026-12-19, McKinney ISD Stadium, McKinney, Texas. [D2E], [D2T]. SRC-OFFICIAL.
- Aid: 36.0 equivalencies a team in football. [D2P], a chart with no date and no bylaw number. SRC-OFFICIAL (undated). No roster limit found.

### 4.3 Division III

- Field of 40: 29 conferences with an automatic bid and 11 at-large teams, chosen with the NCAA Power Index; 8 first-round games, so 24 teams start in the second round (INFERRED from 8 sites). [D3F]. SRC-OFFICIAL. The NCAA.com bracket page says 28 automatic bids, a stale line (29 + 11 = 40).
- Dates: 2026-11-21, 11-28, 12-05, 12-12 (quarterfinals), 12-19 (semifinals); the final (the Stagg Bowl) Sunday 2027-01-03, Salem Stadium, Salem, Virginia; the 2027 season's final 2028-01-05 in Canton, Ohio. [D3F], [D3S]. SRC-OFFICIAL.
- Aid: none for athletics; a player may receive only aid not based on athletics (Bylaw 15.02.2.2). [D3R] page 4. SRC-OFFICIAL. No roster limit found.

### 4.4 NAIA

- The NAIA Football Championship Series: 20 teams seeded 1 to 20, the top 12 with byes, seeds 13 to 20 in four first-round games; 2026: 13 automatic and 7 at-large. Rounds 2026-11-21, 11-28, 12-05, 12-12 (all on campus), final 2026-12-19, Crowley ISD Stadium, Fort Worth, Texas. [NFM], [NFF], [NFC]; the coaches manual of C1.1. SRC-OFFICIAL.
- Aid: upper limit of institutional aid 24 for football (Council of Presidents policy, Article XII, H). [NHB] (the 2025-26 handbook; the 2026-27 coaches manual points to the same article). SRC-OFFICIAL. The handbook's unit is "upper limits", read as equivalencies (INFERRED). No roster limit found.

### 4.5 Junior colleges

- NJCAA: Division I and Division III football. 2026: regular season ends 2026-11-07; Division I semifinals (No. 4 at No. 1, No. 3 at No. 2 of the final poll) and the non-championship bowls 2026-11-20 to 22; Division III final (No. 1 against No. 2) 2026-12-05 at College of DuPage, Glen Ellyn, Illinois; Division I final 2026-12-06 at West Texas A&M, Canyon, Texas. Bowl eligibility: .500 or better (ties not counted), at least half the schedule against NJCAA members, at least nine games; one bowl a team. A championship game allows 113 people on the sideline in Division I and 119 in Division III (a game-day limit, not a squad limit). No aid limit or squad limit in the Sport Codes. [NJSC] pages 53 to 56. SRC-OFFICIAL.
- California (3C2A): the state's own sites refused reading (HTTP 403); the play-off and aid rules were not read. UNVERIFIED (C12.4).

## 5. What is still not verified

- The old four-game redshirt rule and the old medical hardship conditions (only for transition players who choose the old rule).
- Whether the October 2026 transfer window already applies in January 2027 (default: yes, January 4 to 13).
- The ordering of 5-7 bowl alternates after June 2026; whether reclassifying schools may play in the College Football Playoff and in conference title games.
- The NCAA's full list of 2026 APR postseason bans (its database was not opened).
- Which Division I schools opted in to the House settlement, school by school.
- The 24-team playoff's dates.
- The Division II equivalency chart's date and bylaw; any roster limit below Division I; the California junior colleges' rules.
