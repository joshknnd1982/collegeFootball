# COLLEGE_RULES_RESEARCH, part 1: the summary

Session C1.1 of College Football, 2026-12-10 (phase CP1, the rulebook; college-07). This file is the research behind `college-02-rules-ncaa-vs-nfl.md`: the 2026 NCAA rules book read whole, every CR item of college-02 confirmed or corrected with its rule address, the new differences the reading found, the questions it settles, and the foul table `spec\college_fouls.tsv`. The build sessions of phase CP3 build from college-02 and this file; the rules audit (C3.9) checks every CR item against the book again.

The parts (each under 55 KB, read in order):

- Part 1 (this file): the sources and the method, the levels that use the book, the 2026 changes, the verdict on every CR item, the new differences (CR-78 to CR-111), the questions settled, the foul table, what is still not verified.
- Parts 2 and 3: rules 1, 2 and 3 (the field and players, definitions, periods, time factors, substitutions).
- Part 4: rules 4, 5 and 6 (the ball in play, series of downs, kicks).
- Parts 5 and 6: rules 7 and 8 (the snap and passes, scoring).
- Part 7: rules 9 and 10 (conduct of players, penalty enforcement).
- Part 8: rules 11 and 12 (officials, instant replay) and the appendixes.
- `spec\college_fouls.tsv`: every foul of the book, one row each (section 6).

## 1. Sources and method

### 1.1 Sources

- [N26] 2026 NCAA Football Rules and Interpretations, the official book: https://ncaaorg.s3.amazonaws.com/championships/sports/football/rules/PRMFB_RulesBook.pdf . The copy read: `work\rulebooks\ncaa_football_rules_2026.pdf`, 10,917,166 bytes, SHA-256 2A9E63B038B6EFC70AD846487F33FDDA175993C2229C911C3E06291EC74A9DD5 (working material, gitignored, never committed).
- [N26C] 2026 NCAA Football Rules Changes (April 2026, the national coordinator of officials): https://ncaaorg.s3.amazonaws.com/championships/sports/football/rules/2026PRMFB_2026RuleChanges.pdf , fetched 2026-12-10, SHA-256 776720096A03908B178AD2D372D6DFBD3555C5723BFB024A7EFA514EB3D6CF39, read whole. It agrees with the book's own list of changes (section 1.3).
- [N25C] The NCAA's release of 2025-04-16, "Changes to injury timeouts approved in football": https://www.ncaa.org/news/2025/4/16/media-center-changes-to-injury-timeouts-approved-in-football.aspx , read in the built-in browser on 2026-12-10 (a plain fetch was refused by the site's protection). It settles CR-07 (section 4).
- [NFL26] 2026 Official Playing Rules of the NFL: https://static.www.nfl.com/image/upload/fl_attachment/league/tqivdkzt9mu6wdgsh1ku.pdf . The copy read: `work\rulebooks\nfl_rules_2026.pdf`, 3,844,147 bytes, SHA-256 144CEC5BFFD2725BB703A26523F5CCF0B16C59C2FE5C13F6E671F4BDDAA87C55.
- The NAIA and junior-college documents of section 1.2, each with its address, date and SHA-256.

### 1.2 Method

