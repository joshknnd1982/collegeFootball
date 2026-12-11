# The audit of the college requirements (session C1.6)

Session C1.6 (2026-12-11, phase CP1), by Claude Code on Opus 5.5 at effort high: the fresh reviewer of `spec\COLLEGE_REQUIREMENTS.part01.md` to `part05.md`, which session C1.5 wrote as a draft (D-1053). The reviewer did not write C1.5. Four Tier 2 helpers (Sonnet 5.5) read the items against the research and returned findings; they wrote nothing in the repository. The lead checked every finding they returned in the files before settling it, and found the structural ones himself with a script. The settlements are recorded in D-1056 to D-1060; the file is frozen as version 1 (D-1060).

## 1. What was checked, and how

- Every item against its research: the rules (CR-01 to CR-111) against `spec\COLLEGE_RULES_RESEARCH` parts 1 to 8; the features CF-01 to CF-63 against `spec\CFB27_FEATURE_RESEARCH` part 1 and the season and teams research; CF-64 to CF-125 against CFB27 part 2, `spec\COLLEGE_PLAYS_RESEARCH` and `spec\RADIO_COLLEGE_FOOTBALL_STYLE.md`; the Dynasty (DY-01 to DY-72) against `spec\COLLEGE_SEASON_RULES_RESEARCH`, `spec\COLLEGE_TEAMS_RESEARCH`, CFB27 and `college-06`. For each: the verdict and its reason, the facts of the one line, the test, the note, the citation, the sessions against `college-07`.
- The structure, by a script in the gitignored `work\c16`: every IN 1.0 and OPTIONAL item has a design session; a design session runs before the build (CP3 needs only C2.1 and C2.2; test build 0.1.0 comes after C2.5 too, `college-07`); the rule items sit in `college-07`'s range sessions; the citations name their part; the load of each build session.
- The owner's rules r1 to r14 (`college.md`) and the standing rules 0.10 to 0.44 against part 1 sections 4 and 5 and `college-00` section 4.
- The gaps (part 5 section 10) and the questions (part 5 section 11) against `spec\OPEN_QUESTIONS` (47 items, Q-1000 to Q-1046, listed by a script; every status agrees).
- Decisions D-1031 to D-1055, which the requirements rest on.
- No OPTIONAL or LATER item holds up a test build (part 1 section 3 says so, and no test build's items depend on one).

The result: the verdicts held, with one exception (CF-84, A-40). The faults were in the details: tests that would have pinned a wrong rule, facts the research corrects, missing design sessions, citations and notes written to a writer. 77 findings (A-01 to A-77), every one settled; the item lines changed are in the commit of C1.6.

## 2. The structure

- A-01 37 items had no design session: CR-70, CR-72, CR-80, CR-83, CR-105, CF-01, CF-05, CF-08, CF-10, CF-13, CF-16, CF-20, CF-46, CF-49, CF-50, CF-51, CF-52, CF-63, CF-75, CF-77, CF-83, CF-88, CF-91, CF-93, CF-94, CF-96, CF-97, CF-98, CF-102, CF-103, CF-107, CF-108, CF-109, CF-110, CF-112, CF-124, DY-71. Source: part 1 section 2 (Design names the session); `college-07` CP2. Fix: each has one now, the session whose subject it is (C2.1 the database and the paths, C2.2 the rules and their words, C2.3 plays and play settings, C2.4a to C2.4e the Dynasty, C2.5 data and statistics, C2.6 broadcast and sound).
- A-02 CR-73 was designed only in C2.3 and built in C3.2; CF-89 designed only in C2.6 and built in C3.8. CP3 needs only C2.1 and C2.2, so neither design was sure to come first. Fix: C2.2 designs the rule part of each (CR-73 the matching rule, CF-89 the referee's words); C2.3 and C2.6 keep the rest.
- A-03 CR-71 is built in C4.3 though `college-07`'s C3.8 range names it, as CR-35 is built in C3.5 against its C3.4 range. Fix: CR-71's note says why (the rule lives in the roster data); CR-35's already did.
- A-04 The load: test build 0.1.0 carries 122 items over C3.1 to C4.5; C3.6 (the fouls) has 25. Fix: none needed now; `college-07` section 0 lets a session be split (C3.6a, C3.6b) when its first plan shows it is too big.
- A-05 36 Dynasty items cited "CFB27 s..." without the part. Fix: "CFB27 p1 s..." (30 by the generator, six by hand where the cited item is in part 2: DY-05, DY-08, DY-12, DY-36, DY-45, DY-57).
- A-06 The test checked none of A-01 to A-03. Fix: `game\tests\test_c15_requirements.py` now fails when an IN 1.0 or OPTIONAL item has no design session, or when an item first built in CP3 or CP4 has no design session that runs before that phase.

## 3. The rules (CR)

- A-07 CR-10: the test said a challenge in overtime is charged "only when overturned". It is the other way: an overturned ruling costs no timeout, one that stands costs the period's timeout. Source: RULES p8 (12-5-1-b). Fix: test corrected.
- A-08 CR-20: the test had only the foul runoff. The replay runoff is automatic and either team may stop it with a timeout, after the booth's review and after a challenge; the injury and helmet runoffs have their own conditions. Source: RULES p8 (12-3-6-c), p2 (3-3-6-f, 3-3-10). Fix: test widened.
- A-09 CR-21: the test called "time for one more play" a result; the book calls it a guideline (A.R. 3-2-5-I, a slow spike ends the quarter). Source: RULES p2. Fix: test reworded.
- A-10 CR-22: the line had only "either team's accepted foul"; offsetting fouls, an inadvertent whistle, a fair-catch kick and the try after a touchdown also give the untimed down, and the offended team may refuse it when the offense's foul carries loss of down. Source: RULES p2 and p7 (3-2-3). Fix: line and test.
- A-11 CR-27: a teammate's recovery is dead at the fumble spot only when beyond it; behind it, where caught; and a fourth-down fumble batted into the offense's end zone and recovered there is a safety. Source: RULES p5 (7-2-2-a, A.R. 8-5-1). Fix: line and test.
- A-12 CR-28: the note "verify engine already does it" was a remark to a writer. Fix: a fact (the engine's result is not recorded; the build's test checks it).
- A-13 CR-29: the momentum exception ends when the ball leaves the end zone (touchback), is fumbled back into it (safety) or his team fouls there (safety by penalty). Source: RULES p5 (8-5-1). Fix: test widened.
- A-14 CR-34: the line read as if free kicks are kicked from the 25; the 25 is a free kick's touchback, and the safety kick is kicked from the 20. Source: RULES p5 (8-6-2, 8-5-2). Fix: line.
- A-15 CR-36: "receivers 10 yards off" is the plan's wording; the receivers' line is 10 yards beyond the kicker's line and they may stand anywhere behind it. Source: RULES p4. Fix: test.
- A-16 CR-43: "two steps after catch is 5 yards"; two steps are allowed, more than two is the foul. Source: RULES p4. Fix: line.
- A-17 CR-49 and CR-52: the college foul for tackling a receiver on an obviously uncatchable pass (15 yards, first down, not interference) was in no item. Source: RULES p5 and p6 (7-3-9-k, 9-1-12-a). Fix: CR-49's test.
- A-18 CR-54: two fouls were mixed: 7-3-11 (an ineligible man touches a legal pass: 5 yards and loss of down) and 7-3-4 (an eligible man who went out and returns: loss of down, excused when driven out). Source: RULES p5, p6. Fix: line, test and note, one row each in the foul table.
- A-19 CR-56: an overturned targeting foul wipes the yards only when the player made no other personal foul on the play; a third foul in a season costs the whole next game; nothing carries into a new season. Source: RULES p7, p8. Fix: test.
- A-20 CR-65: DPI on every scrimmage down is not halved, and DPI on a try snapped from outside the 3; only DPI on a try from the 3 or inside is halved. Source: RULES p7 (10-2-6). Fix: test.
- A-21 CR-66: the standard is "beyond all doubt by clear and obvious video evidence" (12-1-3), and the booth stops play only with evidence of an error, a reviewable play and a direct effect. Source: RULES p8. Fix: line and test.
- A-22 CR-68: the 3-second test at a half's end applies only where the clock would start on the referee's signal. Source: RULES p8 (12-3-6-d). Fix: test.
- A-23 CR-75: the research gives the down after the runner's foul two ways (repeated; first and 10). Fix: a note for C2.2 to settle it from A.R. 9-2-1 (PDF 241); the test keeps "down repeated" until then.
- A-24 CR-87: a runner who touches the pylon still scores when the ball broke the plane first. Source: RULES p4 (4-2-4-b). Fix: test.
- A-25 CR-93 to CR-97 cited RULES p5; their rules (7-1-2 to 7-2-3, the nine-yard marks) are in part 6 (and part 4 for CR-93). Fix: citations.
- A-26 CR-97: the foul (a backward pass thrown out of bounds to save time) applies at any time in college; only the runoff waits for the Two-Minute Timeout. Source: RULES p6 (7-2-1). Fix: test.
- A-27 CR-99: only a 15-yard personal or unsportsmanlike foul by Team B on a good try goes to the kickoff; 5- and 10-yard fouls are not carried; Team A's own fouls on the try were missing. Source: RULES p6 (8-3-3, 10-2-5-a-2). Fix: line and test.
- A-28 CR-101: the same limit on a touchdown play: 5- and 10-yard defensive fouls are declined by rule. Source: RULES p7 (10-2-5-a). Fix: line and test.
- A-29 Gap: no item carried CD-5 (D-1004), the Classic mode and the N. F. L. rules mode leaving the player's path, so session C3.1 had no item and no test. Fix: CR-112, added to `college-02` section 15 first (the register), then here; designed in C2.1, built in C3.1.
- Checked and right: the other rule items; every NOT BUILT reason (CR-79, CR-82, CR-86, CR-93, CR-96, CR-98, CR-106) and CR-76's OPTIONAL agree with the research and D-1055.

## 4. The features (CF)

- A-30 CF-01: its test set the neutral field and the quarter length, which come in C6.3a, while the item is first heard in 0.1.0. Fix: the 0.1.0 part and the C6.3a part are named apart; the note says no 32, 8 or 4 in the code decides a count (C2.1).
- A-31 CF-04: cited "p2 s1", a section that does not exist; the concepts are in CFB27 p2 s5.1. Fix: citation and note (the research's own part 1 line repeats the slip; this file is the authority).
- A-32 CF-08 and CF-09: notes written to a writer ("no verdict word in research", "outside my range"). Fix: facts.
- A-33 CF-13: "12 games per FBS team"; a game in Hawaii, Alaska or Puerto Rico does not count, so Hawaii and its visitors may play 13 (San Jose State in 2026). Source: SEASON p1 s3.6. Fix: test and citation.
- A-34 CF-40: "short window"; the research and D-1035 set one ten-day window in January, and a second setting (how likely players are to leave, the human's teams and the computer's apart). Source: CFB27 p1 s4.7. Fix: line and test.
- A-35 CF-42: "Five-year model from 2027"; the age clock applies from 2026-27, the classes of 2026 and earlier keep the better rule, and only enrollees from fall 2027 have the new rule alone. Source: SEASON p1 s2.2; D-1034. Fix: note (and D-1056 for D-1034's wording).
- A-36 CF-48: the note listed nine kinds of pressure moments; the model has twelve (Heisman candidate, first home game and first road start were missing). Source: CFB27 p1 s4.8. Fix: note.
- A-37 CF-52: the test used "the model's three steps" where a conference publishes none; D-1038 sets a longer general chain (head-to-head, common opponents, the best common opponent, the game's rating, a seeded draw). Fix: test.
- A-38 CF-54: "the four top conference champions"; the field has the four power champions and the highest-ranked champion of the other six, seven at-large, byes to the four highest-ranked teams; and the field is 24 teams from 2027. Source: SEASON p1 s3.4, s3.5; D-1036. Fix: line and test.
- A-39 CF-55: the 2027 change (the four power conferences play no title game) was neither built nor tested, and the title games are built in C7.2, not C7.3. Source: D-1038; `college-07` C7.2. Fix: build sessions, test, note.
- A-40 CF-84 (a second crew): LATER by D-1055, "the short case". The plan and the research say BUILD, LATER only if time is short, and the owner's r3 asks for as many of the model's features as possible. Fix: IN 1.0, designed in C2.6, built in C6.1 after the first crew; if C6.1's time runs out, a D entry there moves it LATER, and it never delays test build 0.2.0 (D-1056).
- A-41 CF-57: "about 21 or more awards" is the plan's number; D-1039 fixes the 25 NCFAA awards for play or coaching plus the lower levels', and the game never says a real body chose a winner. Fix: line and test.
- A-42 CF-62: cited RADIO section 7, which leaves the in-game pre-game and post-game shows out; the weekly show takes its moves from RADIO section 3 item 1 and is a menu item between games. Fix: citation and note.
- A-43 CF-64 and CF-84: notes to a writer ("No verdict moved", "the freeze takes the short case"). Fix: facts.
- A-44 CF-66: the six coverage styles of D-1049 were not named. Fix: test.
- A-45 CF-67: the test required all 32 NEW and 39 VARIANT concepts, which count defense and kicks too (CF-122, CF-123); the offense's are 13 and 24; and it called five plays illegal where the fifth (the bouncerooski) is unsettled. Source: PLAYS p3 s6.2 to s6.4. Fix: test.
- A-46 CF-70: the note ended "SESSION list of which ones is open"; the option tags and the conflict defender's rule are in PLAYS p2 s3.4 and s3.5. Fix: note and citation.
- A-47 CF-74: the test needs the decision tables built in C5.3, and the note called them a gap though CF-120 carries them. Fix: build sessions C5.2, C5.3; note.
- A-48 CF-81: the test lacked the sentence band that RADIO section 8 requires of the college lines (median at most 13 words, 90th percentile at most 22). Fix: test.
- A-49 CF-86: cited RADIO s4, which has nothing on the band; the band is in sections 2, 5 and 7. Fix: citation.
- A-50 CF-99, CF-106, CF-111: a build session that `college-07` names was missing (C4.3; C7.6; C6.2). Fix: build sessions; CF-99's doubled citation removed.
- A-51 CF-101: its reason said only the score cue is off by default; Q-1036's default is every cue off. Fix: reason, test and note (the plan's CQ-63 is Q-1036).
- A-52 CF-102: "600 rows, 700 rows a screen" misread the research (600 prospects or portal players; 700 statistics rows a screen). Fix: note.
- A-53 CF-112: the note still said C0.3 would find out; C0.3 found the base has no version check. Fix: note.
- A-54 CF-115, CF-116, CF-118, CF-119: "New in C1.3a." is history, not a fact for the builder. Fix: removed.
- A-55 CF-122 and CF-123: the tests had no counts; defense has 10 NEW and 7 VARIANT concepts and kicks 9 and 8, with their merges (D003 with D039, D010 with D057, the spread and shield punts as one punt). Source: PLAYS p3 s6.1 to s6.3. Fix: tests.
- Checked and right: the other feature items; every NOT BUILT reason (CF-06, CF-07, CF-22, CF-65, CF-79, CF-104) and the LATER ones (CF-04, CF-64, CF-95, CF-117, CF-118); CF-92 (built if C2.1 finds one seam); CF-70's first-release rule; the OPTIONAL items CF-73, CF-101, CF-116.

## 5. The Dynasty (DY)

- A-56 DY-01 and DY-02: the class that first enrolled in 2026-27 was left out of the better-of-two rule; it is on the 2026 rosters and keeps the better rule. Source: SEASON p1 s2.2. Fix: tests and notes; D-1056 corrects D-1034's "classes of 2025 and earlier".
- A-57 DY-05: "four levels" of growth trait is the plan's count; the research confirms the traits, not their number. Fix: citation and note (C2.4c sets it).
- A-58 DY-09: the roster count's injury rules (a man hurt before the roster is filed may rehabilitate off the 105; a man medically disqualified leaves the count next year) were in no item. Source: SEASON p1 s2.1 (17.2.2.3, 17.2.2.4). Fix: note.
- A-59 DY-10: the test said a targeting ejection late in a game costs the first half of the next; under the 2026 rule a first foul ends only that game, a second adds the next game's first half, a third the whole next game, and fighting has its own carry-over across seasons. Its citation said "no research", but RULES p1 and p7 settle CR-56 and CR-64. Source: RULES p1, p7 (9-1-3, 9-1-4, 9-5-1). Fix: test, citation.
- A-60 DY-12, DY-45, DY-57, DY-08: citations to part 1 for items that are in CFB27 part 2. Fix: citations.
- A-61 DY-16 and DY-21: notes written to a writer ("(gap)", "Plan matches D-1044"). Fix: facts.
- A-62 DY-24: the item includes full automatic recruiting, which `college-07` builds in C7.7. Fix: build sessions C7.6, C7.7.
- A-63 DY-28: the test said a transfer outside the window is impossible, while its note lists the window's exceptions; and the January 4 to 13 dates are inferred. Source: SEASON p1 s2.4. Fix: test and note.
- A-64 DY-29: "for 15 days"; the rule is up to 15 days in a row within January 3 to June 30, starting five days after the hire. Source: SEASON p1 s2.4 (13.1.1.4.3.4). Fix: line, test and note.
- A-65 DY-36: the note held a helper's remark ("check CFB27 part 2"); neither part names the fourteen grades. Fix: the note says which grades EA's pages name, that the game's list is `college-06`'s thirteen plus one C2.4b chooses, and that the academics grade is a school fact (DY-67).
- A-66 DY-37: "ten FBS conferences read"; nine were, the SEC's was not, and three pages are old. Source: TEAMS p1 s3.3. Fix: note.
- A-67 DY-40: "sixth bid"; the 2027 field has five automatic bids, so the one for the other six conferences is the fifth (the research and D-1036 share the slip); and a champion ranked below 12 enters at the bottom in 2026-27. Source: SEASON p1 s3.4, s3.5. Fix: note; D-1056 corrects D-1036.
- A-68 DY-41: the bowl alternates' first category (a team whose one FCS win missed the 56.7 rule with a waiver denied) and the rules that a title-game loser stays deserving and a team plays one bowl were missing. Source: SEASON p1 s3.1 (18.7.2). Fix: note.
- A-69 DY-43: "25 NCFAA awards" read as if it included the four for service and spirit; it does not. Source: TEAMS p2 s3; D-1039. Fix: note.
- A-70 DY-45: built in C7.3, but `college-07`'s C7.3 list did not name it. Fix: `college-07` C7.3 also names the weekly show (DY-45); the note says its lines come from C6.1.
- A-71 DY-46: the 2027 counts that follow James Madison's move (Sun Belt 13, American 15, inferred) were not tested. Source: TEAMS p1 s3.5. Fix: test.
- A-72 DY-47: the note called the computer's realignment "OPTIONAL", a verdict word kept for four items (D-1053). Fix: "a setting, off by default, part of this IN 1.0 item".
- A-73 DY-64: the one line said a reclassifying school goes to no bowl, against its own test and D-1036; and SEASON p1 s2.6's hidden academic number disagrees with D-1055's fixed 930. Fix: line and note; D-1056 records that D-1055 supersedes the research here.
- Checked and right: the other Dynasty items; DY-31 (NOT BUILT), DY-50 and DY-56 (LATER) with their reasons; DY-11 is the Dynasty side of CF-47 and CF-48, so its sessions (C2.4c, C7.5) do not contradict theirs (section 7).

## 6. The owner's rules and the standing rules

- A-74 r7's line cited DY-49 (a player's non-conference games) for "built for every level". Fix: C2.1, C4.1 and CF-01 (a school picked by level).
- A-75 Rule 0.41: part 1 and the questions said Q-1045 and Q-1046 wait "once the game has testers"; the rule has no such condition, and both are about what a player of the NFL game already hears. Fix: both asked in issue 1 of the college repository, https://github.com/joshknnd1982/collegeFootball/issues/1 (label `question`), with the present behaviour first; the defaults stand; part 1, part 5 and `spec\OPEN_QUESTIONS.part06.md` say so (D-1057).
- A-76 Rule 0.32: rosters are compared with a second reliable source; the plan's is CollegeFootballData with the owner's key, which he declined for now (Q-1043), and part 1 named no other. Fix: the school's own second publication and a person's sample check until a key comes, the report naming every team with none (D-1058).
- A-77 Rule 0.20: Q-1044's concepts "stay out until a source is found", while the rule says the game is not finished while a real play is missing. Fix: before C8.1 each is built, merged or recorded as no distinct real play (D-1059).
- Checked and right: r1 to r6 and r8 to r14 against `college-00` section 4 and `college-07`; the standing rules' college forms 0.10 to 0.40, 0.42 to 0.44 (0.42 (5) settled by D-1054, 0.34's college forms by D-1055); the gaps of part 5 section 10, with CR-112 added; every question's status in part 5 section 11.

## 7. Considered and left as they are

- CF-47 and CF-48 against DY-11 (a helper's finding): not a contradiction; DY-11 builds the Dynasty's growth of abilities and composure (C7.5), CF-47 and CF-48 the game's own effects (C5.1, C6.1, C6.2).
- CF-119: research says "build with the depth chart", so a helper proposed adding C4.3; the depth chart and its swap are C4.3's (the note says so), but the key before the snap is a play-calling screen of C5.2, and adding C4.3 would claim the key in test build 0.1.0.
- DY-50 "Build: CP12" with no CP12 session named: a LATER item names its phase; the CP12 sessions are planned when that phase comes.
- CR-35: the research's line "no kickoff after a fair catch" could be misread; the requirement (a fair-catch kick after a punt or kickoff catch) agrees with RULES p3 and p5.
- The notes "Plan said ...; research wins" (CR-39, CR-68, CF-66, CF-75 and others): facts that tell a builder where the plan files are out of date; kept.
- The research files keep their own slips (CFB27 p1's "Part 2 section 1", SEASON p1's "sixth" bid and hidden academic number, the classes of 2025): the frozen requirements and D-1056 win over them (part 1 section 1, "which wins").

## 8. The freeze

- Part 1's status line is "Status: Version 1, frozen 2026-12-11 in session C1.6 (D-1060)."
- The counts after the audit: 309 items (CR 112, CF 125, DY 72): 284 IN 1.0, 4 OPTIONAL (CR-76, CF-73, CF-101, CF-116), 7 LATER (CF-04, CF-64, CF-95, CF-117, CF-118, DY-50, DY-56), 14 NOT BUILT. First heard: 0.1.0 122 items, 0.2.0 47, 0.3.0 34, 0.5.0 85.
- From now on an item changes only through a D entry that names it, and its line changes in the same commit. The generator (`work\c15\make_requirements.py`, with `work\c16\apply_c16.py` for this audit's overrides) is gitignored; when it is gone, the line is edited by hand and the test checks the result.
- `game\tests\test_c15_requirements.py` requires the frozen line, no "DRAFT", D-1060, this file, and a design session for every IN 1.0 and OPTIONAL item that runs before its build in CP3 and CP4.
