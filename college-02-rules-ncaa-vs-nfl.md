# college-02: college football rules against NFL rules (rule r5, r13)

Written 2026-11-13 in the planning session. This is the first research pass: the list of every playing-rule difference a session must turn into code. Session C1.1 (college-07) reads the rulebook itself, rule by rule, checks every line of this file, and writes the full research into `spec\COLLEGE_RULES_RESEARCH.md`. Until then, treat every item as "found once, to be confirmed".

C1.1 (2026-12-10) has checked every item against the 2026 book: the verdict on each, with its rule address, is in `spec\COLLEGE_RULES_RESEARCH.part01.md` section 2 (42 confirmed, 33 confirmed with details added, CR-17 corrected, CR-77 a design item), and the reading rule by rule is in parts 2 to 8 of that file. The items below are corrected in place where a sentence was wrong or a tag changed (marked "C1.1"); the details the research adds stay in the research file, which the build sessions read with this one. The new differences the reading found are CR-78 to CR-111 (section 14). Every foul of the book is in `spec\college_fouls.tsv`.

## Sources and tags

- [N26] 2026 NCAA Football Rules and Interpretations (May 2026), official: https://ncaaorg.s3.amazonaws.com/championships/sports/football/rules/PRMFB_RulesBook.pdf (linked from https://www.ncaa.org/championships/playing-rules/football-playing-rules/). A copy is in `C:\Users\joshk\OneDrive\dev\games\collegefootball\work\rulebooks\ncaa_football_rules_2026.pdf` (SHA-256 2A9E63B0...74A9DD5; working material, never committed).
- [N26C] 2026 NCAA Football Rules Changes (April 2026), official: https://ncaaorg.s3.amazonaws.com/championships/sports/football/rules/2026PRMFB_2026RuleChanges.pdf
- [N25C] NCAA.org, 2025 changes: http://www.ncaa.org/media-center-changes-to-injury-timeouts-approved-in-football/
- [NFL26] 2026 Official Playing Rules of the NFL, official: https://static.www.nfl.com/image/upload/fl_attachment/league/tqivdkzt9mu6wdgsh1ku.pdf . A copy is in `work\rulebooks\nfl_rules_2026.pdf` (SHA-256 144CEC5B...DAA87C55).
- Tags: SRC-OFFICIAL (read in the rulebook), SRC-SECONDARY (another site), UNVERIFIED, INFERRED (no rule text found, concluded from its absence). Unless an item says otherwise, it is SRC-OFFICIAL from [N26] against [NFL26]. NCAA numbers are rule-section-article.
- One book for every level: FBS, FCS, Division II and Division III play the same rules (the book's two rules bodies approved one edition). C1.1: the NAIA plays by the NCAA book with two coach-communication exceptions, and the NJCAA by the NCAA rules with its own exceptions, the main one replay only in a few championship games; the California community colleges are UNVERIFIED until C12.4 (research part 1, section 1.3).

Each item has an ID (CR = college rule). The build sessions of phase CP3 name the IDs they build, and the rules audit (C3.9) checks every ID against the book.

## 1. Overtime (replace `extras\overtime.py` whole)

- CR-01 No game clock in overtime. The same procedure in the regular season and the postseason. No ties: play goes on until there is a winner (3-1-3). NFL: a 10-minute period, a tie possible in the regular season.
- CR-02 Coin toss: the winner chooses offense, defense or the end; it cannot defer. The loser of the toss chooses first in the even-numbered periods.
- CR-03 A period is one series for each team, first and 10 at the opponent's 25. The offense may put the ball anywhere between the hash marks. First downs can be made; the series ends on a score or a failed down series.
- CR-04 The ball stays alive on a turnover: the defense can score, and a defensive score (other than on a try) ends the game. An offense that gets the ball back after a change of possession cannot make a first down.
- CR-05 From the second overtime, a team that scores a touchdown must go for two; a kicked try scores nothing (3-1-3-f).
- CR-06 From the third overtime, each team's "series" is one two-point try from the 3 (3-1-3-e). It is a try, so a defensive return scores 2.
- CR-07 Timeouts (2025 change, 3-1-3-h): one in the first overtime, one in the second, then one in total from the third to the end (C1.1: SRC-OFFICIAL, the NCAA's release of 2025-04-16 [N25C] says so; the book's sentence alone was ambiguous). None carry in from regulation or from one period to the next.
- CR-08 Play clock 25 seconds at the start of each series. A break after the first and the second overtime (a place for the commercial slot, rule 0.14).
- CR-09 Penalties after a change of possession are declined by rule, except flagrant, unsportsmanlike and dead-ball personal fouls (3-1-3-g).
- CR-10 A coach's challenge in overtime needs the period's timeout (12-5-1-b).

## 2. The game clock

- CR-11 Quarters are 15 minutes (same). Between quarters 1 and 2, and 3 and 4: 1 minute. Halftime 20 minutes (NFL 13). These matter only for the broadcast's breaks.
- CR-12 The Two-Minute Timeout in the second and fourth quarters (3-3-5): the same as the NFL's two-minute warning. The words change: the referee and the crew say "two-minute timeout".
- CR-13 First downs: the clock stops for an offensive first down ONLY after the Two-Minute Timeout of the second and fourth quarters, and starts again on the referee's signal (3-3-2-e-1). Before that it keeps running. C1.1: at any time a possible first-down measurement stops it (restart on the signal, 3-3-2-e-7), and a first down awarded to Team B stops it (restart on the snap, 3-3-2-d-3). NFL: never stops for a first down. This is the biggest clock difference: it adds plays at the end of each half.
- CR-14 Out of bounds: before the Two-Minute Timeout the clock starts again on the referee's signal; after it, on the snap (3-3-2-d-2, e-3). A fumble forward out of bounds always starts on the signal. NFL: on the snap only in the last 2 minutes of the first half and the last 5 of the second.
- CR-15 Clock starts on the snap after: an incomplete pass, a touchback, Team B awarded a first down and snapping next (C1.1: the book's case, not "a change of possession"), a charged timeout, a kick down, the Two-Minute Timeout, and the other cases of the list of twelve (3-3-2-d; research part 1).
- CR-16 Kickoffs: the clock starts when the ball is legally touched in the field of play (3-3-2-a). No clock on a try.
- CR-17 Play clock 40 and 25 (3-2-4). C1.1 CORRECTED: 25 after penalty administration, a charged timeout, the Two-Minute Timeout, a media timeout, an offensive injury or lost helmet, a measurement, a first down to Team B other than after a free kick, a kick down other than a free kick, a score other than a touchdown, the start of a period or of an extra period's possession series, a replay review (3-2-4-c-12, CR-18), other administrative stops, and a fair-catch kick (3-2-4-c). So after a kickoff return the play clock is 40 (the NFL's is 25), and after a 10-second runoff it is 25 (the NFL's is 30). 40 after a defensive injury or lost helmet, except after a charged timeout or the Two-Minute Timeout. A 40 count below 25 before the ball is ready is reset to 25.
- CR-18 2026: after the Two-Minute Timeout, when the booth stops play for a review and the ruling stands, the play clock resumes with at least 10 seconds (3-2-4-c-12).
- CR-19 Timeouts: three a half, none carried over (same). One charged timeout a team in one dead-ball period; a second request is ignored, not penalized (3-3-4, 3-3-1-b). The NFL penalizes a second timeout granted in one dead-ball period by 5 yards, and an attempt to freeze a kicker by 15 (NFL 4-5-1, 12-3-1-v; C1.1 corrected); college penalizes neither. The T key (rule 0.22) keeps working as built: a refused T is said in one sentence.
- CR-20 Ten-second runoff, only after the Two-Minute Timeout of the second and fourth quarters: for a foul by EITHER team that stops a running clock, at the offended team's choice, avoidable with a timeout (3-4-4); for an injury or a helmet coming off as the only reason for the stop (3-3-6-f, 3-3-10); for a replay reversal after which the clock would have run (12-3-6-c: automatic, and either team may avoid it with a timeout). NFL: runoffs against the offense only. C1.1: before a change of possession only; none with offsetting fouls or a foul that does not stop the clock at once; with a first down on the play an injury gives one only with 10 seconds or fewer left; a runoff larger than the time left ends the half; the play clock is then 25.
- CR-21 The spike: with 3 or more seconds on a clock that starts on the signal, a team may spike and run another play; with 1 or 2 seconds there is time for one play only (3-2-5).
- CR-22 Untimed downs: a period is extended only at the end of the second and fourth quarters (3-2-3-a), for an accepted live-ball foul by either team (not when the offense's penalty includes loss of down), offsetting fouls, or a fair-catch kick. At the end of the first and third quarters the penalty is carried into the next quarter.
- CR-23 After the Two-Minute Timeout, when the team ahead (or either team in a tie) fouls, the offended team may have the clock start on the snap (3-4-3-b).

## 3. Catches, the runner down, fumbles

- CR-24 A catch needs ONE foot (or any other body part) down in bounds, with control and an act common to the game (2-4-3). NFL: two feet. The outcome model's sideline catches and the radio calls change ("gets a foot down").
- CR-25 The runner is down when any part of his body except a hand or foot touches the ground: no contact needed (4-1-3-b). A runner who slips or falls untouched is down where he fell. The holder of a place kick, or a player who simulates a kick, is the exception. NFL: an opponent must touch him, unless the runner gives himself up (NFL 7-2-1-d; C1.1 corrected); the difference is the runner who slips or falls untouched.
- CR-26 The ball is also dead when the runner's helmet comes completely off (4-1-3-q), at the start of a feet-first slide or a faked slide (4-1-3-r), and when a player fakes taking a knee (4-1-3-o). A player whose helmet came off sits out one down unless a timeout is taken (3-3-10).
- CR-27 Fourth-down fumble: only the fumbler may advance an offensive fumble on fourth down and on tries; a teammate's recovery is dead at the spot of the fumble (7-2-2-a, 8-3-2-d-5). The NFL has this on any down after the two-minute warning too; college has no two-minute version.
- CR-28 A forward fumble out of bounds goes back to the spot of the fumble; a fumble forward into and out of the opponent's end zone is a touchback for the defense (same in both; 7-2-4).
- CR-29 Momentum exception: a defender who gains possession between his own 5 and the goal line and is carried into the end zone gets the ball where he gained it (8-5-1-a). C1.1: the NFL's exception has no 5-yard zone; the engine has no momentum rule today (Q-1007, research part 1 section 4), so the college form with its zone is new.

## 4. Scoring

- CR-30 The values are the same (touchdown 6, field goal 3, safety 2, try by kick 1, try by run or pass 2, a defensive return of a try 2, a safety on a try 1).
- CR-31 The try is snapped at the 3 for a kick AND for a two-point try (8-3-2-c). NFL: kick from the 15, two-point from the 2. A college extra point is about a 20-yard kick (NFL about 33): the kick model's make rate for the try rises, and a two-point try from the 3 is a little harder than from the 2.
- CR-32 No try when a touchdown comes as time runs out in the fourth quarter unless it could change the result; a team ahead by 1 or 2 may pass on it (8-3-2-a).
- CR-33 Missed field goal, untouched by the defense beyond the line: the defense gets the ball at the PREVIOUS SPOT (the line of scrimmage), or at the 20 when the snap was inside the 20 (8-4-2-b). NFL: the spot of the kick. College is 7 to 8 yards better for the kicking team, which changes the fourth-down decision model.
- CR-34 Touchbacks at the 20, except after kickoffs and other free kicks, at the 25 (8-6-2). The free kick after a safety is from the 20.
- CR-35 The fair-catch kick is in the college book since 2026 (2-16-11, 6-5-1-e): after a fair catch a team may try a field goal by place kick with a holder or by drop kick, the defense 10 yards off, also as an untimed down when the fair catch comes as a half ends. C1.1: the NFL has its own fair-catch kick and the engine has it, for the player after his own fair catch of a punt late in a half (Q-1007), so the college rule is a change: free kicks too, the head coach's choice before the ready signal, the kickoff's formation, the side zone's hash, the play clock 25 and the game clock from the kick (research part 1 section 1.4).

## 5. Kicking

- CR-36 The kickoff is the traditional one, from the 35 (6-1-1, 6-1-2): the kicking team within 5 yards behind its line, at least 4 men each side of the kicker, the receivers 10 yards away. No landing zone, no setup zone. REMOVE the NFL's 2026 dynamic kickoff (`pag_kicks26.py`, `kick_flow.py`); the original engine's kickoff (`pag_kicks.py`) is nearer to this.
- CR-37 Kickoff touchback: the ball at the 25 (6-1-7-b). A kickoff untouched that hits the ground in the end zone is dead (6-1-7-a).
- CR-38 A fair catch of a kickoff behind the receiving team's 25 puts the ball at the 25 (6-5-1-a). So the returner has a new choice on a short kick: fair catch it and take the 25.
- CR-39 A kickoff out of bounds: the receivers choose 5 yards and a re-kick, 5 yards from where it went out, or the ball at their own 35 (6-2-1). NFL: the 40.
- CR-40 Onside kicks: no declaration, allowed at any time. The kicking team may touch the ball after it has gone 10 yards or a receiver has touched it; it may recover but not advance (6-1-3, 6-1-6). A receiver has fair-catch protection on a kick driven into the ground for one hop (6-4-1-f). Remove the NFL's declared onside kick; the menu keeps "onside kick" as a kick-off choice.
- CR-41 Punts: touchback at the 20. First touching by the kicking team is a violation that gives the receivers the ball at that spot as a choice (6-3-2). C1.1 CORRECTED: a punt the kicking team recovers beyond the line after a receiver touched it is the kicking team's ball, first down, dead where recovered (6-3-6-a; the NFL lets it advance); only an illegal touch makes it the receivers' ball.
- CR-42 Punt coverage: no college rule limits who may run downfield before the punt is kicked (INFERRED: the ineligible-downfield rule covers passes only). NFL: only the end men before the kick. So college punt coverage is faster and the spread punt formation is normal: shorter returns, more fair catches. The punt return model's numbers change.
- CR-43 Fair catch: a valid signal is one hand above the head waved more than once (2-8-2). An invalid signal makes the ball dead where it is caught, no advance, no yards (6-5-3). More than 2 steps after a fair catch is 5 yards (6-5-2).
- CR-44 Kick-catch interference: 15 yards from the spot of the foul; the receiver has a protected area one yard in front of him (6-4-1-b).
- CR-45 Blocked kicks: a kick that does not cross the neutral zone stays alive for either team to advance (6-3-1).
- CR-46 Roughing the kicker 15 yards and a first down, running into the kicker 5 yards (same in both; 9-1-16). Leaping over the line to block a kick 15 and a first down (9-1-11).
- CR-47 Hash marks: 40 feet apart in college (60 feet from each sideline, 2-12-7), 18 feet 6 inches in the NFL. The goal posts are the same width. A field goal from a hash is a little harder in college. C1.1: the hash marks are 60 feet from each sideline (SRC-OFFICIAL), 40 feet apart only if the field is 160 feet wide (INFERRED, the width is in a diagram); the 12.5 and 5.9 degrees were the angle off the middle, but what counts is the opening between the uprights from the spot: at 30 yards from the posts 11.7 degrees from the middle, 11.6 from an NFL hash, 11.2 from a college hash (8 percent narrower at 20 yards, 2 at 50; research part 1 section 5). The engine today has no "which hash" for a kick: C2.2 decides whether to model the hash (a small make-rate change for kicks from a hash, and the offense's choice of where to place the ball on a try and in overtime).
- CR-48 Illegal wedge on a kickoff: two or more men, 15 yards (6-1-10).

## 6. Penalties (replace `fouls_2026.py`; rework `penalty_flow.py`)

- CR-49 Defensive pass interference: a spot foul when the spot is less than 15 yards from the previous spot, else 15 yards from the previous spot; always a first down (7-3-8-c). Special spots near the goal line (ball at the 2). The pass must be catchable. NFL: a full spot foul. This caps the big pass-interference gains.
- CR-50 Offensive pass interference: 10 yards from the previous spot since 2026 (7-3-8-b, [N26C]); it was 15 before. C1.1: the NFL's is also 10, so no difference is left.
- CR-51 Defensive holding: 10 yards and a first down (9-3-4). NFL: 5 yards and a first down. Offensive holding 10 in both.
- CR-52 Illegal contact does not exist as its own foul in college (INFERRED, C1.1 whole-text search and Appendix G): contact with a receiver is legal until he is level with the defender (9-3-4-e, SRC-OFFICIAL; no 5-yard zone); holding him is defensive holding; contact on a catchable thrown ball is pass interference. Remove the NFL's 5-yard illegal contact foul.
- CR-53 Ineligible receiver downfield: more than 3 yards beyond the line before a pass that crosses the line, 5 yards (7-3-10). NFL: 1 yard. This is why run-pass options are so common in college: the play models and the foul's frequency both change.
- CR-54 Illegal touching of a pass by an ineligible man: 5 yards and loss of down (7-3-11). NFL: 5 yards.
- CR-55 Intentional grounding: loss of down at the spot of the foul, no extra yards (7-3-2). NFL: loss of down and 10 yards.
- CR-56 Targeting (9-1-3, 9-1-4): 15 yards, a first down, and the player is disqualified. The replay official must confirm every part of it, or the foul and its yards are wiped out (12-3-5); the booth can also call it. 2026 (experimental): a first targeting foul in a season costs the rest of THAT game only; a second in the season adds the first half of the next game; a third or later adds the whole next game; nothing carries into the next season. NFL: no such rule. New for the game: the foul, the review ("after review, the ruling of targeting is confirmed"), the ejection (the depth chart moves the next man up), the count per player per season in the Dynasty, and the suspension.
- CR-57 Unsportsmanlike conduct: 15 yards; ANY two in a game by one player or coach is an ejection (9-2-6-a).
- CR-58 Sideline interference: a warning, then 5 yards twice, then 15 (9-2-5).
- CR-59 Horse collar 15 and a first down (also inside the tackle box and on a possible passer, 9-1-15). Chop block 15 (9-1-10). Blocking below the waist 15, with college's own limits (9-1-6). Blind-side block 15 (9-1-18). Block in the back 10 (9-3-5). Hurdling 15 (9-1-13; C1.1 CORRECTED: a foul by any player except the ball carrier; the NFL 2026 book has no hurdling foul). Helping the runner by pulling 5 (9-3-2; the NFL's is 10). C1.1: a block in the back is a foul by either team; a chop block is any two players.
- CR-60 Formation: at most 4 backs and at least 5 linemen numbered 50 to 79 (7-1-4); the NFL's 7 on the line is not the test. A receiver's eligibility is by number and position; there is no "reporting as eligible" (INFERRED from a C1.1 whole-text search; the only report is a changed number, 1-4-2-d). C1.1: every end lineman and back not numbered 50 to 79 is eligible, so 90 to 99 are eligible (the NFL: 0 to 49 and 80 to 89). 2026: in a punt formation the snapper and two linemen each side may be numbering exceptions.
- CR-61 Disconcerting signals by the defense: 5 yards (7-1-5-a-5). NFL: 15.
- CR-62 Substitution: 12 men in the offense's huddle or formation for more than 3 seconds, 5 yards dead ball; 12 on defense at the snap, 5 yards live ball (3-5-3). 2025: after the Two-Minute Timeout, 12 or more defenders taking part in the play is 5 yards and the offense may put the game clock back to the time of the snap.
- CR-63 Faking an injury (2025, 3-3-6-a-1): a player who goes down as injured after the ball is spotted costs his team a charged timeout, or 5 yards with none left. Any injured player sits out one down.
- CR-64 Fighting: ejection; in the second half it also costs the first half of the next game (9-5-1).
- CR-65 Half the distance to the goal applies to every penalty except pass interference's own spots (10-2-6). C1.1: defensive pass interference on a try snapped on or inside the 3 IS halved (10-2-5-b), and declined when the try is good.

Every foul keeps the accept-or-decline question the NFL game has. The yardage table of the whole college book (every foul with its yards, spot, down effect) is built in C1.1 as a data table, and `fouls_2026.py` is rebuilt from it.

## 7. Replay

- CR-66 The replay official in the booth looks at EVERY play and may stop the game before the next snap (12-5-1-a). The standard is "clear and obvious". The NFL game's booth review code (`review.py`) is close; widen it to every reviewable play.
- CR-67 The coach's challenge since 2026: two a game, a third when either of the first two succeeds; each needs a timeout, kept only when the ruling is overturned (12-5-1-b). (Before 2026: one, and a second after a success.) The C key stays the challenge key.
- CR-68 Replay may put time back on the clock at the end of the fourth quarter only when the margin is 8 points or fewer (12-3-6-d-3). C1.1: time may be restored in any quarter; at the end of either half at least 3 seconds must have been left unless Team A has a timeout; the 8-point margin is the fourth quarter's test only.
- CR-69 Replay is optional by school or conference (12-2-1). Without a booth, only the coach's challenges and the referee's own targeting review apply. Default for the game: replay everywhere; C2.2 decides whether the lower divisions play without a booth.

## 8. Things that change words, not play

- CR-70 The helmet radio: one "green dot" player a team since 2024, all divisions since 2026 (1-4-11-b). Only flavour for the crew.
- CR-71 Jersey numbers run from 0 to 99, and two players of one team may share a number when they are never on the field together: rosters may show the same number twice, and number 0 is real. The roster file's format and the spoken roster must allow both.
- CR-72 Words: "Two-Minute Timeout", "targeting", "the try", "the previous spot", the conference and the bowl names, "the College Football Playoff". No "two-minute warning", no "Super Bowl".

## 9. What the NFL game has that college does not

Remove or switch off in the college rules class:

- The NFL's 2026 dynamic kickoff, its landing zone and its touchback spots.
- The NFL's overtime of 10 or 15 minutes and regular-season ties (the Dynasty's standings, records and tie-breakers lose the tie column).
- The illegal contact foul; the spot foul for defensive pass interference beyond 15 yards; the 10 yards of intentional grounding.
- The two-feet catch, and "down by contact".
- The fourth-down fumble rule's two-minute version.
- Icing the kicker with a second timeout as a foul.
- The NFL's challenge limits in the last two minutes (college: the booth reviews at all times, and a coach may still challenge with a timeout).

## 10. Not playing rules, but needed by the Dynasty (details in college-06)

Found in the same research pass; every line here is SRC-SECONDARY unless marked, and C1.2 confirms each from an official page.

- Roster: 105 players in the FBS since the House settlement (2025-26), all of whom may be on scholarship.
- Revenue sharing: a cap of 20.5 million dollars a school in 2025-26; about 21.3 million for 2026-27 (the sources differ: UNVERIFIED).
- Eligibility today: four seasons in five years; a redshirt keeps the year when the player appears in at most four games, and postseason games do not count.
- Eligibility from fall 2027 (SRC-OFFICIAL, https://www.ncaa.org/news/division-i-adopts-age-based-eligibility-model/ ): an age-based model, five years with no redshirt rule; the players of today get whichever rule set is better for them. The Dynasty must hold both models, switched by season.
- Transfer portal: one window in January (2 to 16 January 2026; ten days from the first business day after 1 January from 2027); 15 days for the players of a team whose head coach changed.
- Signing: an early period in the first week of December, and the first Wednesday of February.
- Season: 12 regular-season games; from 2027 a 14-week season with two byes. Six wins for a bowl; 5-7 teams fill empty bowl places.
- College Football Playoff, 2025 season: 12 teams, the five highest-ranked conference champions and seven at-large teams, seeded straight, the top four with a bye; the first round on campus, the quarterfinals and semifinals in the big bowls.
- College Football Playoff, 2026 season: still 12, but the automatic places go to the champions of the ACC, the Big Ten, the Big 12 and the SEC and to the highest-ranked champion of the other conferences; Notre Dame has a place when ranked in the top 12.
- College Football Playoff from the 2027 season: 24 teams (approved 9 November 2026 by the sources found): 19 at-large, the four power-conference champions, the best team of the other conferences; seeds 1 to 8 with a bye; 16 games on campus; the power conferences' championship games end. The Dynasty must hold all three formats, switched by season, and let the player choose one.
- Lower levels: FCS play-off of 24 teams; Division II 32; Division III 40; NAIA 20 in 2025 (2026 not confirmed).
- C1.2 (2026-12-10) read all of this section in official pages: spec\COLLEGE_SEASON_RULES_RESEARCH.part01.md and part02.md hold the sourced rules and win where they differ (D-1033). The main corrections: the age-based rule is in the 2026-27 manual (Bylaw 12.6, effective 2026-08-01), the men of today choosing the better rule (D-1034); the transfer window is ten days from the first business day of January (D-1035); "six wins" is FBS wins at least equal to losses, with one FCS win counting (D-1036); the 105 has no aid limit for opted-in schools; the NAIA's 20 is confirmed for 2026. The revenue-sharing cap was not read (UNVERIFIED).

## 11. What is still not verified

- C1.1 settled the NAIA and the NJCAA, the NFL side of the momentum exception, the horse collar and hurdling, and the kick angles; the three INFERRED items stay INFERRED after whole-text searches (no rule text exists to find; Q-1004). What is still open after C1.1 is the list of research part 1 section 7 (the CCCAA, the replay runoff under 10 seconds, the odd extra periods' first choice, the field's width, and a few silences of the book); each has a default (D-1032).
- Every item of section 10 marked SRC-SECONDARY or UNVERIFIED.

## 12. Where the rules go in the code

- A new class `CollegeRules` on the hooks of `game\rules.py`, written from the NFL class as a model, with its numbers in a new `rules_college.py` (the 2026 book) so that a later year's changes are one file.
- Each rule that changes by season (targeting's carry-over, the challenge count, the playoff, eligibility) is read from a "rules year" table, so a Dynasty that starts in 2026 and runs for 20 seasons can take the changes of 2027 and later as data updates.
- Each CR item gets: its code, at least one test with hand-made draws, a row in the conformance table (CR ID to test), its words in the help and in the rules guide, and a CHANGELOG item when a player can notice it.

## 13. Added in the review of 2026-12-10 (CR-73 to CR-77)

The rule texts below were read on 2026-12-10 in a text copy of [N26] (made with pdftotext from the PDF in `work\rulebooks`). C1.1 still confirms each with the NFL side.

- CR-73 The defense may match a substitution (3-5-2-e; SRC-OFFICIAL): when the offense sends in substitutes, the officials do not allow the snap until the defense has had the chance to substitute, and the offense may not rush to the line to catch the defense in a change. A slow defense is a delay of game, 5 yards. This rule sets the price of tempo: an offense that wants to go fast must keep the same eleven on the field. The tempo model of college-05 section 3.3 must follow it (a hurry-up call cannot change personnel; a substitution gives the defense its packages back). Build in C3.2 with the clock, used by C5.2.
- CR-74 A timeout is granted only while the ball is dead, to any player or the head coach who asks (3-3-4; SRC-OFFICIAL). C1.1: the NFL text says the same (NFL 3-36-2, 4-5-1), and neither book says what happens to a request made while the ball is live, so rule 0.42 is this game's decision, not a rule of either book. It is the college base of the owner's rule 0.42, which the NFL game built in version 1.0.9 after the plan was written: T pressed during a live play is kept and the timeout is called the moment the play ends. Kept as built; only the rule number in the help changes (it cites the NFL's 4-5-1 today). C3.2, C3.8.
- CR-75 Unsportsmanlike conduct by a player while the ball is live is a live-ball foul, 15 yards (the penalty statement of 9-2-1; SRC-OFFICIAL). So a runner who taunts before he crosses the goal line can lose the touchdown: the yards are marked off from the spot of the foul (C1.1: SRC-OFFICIAL, 10-2-2-c and the book's rulings A.R. 9-2-1-II and 10-1-6; Q-1009). The NFL treats taunting as a dead-ball foul (NFL 3-13-1-b), so the score stands (INFERRED). A rare event, but one a college game must have: its own draw in the penalty model and its own words for the referee and the crew. C3.6.
- CR-76 A rout may be cut short, but the clock may not simply run (3-2-2-a and A.R. 3-2-2-I; SRC-OFFICIAL): at any time the remaining periods may be shortened by agreement of both head coaches and the referee (the book's example: 56 to 0 at halftime, the last two quarters cut to 12 minutes); a "running clock" is not allowed. The game's form: a setting, off by default, "shorten a rout": when the margin at halftime is at least a chosen number, the player is asked once (or the computer's coaches agree between themselves) and the last two quarters are shortened. It is the book's own answer to the long unequal games a dynasty is full of. C3.2 builds it; CF-76's list names it.
- CR-77 The wide side and the short side. With college's wide hash marks (CR-47) most snaps have a wide side ("the field") and a short side ("the boundary"), and college offenses and defenses are called by it. This is a design question, not yet a build item: C2.2 decides it together with CQ-12. If the engine keeps the ball's hash as part of the game's state, one word says it before the play and the formation menu (O) may set strength to the field or to the boundary; if it does not, the effect lives in the outcome numbers only. Recorded as question CQ-15.

## 14. Added in C1.1 (CR-78 to CR-111)

The reading of the whole book (2026-12-10) found these differences or college rules that no item above names. Each is written in full, with its rule address, in `spec\COLLEGE_RULES_RESEARCH.part01.md` section 3, and in detail in the part named there. The design sessions C2.1 to C2.3 place each in a build session of CP3; several only change words.

- CR-78 Substitutes in for one down, replaced players out for one down, three seconds to leave (3-5-2-c, d).
- CR-79 Illegal equipment takes a man out for a down; a second violation after the timeouts is delay (1-4-8-b, 3-4-2-b-2).
- CR-80 Timeout lengths, the 30-second timeout, the third timeout announced (3-3-8, 3-3-9-a). Words and pace.
- CR-81 An airborne man who catches a muffed or blocked kick and lands out of bounds: the receivers' ball where it crossed (A.R. 2-4-3-I, II).
- CR-82 A game suspended after four periods stands at the last completed period's score (3-3-3-d).
- CR-83 Whole seconds only on the clocks (3-2-4-a). Words.
- CR-84 Disqualified and ejected are two states (2-27-12).
- CR-85 The definitions the foul model uses: tackle box, restricted lineman, blocking zone, defenseless player, below the waist (2-34, 2-27-4-c, 2-3-6, 2-27-14, 2-3-2).
- CR-86 A pass in doubt thrown in or behind the neutral zone is forward (2-19-2-a).
- CR-87 The pylon is out of bounds (4-2-1-c, 4-2-3-b); the goal line's plane beyond the pylon (8-2-1-a).
- CR-88 An airborne receiver held: dead ball; driven back: progress where he caught it (4-1-3-p, 5-1-3-a).
- CR-89 The free kicker may not be blocked for 5 yards (6-1-9), 15 yards.
- CR-90 A kicking-team man out of bounds during a kick may not come back (6-1-11, 6-3-12).
- CR-91 The scrimmage kick's own fouls: alignment over the snapper, Team B's choice of spot, a kick beyond the line, a return kick, a marking device (6-3-10, 6-3-13, 6-3-14).
- CR-92 Fouls between series: before or after the new line to gain (5-2-7); first and 10 after a free-kick foul (5-2-1).
- CR-93 The nine-yard marks for the free-kick team and the offense (6-1-2-c-5, 7-1-3-b).
- CR-94 Motion only by a back, never toward the goal; the one-second stop; illegal shift and false start (7-1-2, 7-1-4).
- CR-95 The false-start, offensive-encroachment and defensive-offside lists (7-1-2-b, 7-1-3-c, 7-1-5-a).
- CR-96 Forward handoffs, the planned loose ball, no hand-to-hand snap to a lineman (7-1-6, 7-1-7, 7-2-3).
- CR-97 A backward pass thrown out of bounds to save time: a foul and a runoff case (7-2-1, 3-4-4).
- CR-98 A forfeit is 1 to 0 (8-1-2).
- CR-99 Fouls on the try, and a change of possession on a try (8-3-3, 8-3-4).
- CR-100 No 5-against-15 rule: live-ball fouls by both teams always offset (10-1-4).
- CR-101 A defensive foul never cancels a touchdown; its yards go to the try, the kickoff or the next overtime series (10-2-5-a, c).
- CR-102 Clean hands after a change of possession; live-ball and dead-ball fouls never offset (10-1-4, 10-1-6-a).
- CR-103 Illegal batting of a backward pass or a held ball: 10 yards, no loss of down (9-4-2, 9-4-3).
- CR-104 Postscrimmage kick enforcement (10-2-3).
- CR-105 The 2026 automatic unsportsmanlike list (9-2-1-a). Words.
- CR-106 Unfair acts: the referee's power to do what is fair (9-2-3).
- CR-107 A coach may challenge after the Two-Minute Timeout and in overtime (12-5-1-b).
- CR-108 Fouls after a reversal's point (12-3-6-i, j).
- CR-109 Fouls the booth may create (12-3-8).
- CR-110 Correcting the down (12-3-6-f).
- CR-111 What is reviewable on field goals, a passer ruled down, a spot against a line (12-3-1-b, 12-3-3-d-3, 12-3-3-e).

## 15. Added in C1.6 (CR-112)

C1.6 (2026-12-11), the audit of `spec\COLLEGE_REQUIREMENTS`, found one requirement of the plan with no item: CD-5 (D-1004) gives the game one rule set, but no CR item carried taking the Classic mode and the N. F. L. rules mode out of the player's path, so session C3.1 had no item and no test (`spec\COLLEGE_REQUIREMENTS_AUDIT.md`, D-1056).

- CR-112 One rule set, college rules: the Classic mode and the N. F. L. rules mode leave the player's path; no menu, setting, save or key offers them; the engine and its rule hooks stay (CD-5, D-1004). C2.1 sets the order, C3.1 does it.