- Conversion. `pdftotext` (poppler, `/ucrt64/bin/pdftotext`) turned each book into text in `work\c11\` (`ncaa_2026.txt`, `nfl_2026.txt`). The NCAA text was split into one file per rule by PDF page number, with a `=== PDF page N ===` line at every page, so every finding carries its page (FR-n of the book is PDF page n + 3, FO-n is n + 156, FI-n is n + 163). Tables were read again in raw order (`pdftotext -raw`): the 2026 change lists (PDF pages 9 and 10) and Appendix G, the summary of penalties. In layout mode those tables shift their columns by a line; read raw, every rule address pairs with its own text.
- Reading. Five research helpers (Tier 2, one per group of rules: 1 to 3, 4 to 6, 7 and 8, 9 and 10, 11 and 12 with the appendixes) each read the text of their rules whole, with the NFL text beside it, and wrote every claim with its rule address and PDF page. The session's lead checked the claims that change a CR item, every claim a helper marked as a contradiction or an address error, and a sample of the rest, against the book's own text (each part's header lists them). A helper's summary is not evidence: every line of parts 2 to 8 has its address, so the rules audit (C3.9) can check the rest.
- Corrections by the lead. The helpers had three things wrong, all fixed in the parts: three of them read the change lists in layout mode and called correct addresses wrong (they pair exactly in raw order); one called A.R. 2-16-11-IV inconsistent (it is consistent once 2-27-1 says which team is Team A on a fair-catch kick's down); one left CR-07 open (the NCAA's release of 2025 settles it).
- Copyright. The parts hold numbers, rule addresses and the rules in plain words; quotations are a few words at most. The books and their full text stay in `work\`.
- Tags: SRC-OFFICIAL (read in the book or an official document of the body), SRC-SECONDARY (another site), INFERRED (concluded from the text, or from its silence after a whole-text search), UNVERIFIED (not found or not readable), CODE-OBSERVED (read in the inherited engine).

### 1.3 One book for every level (Q-1003)

- FBS, FCS, Division II and Division III: one book. Its title page names both rules bodies, the Division I Football Rules Subcommittee and the Divisions II and III Football Rules Committee, which approved this one edition together (FR-4 and FR-5, PDF pages 7 and 8). The few differences by division are written where they occur (the 2026 example: the helmet radio of 1-4-11-b is now allowed in every division). SRC-OFFICIAL.
- The NAIA plays by the 2026 NCAA book in every game, with two exceptions, both about how coaches talk to players: no coach-to-player radio in the helmet (an exception to 1-4-11-b), and wrist devices without sound allowed for play calls (an exception to 1-4-6-f and 1-4-11-b). Sources: "NAIA Men's Football Rule Modifications", updated 2026-07-22, https://www.naia.org/wp-content/uploads/2026/07/M-Football-NAIA-Rule-Modifications.pdf (SHA-256 95345FF94F23332102FC5A9D52C41503D458488A8B7D79203E60026DF1BDD7EE), and the 2026-27 NAIA Football Coaches Manual, "Playing Rules", https://www.naia.org/wp-content/uploads/2026/09/2026-27-NAIA-Football-Coaches-Manual.pdf (SHA-256 FDFE0D832DCD4B2853ECA8E58A80686114571139E2401C8D17786C3141E26D23); both read 2026-12-10. SRC-OFFICIAL. Neither exception changes a play. The same manual says the NAIA championship has 20 teams, seeds 1 to 12 with a first-round bye (for C1.2).
- The junior colleges of the NJCAA play by the NCAA rules with the exceptions written in their handbook (NJCAA Handbook 2026-27, Sport Codes, section 15 Football, General Rules B; updated 2026-12-07, https://ardor-prod-media.s3.us-east-2.amazonaws.com/files/404933495157163011/5b548275b09b44eb9d1ace527a1f5f9a-NJCAA-Handbook---Sport-Codes-12-7-26.pdf , SHA-256 C0236201B3DB610223CE27FA14785F96C2BEE8FDDEFE9744FB1E719845C33B5F, read 2026-12-10). SRC-OFFICIAL. The exceptions that touch a game: a 25-second clock in every game (equipment only); games on high school fields may use the wider high school goal posts (the game may ignore it); instant replay only in the national championship games (Divisions I and III) and the Division I semifinals, and by regions and conferences at their choice, so a junior college game has no booth by default (CR-69); a player who leaves the bench to join a fight is disqualified and suspended for the next two games, carried into the next season, and a second such disqualification ends his season (on top of 9-5-1). The rest is practice rules, the ball, jerseys, bowl eligibility (a .500 record, half the games against NJCAA members, at least nine games: for C1.2), the polls and the championship (for C1.2).
- The California community colleges (the CCCAA, about 65 football programs) are not NJCAA members and have their own constitution (its Bylaw 4 is "Playing Rules"). Its pages refused automated reading on 2026-12-10 (HTTP 403, in the built-in browser too), so their rules are UNVERIFIED. It matters only in phase CP12 (session C12.4, the junior colleges), which reads Bylaw 4. Default until then: the NCAA book, as every other association found.

### 1.4 The 2026 changes (the book's lists, PDF pages 9 and 10, and [N26C]; SRC-OFFICIAL)

The book marks changed text with shading that the text copy loses, so its two lists are the certain record. The major changes, in plain words, with what each means for the game:

- 1-4-11-b: the helmet radio from a coach to one player (the green dot) is allowed in every division. Words only (CR-70).
- 2-8-1: an "awarded fair catch" is defined: after kick-catch interference against a receiver who gave a valid signal, the receivers may take the ball as if he had caught it. It opens the fair-catch kick after interference (CR-44, CR-35).
- 2-16-10: guidelines for the scrimmage-kick formation (CR-60).
- 2-16-11: the fair-catch kick, new (CR-35).
- 3-2-3-a-4: a period is extended for a fair-catch kick when the fair catch comes as time runs out (CR-22).
- 3-2-4-c-12: after the Two-Minute Timeout a booth review freezes the play clock, which restarts at the ready signal when the ruling stands, at 10 seconds at least (CR-18).
- 3-2-4-c-15: the play clock is 25 seconds for a fair-catch kick.
- 3-3-2-f: the game clock starts when a fair-catch kick is kicked.
- 6-5-1-e: how a team chooses the fair-catch kick ([N26C] gives its whole procedure: from the spot of the catch or the succeeding spot, a place kick with a holder and no tee or a drop kick, the kickoff's formation rules, an untimed down at the end of a half, a miss is a missed field goal).
- 7-1-4-a: the numbering exception of the scrimmage-kick formation redefined: the snapper and two linemen on each side of him, in or touching the tackle box, may wear numbers outside 50 to 79 and are ineligible by position; they must be clearly on the line and the backs clearly in the backfield (CR-60).
- 7-3-8-b: offensive pass interference is 10 yards (it was 15; CR-50).
- 9-1-3 and 9-1-4, penalties (an experimental rule for 2026): a targeting foul disqualifies for the rest of the game only, with no carry-over for second-half fouls; a second in a season adds the first half of the next game, a third or later a one-game suspension; a conference may ask for a video review of a second or later foul (CR-56).
- 9-2-1-a: the unsportsmanlike conduct rule rewritten; the list of automatic fouls is shorter (CR-105).
- 12-5-1-b: two coach's challenges a game, a third when either of the first two succeeds (CR-67).

The editorial list (PDF page 10) moves text and fixes wording; the items that touch play: 1-4-11-b (the radio during free kicks made clear), 3-2-4-b-3 (the referee's mechanic to reset the play clock), 3-5-2-e (the penalty for Team A substitution fouls made clear, CR-73), 7-1-1-c (a fair-catch kick from a side zone: its lateral starting position), 12-1-3 (the standard for reversing a ruling moved there from 12-7), 12-3-2-f (where the ball was against the goal line when intentional grounding is ruled is reviewable), 12-3-4-h (a grounded kick crossing the sideline is reviewable), 12-3-6-i (fouls after a reversal). The 2026 book also moved game administration (fields, uniforms, the radio's details) into a new conference document, the Football Conference Administrative Guidelines; none of it changes a play.

Recent changes not in the 2026 lists but in the 2026 text (from 2025, [N25C]): the feigned-injury timeout (CR-63), one timeout in all from the third extra period (CR-07), the clock reset for 12 defenders after the Two-Minute Timeout (CR-62), the "T" signal on a kickoff that gives up the return (CR-43), the referee's words "upheld" and "overturned" (CR-72).

## 2. The verdict on every CR item of college-02

77 items: 42 CONFIRMED, 33 PARTLY (two of them with a sentence that is wrong), 1 CORRECTED, 1 a design item. PARTLY means the item is right as far as it goes and the part named adds or fixes a detail. Every verdict is SRC-OFFICIAL unless it says otherwise.

- CR-01 CONFIRMED (part 2; 3-1-3, 3-3-2-b). The only "tie" left in the book is a suspended game that cannot be resumed (CR-82).
- CR-02 PARTLY (part 2; 3-1-3-b, c). The visiting captain calls the toss; the winner may not defer; the two choices are a pair (offense or defense, or the end), the other team takes the one left; the loser of the toss chooses first in the even-numbered extra periods. Who chooses first in the odd periods from the third on is not written: INFERRED, the winner of the toss.
- CR-03 PARTLY (part 2; 3-1-3-d, e; 2-24-2). The book's word is "possession series": a team keeps the ball, first downs included, until it scores or fails to make a first down. The ball is on or between the hash marks on the 25, midway unless the offense chooses another spot before the ready signal; after it only following a charged timeout (or a Team A foul or offsetting fouls).
- CR-04 CONFIRMED (part 2; 3-1-3-e, f; A.R. 3-1-3-I to IX). A blocked field goal that stays behind the line and is recovered by Team A is no change of possession; a score by Team B other than on the try ends the game; a defensive safety falls under the same words (INFERRED).
- CR-05 CONFIRMED (part 2; 3-1-3-f). A one-point kick from the second extra period is not illegal; it scores nothing.
- CR-06 CONFIRMED (part 2; 3-1-3-e, 8-3-2-a to c). The snap is midway on the 3, or on or between the hash marks on or behind the 3 at the offense's choice. That a defensive return of such a try scores two is INFERRED (A.R. 3-1-3-X shows it in the second period).
- CR-07 CONFIRMED (part 2; 3-1-3-h and [N25C]). One timeout in the first extra period, one in the second, then ONE IN ALL from the third extra period to the end; the release of 2025-04-16 says so and says that before it was one each period. Unused timeouts are never carried.
- CR-08 PARTLY (part 2; 3-2-4-c-11, 3-1-3-h). The play clock is 25 at the start of each team's possession series. Media timeouts only after the first and second extra periods; the two-minute break after the second applies only when there is no media timeout. No break length is written for the other gaps.
- CR-09 PARTLY (part 2; 3-1-3-g; A.R. 3-1-3-XI to XIV). After a change of possession in an extra period penalties are declined by rule except flagrant personal fouls, unsportsmanlike fouls, dead-ball personal fouls and live-ball fouls treated as dead-ball fouls, which go to the next possession (Team B then starts at the 40, 15 yards back); the fouling team's score is cancelled; fouls by both teams cancel when Team B had not fouled before the change. Fouls before the change keep the ordinary rules.
- CR-10 CONFIRMED (parts 2 and 8; 12-5-1-b). The NFL allows no coach's challenge in overtime (NFL 16-1-5-d).
- CR-11 CONFIRMED (part 2; 3-2-1).
- CR-12 CONFIRMED (part 2; 3-3-5). The book never says "two-minute warning" (whole-text search).
- CR-13 PARTLY (part 2; 3-3-2-d-3, e-1, e-7). Right for Team A's first down after the Two-Minute Timeout. Missing: a possible first-down measurement stops the clock at any time (it restarts on the signal), and a first down awarded to Team B stops it at any time (it restarts on the snap).
- CR-14 CONFIRMED (part 2; 3-3-2-d-2, e-2, e-3). After the Two-Minute Timeout a Team A fumble or backward pass out of bounds also restarts on the snap; a forward fumble out of bounds always restarts on the signal.
- CR-15 PARTLY (part 2; 3-3-2-d). The list has twelve cases; "a change of possession" is in fact "Team B is awarded a first down and will snap next"; add a ball that becomes illegal, the end of a period, a return kick, a scrimmage kick beyond the neutral zone, delay by Team A in a kick formation.
- CR-16 PARTLY (part 2; 3-3-2-a, c; A.R. 3-3-2-VII). Add the receivers' touch in the end zone followed by a run across the goal line, and the onside kick cases where no time runs.
- CR-17 CORRECTED (part 2; 3-2-4-b, c; checked by the lead). The 25-second list (fifteen cases) has a first down to Team B "other than after a free kick", a kick down "other than a free kick", and a score "other than a touchdown": so after a kickoff return the play clock is 40, not the NFL's 25, and after a touchdown the try follows on the ready signal. After a 10-second runoff the play clock is 25 (penalty administration), not the NFL's 30. A 40-second count that drops under 25 before the ball is ready is reset to 25.
- CR-18 CONFIRMED (parts 2 and 8; 3-2-4-c-12). Only when the booth stops the game after the Two-Minute Timeout and the ruling stands; after a coach's challenge, or a reversal, the play clock is 25 (the reversal case INFERRED).
- CR-19 PARTLY (part 2; 3-3-4-a, 3-3-1-b; A.R. 3-3-1-V, VI). "Not acknowledged, no penalty" is right; a dead-ball foul does not start a new dead-ball period. The NFL side was wrong: a second timeout granted in one dead-ball period is 5 yards (NFL 4-5-1); 15 yards only for an attempt to freeze a kicker (NFL 12-3-1-v).
- CR-20 PARTLY (parts 2, 7 and 8; 3-4-4, 3-3-6-f, 3-3-10-b, 12-3-6-c). Only after the Two-Minute Timeout of the second or fourth quarter. The foul runoff: either team's foul that stops a running clock before a change of possession, at the offended team's option, declined with the yards, none with offsetting fouls or a foul that does not stop the clock at once, avoidable by a timeout of the team that would lose the time. Also after an injury or a lost helmet that is the only reason for the stop (none when both teams have one; with a first down on the play only when 10 seconds or fewer remain). The replay runoff (12-3-6-c) is automatic and either team may avoid it with a timeout. A runoff of more than the time left ends the half. What the replay runoff does with under 10 seconds left is UNVERIFIED (the NFL ends the period).
- CR-21 PARTLY (part 2; 3-2-5, A.R. 3-2-5-I). A guideline, not a guarantee: with 3 seconds or more the offense may expect time for a spike and one more play, with 1 or 2 only one play.
- CR-22 PARTLY (parts 2 and 7; 3-2-3). In the second and fourth quarters a period is extended for an accepted live-ball foul by EITHER team (the offense's too; when the offense's penalty carries loss of down the offended team may refuse the extension), offsetting fouls, an inadvertent whistle, and a fair-catch kick; untimed downs repeat until one is clean; a touchdown on the last play gives the try. At the end of the first and third quarters nothing is extended and the penalty is carried into the next quarter. The NFL extends only for a defensive foul at the offense's choice, with listed exceptions.
- CR-23 CONFIRMED (parts 2 and 7; 3-4-3-b). The referee may also start the clock on the snap against a team that stalls (3-4-3-a).
- CR-24 CONFIRMED (parts 2 and 5; 2-4-3). Add: an airborne receiver carried out of bounds by an opponent is incomplete (A.R. 2-4-3-III); the NFL grants the catch. Whether a hand alone counts as "any part of the body": the two helpers read it differently; the lead's reading is that it counts, because 2-27-15-a uses the same words for going out of bounds, where a hand does count (INFERRED; no ruling).
- CR-25 PARTLY (part 4; 4-1-3-b). Right that no contact is needed. The exception covers any player who simulated a kick or held the ball for a place kick, not only the holder. The NFL side: the NFL also has a down without contact when the runner gives himself up (NFL 7-2-1-d); the difference is the runner who slips untouched.
- CR-26 PARTLY (parts 2 and 4; 4-1-3-o, q, r; 3-3-10). Add: no sit-out when the helmet came off because of the opponent's foul; the NFL has the same dead-ball causes, so only the sit-out and its clock rules are college's.
- CR-27 CONFIRMED (part 5; 8-3-2, A.R. 8-5-1). Add the NFL's scope (either team, after the two-minute warning) and the college ruling where the safety rule wins over the fourth-down fumble rule.
- CR-28 CONFIRMED (part 5). Impetus decides touchback or safety in both books.
- CR-29 PARTLY (part 5; 8-5-1-a). The college exception covers possession gained only between the 5-yard line and the goal line; the NFL's has no such zone (the NFL side now read).
- CR-30 CONFIRMED (part 5). A try that ends in a touchback scores nothing in both books.
- CR-31 CONFIRMED (part 5; 8-3-2-c). The "about a 20-yard kick" is arithmetic: the 3, the 10 yards of the end zone (the posts stand in the plane of the end line, 1-2-5) and a holder about 7 yards back (INFERRED).
- CR-32 CONFIRMED (part 5; 8-3-2-a). Add the book's option to skip a try that cannot change the result.
- CR-33 CONFIRMED (part 5; 8-4-2-b). Add: college measures "inside the 20" from the snap spot, the NFL from the kick spot.
- CR-34 CONFIRMED (part 5). The free-kick touchback at the 25 also follows a safety's free kick.
- CR-35 PARTLY (parts 4, 5 and 1.4; 2-16-11, 6-5-1-e). Right. Add the whole procedure of section 1.4 and part 4: the head coach chooses before the ready signal and cannot change it; from a side zone the ball goes to the nearer hash mark; the kickoff's formation rules; the defense 10 yards off; the play clock 25, the game clock from the kick. A.R. 2-16-11-IV agrees with 8-4-2-b once 2-27-1 names the kicking team Team A (settled by the lead). The NFL has its own fair-catch kick and the inherited engine has it (Q-1007): a change, not a new feature.
- CR-36 PARTLY (part 4; 6-1-2, 6-1-1). The receivers' line is 10 yards beyond the kickers' line; the kicker is on or between the hash marks; a tee lifts the ball one inch at most.
- CR-37 CONFIRMED (part 4; 6-1-7). A kickoff that lands in the field and bounces into the end zone untouched is also dead there (INFERRED from the wording).
- CR-38 CONFIRMED (part 4; 6-5-1-a, 6-5-3-a).
- CR-39 CONFIRMED (part 4; 6-2-1): 5 yards and a re-kick, 5 yards from the out-of-bounds spot, or the receivers' ball 30 yards beyond the kickers' line; none when a receiver touched it first.
- CR-40 CONFIRMED (part 4; 6-1-3, 6-1-6, 6-1-12, 6-4-1-f). No onside declaration: INFERRED from the book's silence.
- CR-41 PARTLY, one sentence WRONG (part 4; 6-3-6-a, A.R. 6-3-1-I; checked by the lead). When a receiver touched the punt first, a kicking-team recovery beyond the line is the kicking team's ball (first down, dead, no advance); the NFL lets it advance. Only an illegal touch makes it the receivers' ball.
- CR-42 CONFIRMED, INFERRED (part 4; Q-1004 (a)). Nothing limits who covers a punt before the kick; the NFL lets only the end men go before the kick (NFL 9-1-2, checked by the lead).
- CR-43 PARTLY (parts 2 and 4; 2-8-2, 2-8-3, 6-5-2, 6-5-3). The two-step rule follows an invalid signal too; an invalid signal is no foul in college; a "T" signal by a kickoff returner gives up the return and the ball is dead (2025).
- CR-44 PARTLY (part 4; 6-4-1, 2-8-1-d). Add the receivers' first down, the enforcement on a free kick, the touchback when behind the goal line, the choice of spot for a personal foul, and the awarded fair catch that opens the fair-catch kick.
- CR-45 PARTLY (part 4; 6-3-1, 2-16-7-b). A block within 3 yards beyond the line counts as behind it; "crossed" means the ball touched something beyond the line; a kick that crossed, was touched by a receiver and came back behind the line is dead when the kicking team recovers it.
- CR-46 PARTLY (parts 4 and 7; 9-1-16, 9-1-11). Leaping is a foul on field goals and tries, and on punts only by a man inside the tackle box; the kicker's protection ends when he has had time to regain his balance, leaves the tackle box with the ball, or is more than 5 yards behind his spot.
- CR-47 PARTLY (part 2; 1-2-1-j, 2-12-7, 1-2-5). The hash marks are 60 feet from each sideline (SRC-OFFICIAL); 40 feet apart only if the field is 160 feet wide, which the text gives only in a diagram (INFERRED). The angle numbers measure the wrong thing (section 5).
- CR-48 PARTLY (part 4; 6-1-10). The receivers' foul only, on a free-kick down after the kick; exceptions: an obvious onside formation, a touchback, a kick out of bounds, a fair catch; 15 yards from the spot of the foul or where the dead ball belongs to the receivers.
- CR-49 PARTLY (part 5; 7-3-8-c). The goal-line spot has three cases: a snap on or inside the 17 and outside the 2 with the foul on or inside the 2 puts the ball at the 2; no enforcement from outside the 2 may put it inside; a previous spot on or inside the 2 gives half the distance. The NFL's goal-line spot is the 1. Add "catchable".
- CR-50 CONFIRMED (part 5; 7-3-8-b). The NFL's penalty is also 10 yards, so since 2026 there is no difference.
- CR-51 CONFIRMED (parts 5 and 7; 9-3-4). College folds the NFL's illegal use of hands by the defense into the same 10-yard foul with a first down.
- CR-52 PARTLY (part 5; 9-3-4-e, 7-3-9-k). Contact is legal until the receiver is level with the defender (SRC-OFFICIAL, not INFERRED), with no 5-yard zone; continuous contact is defensive holding, 10 and a first down; disregarding the ball is a 15-yard personal foul. That there is no separate illegal contact foul stays INFERRED (whole-text search, Appendix G).
- CR-53 CONFIRMED (part 5; 7-3-10). Measured from the neutral zone; 5 yards in both books.
- CR-54 CONFIRMED (part 5; 7-3-4). College excuses any contact by an opponent with an immediate return; the NFL only a foul.
- CR-55 CONFIRMED (part 5; 7-3-2). The NFL's penalty is the lesser of the two spots; the college rule has no pressure condition.
- CR-56 CONFIRMED with corrections (parts 7 and 8; 9-1-3, 9-1-4, 12-3-5). The yards go with an overturned disqualification only when the player made no other personal foul with it; a first-half disqualification without a booth may be reviewed at halftime; the 2026 rule is experimental; only upheld fouls count (INFERRED that overturned ones do not).
- CR-57 CONFIRMED (part 7; 9-2-6-a). Any two unsportsmanlike fouls by one player, coach or squad member; team fouls do not count. The NFL counts only listed kinds (NFL 12-4-1).
- CR-58 CONFIRMED (part 7; 9-2-5). Physical interference with an official is 15 yards at once; the count is a team's (INFERRED).
- CR-59 PARTLY, one item WRONG (part 7; checked by the lead). Hurdling is a foul by anyone but the ball carrier (9-1-13); the NFL 2026 book has no hurdling foul. Helping the runner is 5 yards in college and 10 in the NFL (9-3-2; NFL 12-1-4). The horse collar applies inside the tackle box too; the NFL excepts a runner in the pocket. A chop block is any two players. A block in the back is a foul by either team.
- CR-60 PARTLY (parts 2 and 5; 1-1-1-b-2, 7-1-4-a, 7-3-3-c). Every lineman on an end and every back not numbered 50 to 79 is eligible, so 90 to 99 are eligible (the NFL: 0 to 49 and 80 to 89; checked by the lead). The numbering rule is SRC-OFFICIAL; that there is no way to report as eligible is INFERRED (whole-text search for "report": only a changed number is reported, 1-4-2-d). The 2026 punt exception: section 1.4.
- CR-61 CONFIRMED (part 5; 7-1-5-a-5).
- CR-62 CONFIRMED (part 2; 3-5-3). Add the clock reset after the Two-Minute Timeout when 12 or more defenders take part in a down, at the offense's option, without taking the yards.
- CR-63 CONFIRMED (part 2; 3-3-6-a-1). No charge when the timing is in doubt without replay, or when concussion signs are seen. College has no exemption from the one-down sit-out (the NFL exempts a timeout, an opponent's foul, the end of the period).
- CR-64 PARTLY (part 7; 9-5-1, 9-5-2). Fighting is 15 yards with ejection; in the second half, and by coaches or substitutes, the first half of the next game too; a fight in a season's last game carries into the next season; a second fighting ejection in a season ends the season.
- CR-65 PARTLY (part 7; 10-2-6, 10-2-5-b). Every distance penalty is halved, except defensive pass interference on a scrimmage down and on a try snapped from outside the 3; on a try from the 3 or inside it IS halved, and declined when the try is good.
- CR-66 CONFIRMED (part 8; 12-5-1-a, 12-1-3). The standard is clear and obvious video evidence.
- CR-67 CONFIRMED (part 8; 12-5-1-b). A coach with no timeout may not challenge (no penalty, unlike the NFL's 15 yards); challenging a play that is not reviewable costs the timeout.
- CR-68 PARTLY (part 8; 12-3-6-d; checked by the lead). Any quarter, not only the fourth; in either half at least 3 seconds must have been left unless Team A has a timeout; the 8-point margin is a fourth-quarter test only.
- CR-69 CONFIRMED (part 8; 12-2-1). Junior colleges: section 1.3.
- CR-70 PARTLY (part 2; 1-4-11-b, A.R. 1-4-11-IV, V). One green-dot player on the field; the radio is cut at 15 seconds of the play clock or the snap; on free kicks and fair-catch kicks there is no limit and it is off from the ready signal to the end of the down. That it began in 2024 is not in the book (UNVERIFIED).
- CR-71 PARTLY (part 2; 1-4-2, 9-2-2-d, e). Numbers 0 to 99, never 00 or 07; at most two squad members per number, never two of the same position; the roster file must allow two men per number.
- CR-72 CONFIRMED (parts 2 and 8). Add: "extra period", "possession series", "scrimmage line", "Replay Official", the referee's "upheld" and "overturned" (never "confirmed" or "stands"), and "disqualified" against "ejected" (CR-84).
- CR-73 CONFIRMED (part 2; 3-5-2-e). A quick snap against a substitution is shut down: 5 yards on the offense, the down is not replayed (the NFL replays it with a warning, before its two-minute warning only).
- CR-74 PARTLY (part 2; 3-3-4). The college text matches the NFL's: a timeout is granted while the ball is dead, and neither book says what happens to a request made while it is live. Rule 0.42 (T kept during a live play, called when it ends) is a decision of this game, not a rule of either book.
- CR-75 CONFIRMED, the spot now SRC-OFFICIAL (part 7, section 4 Q-1009).
- CR-76 CONFIRMED (part 2; 3-2-2-a, A.R. 3-2-2-I). The agreement is of both head coaches and the referee; "12 minutes" is each of the two quarters in the book's example.
- CR-77 A design item (the wide side and the short side), no rule to check; the hash marks it rests on are SRC-OFFICIAL (CR-47).

## 3. New differences the reading found (CR-78 to CR-111)

Each is SRC-OFFICIAL for the college side unless it says otherwise; the NFL side is the helper's reading in the part named unless "checked by the lead" says so. college-02 section 14 lists them by number; the build sessions use this list.

Rules 1 to 3 (parts 2 and 3):

- CR-78 Substitution: a substitute stays in for one down and a replaced player stays out for one down, except between periods, after a score or in a charged timeout; a departing player has three seconds to leave (3-5-2-c, d; dead-ball, 5 yards from the succeeding spot).
- CR-79 Illegal or missing equipment: the player leaves for at least one down unless his team takes a charged timeout; a second violation after the timeouts are used is delay of game (1-4-8-b, 3-4-2-b-2).
- CR-80 Timeouts last one minute plus 5 seconds of notice and the 25-second play clock, or 30 seconds when the head coach asks (3-3-8); the referee tells the coach when the third of a half is charged (3-3-9-a). Words and pace.
- CR-81 A player in the air who catches a muffed or blocked kick and lands out of bounds: the receivers' ball where it crossed the sideline (A.R. 2-4-3-I, II).
- CR-82 A game suspended after four periods that cannot resume stands at the score of the last completed period (3-3-3-d).
- CR-83 The clocks show whole seconds only (3-2-4-a): the crew never says tenths.
- CR-84 Disqualified and ejected are two states: a disqualified player stays in the team area, an ejected player leaves the enclosure; a disqualified player who then fouls is ejected (2-27-12, A.R. 2-27-12-III).
- CR-85 The definitions the foul model uses: the tackle box (2-34), the restricted lineman (2-27-4-c), the blocking zone (2-3-6), the defenseless players with "when in question, defenseless" (2-27-14), below the waist (2-3-2).
- CR-86 A pass in doubt thrown in or behind the neutral zone is forward (2-19-2-a); the NFL calls a pass parallel to the line backward (NFL 3-12-2).

Rules 4 to 6 (part 4):

- CR-87 The pylon is out of bounds (4-2-1-c, 4-2-3-b); in the NFL it is in the end zone (checked by the lead). The goal line's plane reaches beyond the pylon only for a runner who touches the ground in the end zone or the pylon (8-2-1-a, part 6).
- CR-88 An airborne receiver held so he cannot come down at once: the ball is dead (4-1-3-p); driven back, his progress is where he gained possession (5-1-3-a exception 2).
- CR-89 The kicker of a free kick may not be blocked until he is 5 yards beyond the restraining line or the kick touches something: 15 yards (6-1-9). The NFL has only running into the free kicker, 5 yards.
- CR-90 A kicking-team player who goes out of bounds during a kick may not come back in that down (6-1-11, 6-3-12).
- CR-91 The scrimmage kick's own fouls: Team B's alignment over the snapper (6-3-14); a kicking-team foul on a kick that crosses the line gives Team B the choice of spot (6-3-13); a kick from beyond the neutral zone is 5 yards and loss of down, a return kick 5 yards from the spot (6-3-10-b, c); no device may mark the spot (6-3-10-d).
- CR-92 Fouls between series: a dead-ball foul before the ball is ready is enforced before the new line to gain is set (first and 10), one after the ready signal after it (first and 15, or 25) (5-2-7); a scrimmage down after a foul on a free kick is first and 10 (5-2-1).
- CR-93 The nine-yard marks: the free-kick team must have been between them after the ready signal (6-1-2-c-5); the offense's substitutes and last down's players must be between them (7-1-3-b).

Rules 7 and 8 (parts 5 and 6):

- CR-94 Motion and shifts: only a back may be in motion, and not toward the opponent's goal line (7-1-4-b; checked by the lead); every Team A player stationary for one full second after a huddle or a shift (7-1-2-a); an illegal shift is a live-ball foul at the snap, a false start a dead-ball foul before it (7-1-2, 7-1-4-c).
- CR-95 The false-start and offensive-encroachment lists (7-1-2-b, 7-1-3-c) and the defense's offside list (7-1-5-a, 2-18-2).
- CR-96 Handing the ball forward only between backs behind the line, or to a lineman who has turned and is two yards behind it (7-1-6); no planned loose ball near the snapper (7-1-7); no hand-to-hand snap to a lineman (7-2-3).
- CR-97 A backward pass thrown out of bounds to save time is a foul (7-2-1) and a runoff case (3-4-4).
- CR-98 A forfeited game is 1 to 0, or the score if the offended team was ahead (8-1-2); the NFL's is 2 to 0.
- CR-99 Fouls on the try: after a Team B foul on a good try, Team A may repeat the try after enforcement or take the yards on the kickoff (8-3-3-b); after a change of possession on a try the penalties are declined by rule and the try is over (8-3-4).

Rules 9 and 10 (part 7):

- CR-100 No 5-against-15 rule: live-ball fouls by both teams offset whatever their size and the down is repeated (10-1-4; checked by the lead); the NFL enforces the larger foul (NFL 14-5-1).
- CR-101 A defensive foul on a touchdown play never cancels the touchdown: the yards go to the try, the kickoff or the next series in overtime at the scoring team's choice (10-2-5-a); the same for a dead-ball foul after the touchdown (10-2-5-c).
- CR-102 Fouls by both teams with a change of possession: the team that last gained the ball with clean hands may keep it (10-1-4 exception); live-ball and dead-ball fouls never offset each other (10-1-6-a).
- CR-103 Batting a backward pass forward, or batting the ball in a player's possession: 10 yards, no loss of down (9-4-2, 9-4-3).
- CR-104 Postscrimmage kick enforcement: Team B's fouls during a kick that crosses the neutral zone are enforced from the postscrimmage kick spot (10-2-3).
- CR-105 The 2026 automatic unsportsmanlike list (9-2-1-a, [N26C]): gun gestures, the throat slash or nose wipe, removing the helmet after the ball is dead, dead-ball pushing or striking, pulling a man off a pile. Words for the crew.
- CR-106 Unfair acts: the referee may do what is fair, including awarding a score (9-2-3); a team that repeats half-distance fouls is an example.

Rules 11 and 12 (part 8):

- CR-107 A coach may challenge after the Two-Minute Timeout and in overtime (12-5-1-b; A.R. 3-3-4-III); in the NFL only the booth starts reviews then.
- CR-108 Fouls after the reversal point: 5- and 10-yard fouls are not enforced, personal and unsportsmanlike fouls are (12-3-6-i, j; checked by the lead).
- CR-109 The booth may create a foul with no flag only from a listed set (12-3-8; checked by the lead).
- CR-110 The down may be corrected at any time in the series, or before the next snap after it (12-3-6-f).
- CR-111 What is reviewable differs: a field goal or try only when ruled over or under the bar, or inside or outside the uprights below their tops (12-3-1-b); a passer ruled down before he threw (12-3-3-d-3); a spot only against the line to gain or the goal line (12-3-3-e).

Not built (no play effect): officials' count and jurisdiction (rule 11), equipment and cleats (rule 1 and 9-2-2-f), the collaborative replay official (Part II), tobacco.

## 4. The questions this session settles

- Q-1003 (do the NAIA and the junior colleges use the NCAA book?): settled, section 1.3. FBS, FCS, Divisions II and III and the NAIA: the NCAA book (the NAIA with two coach-communication exceptions). The NJCAA: the NCAA rules with its exceptions, most important no replay outside a few championship games. The CCCAA: UNVERIFIED until C12.4.
- Q-1004 (the INFERRED items of college-02):
  - (a) Punt coverage: no restriction before the kick in college (rules 6, 7 and 9 read whole; INFERRED from silence); the NFL lets only the end men go downfield before the kick (NFL 9-1-2; checked by the lead).
  - (b) Reporting as eligible: there is no procedure; eligibility is by number and position (7-3-3-c, SRC-OFFICIAL); the only report is of a changed number (1-4-2-d, 15 yards if not reported). The absence is INFERRED from a whole-text search.
  - (c) Illegal contact: no such foul (INFERRED from a whole-text search and Appendix G); contact is legal until the receiver is level with the defender (9-3-4-e, SRC-OFFICIAL); continuous contact after that is defensive holding, 10 yards and a first down.
- Q-1007 (what the inherited engine does today; CODE-OBSERVED in `game\src\cfb`, 2026-12-10):
  - The momentum exception: no rule. A turnover that ends in the new offense's own end zone is always a touchback at its 20 (`extras\offense_flow.py`, `turnover_return`). Right for the plain case and for the momentum cases; wrong only where a defender caught the ball in the field outside the zone and then ran back into his end zone and was downed (a safety in both books). New for college: the exception with its 5-yard zone (CR-29) and the safety outside it.
  - The fair-catch kick: built for the NFL (`extras\kick_flow.py`, `extras\plays\model.py`): offered only to the player after his own fair catch of a punt late in a half, kicked from the spot with no snap and no block, an untimed down when the punt used the last second; the computer never tries one. For college it is a CHANGE to the 2026 rule of section 1.4 (free kicks too, the head coach's choice before the ready signal, the kickoff formation, the side-zone hash).
  - Blocked kicks: the same simplification under both rule sets (the kicking team never recovers and advances a blocked kick; the receivers advance a blocked punt only in the end zone). Both books let either team advance a kick that did not cross the line (CR-45), so this is not a college difference; the college build may keep it.
- Q-1009 (the spot of a runner's live-ball unsportsmanlike foul before the goal line, CR-75): settled, SRC-OFFICIAL. The 9-2-1 penalty names no spot, so the Three-and-One Principle sends it to the spot of the foul (10-2-1-a, 10-2-2-c), the foul is behind the end of the run, and the touchdown does not count; the book's rulings say so (A.R. 9-2-1-II: a receiver who high-steps from the 10 into the end zone, the foul enforced at the 10 and the down repeated, PDF page 240; the ruling on PDF page 241: a runner who taunts along the 2 and then scores, no score, 15 yards from the 2). A teammate's live-ball taunt away from the ball: the same from that spot. A defensive live-ball unsportsmanlike foul on the scoring play: the touchdown counts and the 15 yards go to the try, the kickoff or the next series in overtime (10-2-5-a-1). A dead-ball foul after the touchdown: the touchdown counts, the offended team chooses where the yards go (10-2-5-c). Taunts count toward the two fouls that eject a player (9-2-6-a).
- CR-07 (overtime timeouts from the third extra period): settled, one in all ([N25C], SRC-OFFICIAL).

## 5. CR-47: the hash marks and a field goal's difficulty (computed)

The plan's "about 12.5 degrees against 5.9 at 30 yards" is the angle between the line to the middle of the goal and the line straight down the field: right as arithmetic (a college hash 20 feet from the middle if the hash marks are 40 feet apart, an NFL hash 9 feet 3 inches), but not what makes a kick harder. What a kicker must hit is the opening between the uprights seen from the spot (18 feet 6 inches apart in both books), computed as the difference of two arctangents:

- From the middle of the field: 17.5 degrees at 20 yards from the posts, 11.7 at 30, 8.8 at 40, 7.1 at 50.
- From an NFL hash: 17.1, 11.6, 8.8, 7.0.
- From a college hash: 15.8, 11.2, 8.6, 6.9.

So a kick from a college hash has an opening about 8 percent narrower at 20 yards (a try kick, which college snaps at the 3), 4 percent at 30, 3 at 40 and 2 at 50 than from the middle. The effect is small and largest on short kicks. The distance is from the posts, which stand on the end line, 10 yards behind the goal line: a kick "from the 30-yard line" is 40 yards from them. C2.2 decides with Q-1005 whether to model it.

## 6. The foul table, `spec\college_fouls.tsv`

- What it is: every foul of the 2026 book, 134 rows, one per foul or per penalty statement that differs, in rule order, ids FL-001 to FL-134. Tab-separated, UTF-8, a header line, no quotes.
- Columns: `id`; `foul` (in plain words); `ncaa_rule` (rule-section-article and the penalty statement); `yards` (a number, 0 for none, or the book's words such as "half the distance"); `enforcement` (previous spot, succeeding spot, spot of the foul, the Three-and-One Principle of 10-2-2-c with its cases, the postscrimmage kick spot); `loss_of_down`; `auto_first_down` (yes, no, or yes for Team B's fouls only); `disqualification` (no, yes, or flagrant only); `ball` (live, dead, or either when the same foul can be both); `by` (Team A, Team B, either, or a non-player); `nfl_yards` and `nfl_rule` (the NFL's foul, empty when the helper did not compare it); `pdf_page`; `tag`; `notes`.
- How it was made: each research helper wrote the rows of its rules from the penalty statements; `work\c11\merge_fouls.py` merged them and checked them against Appendix G, the book's summary of penalties (155 penalty entries, read in raw order): every entry must be named by a row whose yards, loss of down, first down and disqualification agree with the Appendix's section. Result: every entry is named and agrees, except five, settled by the lead against the text:
  - "Holding or obstruction (loose ball)", Appendix G 9-3-7: the 2026 text has no article 9-3-7 (rule 9, section 3 ends at article 5); loose-ball holding is covered by the holding rows of 9-3-3 and 9-3-4. An address the Appendix kept from an older book.
  - "Rapid substitutions to the opponents' disadvantage", Appendix G 15 yards at 3-5-2: the text of 3-5-2 has no 15-yard penalty; the 15 yards are 9-2-2-b (substitution tactics to confuse, citing 3-5-2-e), row FL-113, which says so.
  - Half the distance (10-2-6): an enforcement rule, not a foul; in the `yards` column of the rows it touches.
  - The head coach's challenge (12-5-1): a charged timeout, not a foul.
  - The scrimmage-kick batting exception (6-3-11): a violation with no yards.
- The lead also checked rows against the text: all of rule 1's penalty statements, defensive and offensive pass interference, intentional grounding, the defense's holding and the illegal-use-of-hands rows, and the targeting rows. Every row is SRC-OFFICIAL with its page; the rules audit (C3.9) checks the rest row by row.
- Who uses it: C2.1 to C2.3 (the design of the penalty flow) and the build session that replaces `fouls_2026.py` (college-02 section 6).

## 7. Still not verified, and the session that settles each

Each has a default in D-1032 (question Q-1042) so no work waits for it.

- The CCCAA's playing rules (UNVERIFIED; C12.4 reads its Bylaw 4).
- The replay runoff with fewer than 10 seconds left (not in the book; UNVERIFIED; C2.2 decides a default, the NFL ends the period).
- Who chooses first in the odd extra periods from the third (INFERRED: the toss winner; C2.2 records it as a decision).
- The field's width, so the hash marks' 40 feet apart (INFERRED from a diagram the text lost; any later session that can render Appendix D's picture).
- A hand alone for a catch's one body part (INFERRED yes; no play of the engine depends on it).
- A defensive return of a try in the single-try periods scores two (INFERRED; C2.2).
- What offsetting fouls do at the end of the first or third quarter (not stated; C2.2 defaults to the carry-over of A.R. 3-2-3-IV).
- Whether a challenge "succeeds" when only the spot moves and the first down does not change (UNVERIFIED; part 8; C2.2 decides).
- Appendix F's signal pictures 11 to 14 (the text lost the pictures; their pairing INFERRED; part 8; only the crew's words use them).
- The green dot's first year (UNVERIFIED; words only).
- Overturned targeting fouls not counted toward the season's progression (INFERRED; supported by [N26C], which speaks of upheld fouls; D-1032).
- Every claim of parts 2 to 8 that the lead did not check is the helper's reading with its address: the rules audit (C3.9) reads each against the book.
