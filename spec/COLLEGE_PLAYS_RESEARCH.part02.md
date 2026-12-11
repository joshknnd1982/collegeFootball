# College plays research (session C1.3b), part 2 of 3

Read after part 01. The method, the tags and the answers in brief are in part 01.

## 3. Defense

Sources. The facts below come from Wikipedia's football pages, cited by page name. Each page is SRC-SECONDARY at https://en.wikipedia.org/wiki/<page>, read 2026-12-11. The rules come from the 2026 rule books (SRC-OFFICIAL, RB26 and NFL26 as in section 1).

The best coaching articles on college defense sit on sites that bar copying or scripts, or that say "all rights reserved" (section 8). Nothing of theirs was saved or used. What only football knowledge supports is marked UNVERIFIED. C2.3 should treat those items as names to confirm before it writes a description.

Catalog ids are those of the inherited catalog (`game\src\cfb\extras\plays\catalog.py`). SAME means the catalog already has the concept. VARIANT means the catalog has a near concept that plays differently. NEW means the catalog lacks it. The catalog's own MERGED table already folds "mint" into D038, "okie" into D037 and "nickel 4-2-5" into D016; this section says where college asks for more than that.

### 3.1 Fronts

- Four-three over and under: the line shifts toward the tight end's side (over) or away from it (under). An even four-three has two tackles over the guards and no nose tackle. SRC-SECONDARY (4-3_defense, for the over, under and even forms); the direction of each shift is UNVERIFIED. Catalog: over D035, under D036 SAME; even front VARIANT of D004, kept only if C2.3 wants a front with no nose.
- Three-four: a nose over the center, two ends, four linebackers; played two-gap (each lineman holds two gaps, the linebackers run free) or one-gap (each man owns one gap). Few teams are purely one or the other. It grew from the five-two Oklahoma defense of the 1940s. SRC-SECONDARY (3-4_defense). Catalog: D037, D047, D048 SAME.
- Four-two-five as the base defense: four linemen, two linebackers, five defensive backs. The fifth back is a hybrid of safety and linebacker who covers a slot receiver and tackles on runs. TCU made it its base set with three safeties, and it proved a good answer to the spread offenses. SRC-SECONDARY (Nickel_defense). Catalog: NEW as a base front. The catalog's nickel calls are pass calls from a nickel body, and its MERGED table folds "nickel 4-2-5" into a cover 2 call (D016). In college the 4-2-5 is the first-and-ten defense against run and pass alike, so it needs a front of its own.
- Three-three-five: three linemen, three linebackers, five backs, usually three safeties. In the stack form each linebacker stands behind a lineman, so the offense cannot see who rushes. SRC-SECONDARY for the body (Nickel_defense); UNVERIFIED for the stack and the three-safety use. Catalog: NEW.
- Three-two-six dime: six defensive backs, three linemen, two linebackers, built for spread offenses. The common dime has four linemen and one linebacker; both are weak against the run. SRC-SECONDARY (Dime_defense). Catalog: VARIANT of D028 and D029, which assume the common dime body.
- Tite front (also called mint): a three-four with the nose over the center and both ends inside the tackles, closing the inside gaps so runs must bounce wide. It was built against one-back spread teams. UNVERIFIED (one search result; the coaching pages are barred). Catalog: D038 SAME; "mint" already merged into it. A second source is needed before C2.3 writes its description.
- Mug look: two linebackers stand in the gaps beside the center before the snap; at the snap some rush and some drop, so the blockers cannot know who comes. UNVERIFIED. Catalog: VARIANT of D053 (the double A-gap blitz is the rush; the mug look is the disguise it comes from). Merge into D053 if the model has no fake rush.
- Load front: three or more linemen set to one side of the center, the heavy side toward the run. UNVERIFIED. Catalog: NEW. Low value; C2.3 may leave it out.
- Bear front and the forty-six: six men on the line and eight in the box, best against two backs and two receivers. It is now rare in college because offenses spread out. SRC-SECONDARY (46_defense). Catalog: D003 and D039 SAME; one concept under two names.
- Five-two: five linemen and two linebackers, an old answer to the option. SRC-SECONDARY (5-2_defense). Catalog: D040 SAME. The "okie" three-four against the option is VARIANT of D037: its men are set to take the dive and the quarterback by assignment, not to rush the passer (UNVERIFIED).
- Goal line and short yardage: six to eight men near the line, one deep back or none. Catalog: D001, D002, D031 to D033 SAME. No college rule changes them.

Truly different fronts for the game: even, over and under four-three; two-gap and one-gap three-four; tite; four-two-five; three-three-five; three-two-six; bear; five-two; goal line. "Nickel" is one name for two different calls in college: the base 4-2-5 against the run, and a pass call that takes off a linebacker. They are one body of men but two calls.

### 3.2 Coverages and the two sides of the field

- The wide side and the short side. College hash marks are 60 feet from each sideline (RB26 1-2-1-j); the NFL's are 70 feet 9 inches (NFL26 3-11-7). The field is 160 feet wide. With the ball on a college hash, the short side ("the boundary") is 20 yards and the wide side ("the field") about 33 yards. In the NFL the two sides are about 23.6 and 29.75 yards. The ball in the middle has no short side. SRC-OFFICIAL for the distances; the arithmetic is the lead's.
- What the sides change: college defenses set their coverage by the side. Cover 6 is the standard case: quarters on the wide side and halves (cover 2) on the short side. The short-side corner plays close at about 5 to 7 yards and the short-side safety deep at about 12 to 15. The wide side is soft in the flat. SRC-SECONDARY (Zone_defense_in_gridiron_football, its cover 6 part; the addresses Cover_0 to Cover_6 all lead there). The short-side corner usually plays tighter with less help, and the wide-side corner plays off with more help (UNVERIFIED). Reverse cover 6, with quarters to the short side, is UNVERIFIED and NEW. This settles nothing for CQ-15; it says only that real college defenses use the sides, so the question matters.
- Cover 0: man on every receiver, no deep helper, an extra rusher. SRC-SECONDARY. Catalog: D011 is "cover zero blitz"; pure cover 0 without the full rush is a VARIANT. Merge if C2.3 keeps cover 0 only as a blitz.
- Cover 1: man on every receiver with one deep safety free. The robber form keeps the other safety shallow to read the quarterback's eyes (UNVERIFIED). SRC-SECONDARY for the base. Catalog: D018, D072 SAME. "Cover 7" has two meanings in the sources: a flexible cover 1 on the Wikipedia page, and a short-side form of cover 6 in coaches' talk (UNVERIFIED). The game should not use the name.
- Cover 2 and two-man: two deep safeties each on a half, the corners low. It is strong against short passes, open in the middle between the safeties, and weak in run support. Two-man keeps the two deep halves and plays man underneath. Tampa 2 sends the middle linebacker deep down the middle. SRC-SECONDARY. Catalog: D016, D073, D021, D088, D089 SAME.
- Cover 3: three deep thirds and four underneath. It is good against runs and long passes, soft against short throws to the outside, and easy to read. Its forms are sky (the safety rolls to the flat), cloud (the corner takes the flat), buzz (a safety drops to the hook) and match (the zone men lock on vertical routes). SRC-SECONDARY for the base; UNVERIFIED for the forms. Catalog: D017, D067 to D070, D091 SAME.
- Cover 4 or quarters: four deep defenders, with the safeties free to help on runs. It is weak against short throws under them. In the pattern-matched form each deep man takes the receiver who comes vertical into his zone; in college the safety reads the second receiver from the sideline (UNVERIFIED). SRC-SECONDARY for the base. Catalog: D022, D077, D027, D092, D083 SAME.
- Cover 9: no allowed source says what it is. The catalog's own description of D078 (man on one side, four deep on the other) is UNVERIFIED. C2.3 either finds a source or drops the name.
- Bracket and double coverage: two defenders on one receiver. Catalog: D081, D026 SAME.
- Three deep before the snap: from a three-three-five, three safeties show cover 3, then one or two rotate at the snap into cover 2, quarters or cover 1. UNVERIFIED. Catalog: the rotation is D082 and D079 (SAME); the three-high starting look is NEW.
- Prevent: deep backs, few rushers, used late when ahead. SRC-SECONDARY (Prevent_defense). Catalog: D024 SAME.

### 3.3 Pressures

- Zone blitz or fire zone: five or more rush while a lineman drops into coverage. It is played behind a cover 1, 2 or 3 shell. It began in 1971 (Bill Arnsparger) and is safer than a man blitz because zone stays behind the rush. SRC-SECONDARY (Zone_blitz). Catalog: D010 and D057 SAME, one concept under two names.
- Simulated pressure (four rush, but not the usual four), creeper (a rusher from an unexpected spot while a usual rusher drops), corner and safety blitzes, overload to one side, delayed blitz: UNVERIFIED as definitions. Catalog: D059, D060, D013, D012, D058, D061 SAME.
- Stunts and twists: two rushers trade paths, or one loops behind another; weak against a run. SRC-SECONDARY (Stunt_(gridiron_football)). Catalog: D064, D065 SAME.

### 3.4 Defending the option

- The option has three jobs for the defense: the dive, the quarterback and the pitch. One defender is left unblocked and read. SRC-SECONDARY (Triple_option, Option_offense, Read_option).
- Assignment football: before the snap, the call gives one man the dive, one the quarterback and one the pitch, and each keeps his job whatever the offense does. UNVERIFIED as a coaching method. Catalog: the three jobs are three separate calls (D050 quarterback contain, D051 pitch assignment, D052 scrape exchange). One call that sets all three is a VARIANT of them together.
- Against the read: the read man may squeeze (close on the back so the quarterback must keep, with a linebacker scraping over the top to take him), slow-play (stay in the quarterback's view and wait), or charge the mesh (hit the exchange point at once). The end and a linebacker may also exchange jobs after the snap. UNVERIFIED. Catalog: scrape D052 SAME; squeeze, slow play and mesh charge NEW as small tags on a call. Gap exchange is a VARIANT of D052.
- The alley player: a safety or linebacker who fills the space between the tackle and the slot receiver and takes what bounces out. UNVERIFIED. NEW as a role.
- Against the service academies' option: every job set before the snap, and the pitch man always kept outside. A three-safety structure was named in a clinic listing that could not be read (UNVERIFIED).
- What the 2026 rule changes for this defense: blocking below the waist is barred outside the tackle box (section 1). A defender in the alley or on the pitch can no longer be cut down there. So the pitch player and the alley player should stop more option plays than they did in the cut-block era. This is the lead's reading of RB26 9-1-6, not a measured number.

### 3.5 Against the run-pass option and tempo

- The run-pass option puts one defender in conflict: the man between the tackle and the slot receiver (the apex or overhang player). Linemen may block three yards downfield before a pass in college, one in the NFL (section 1). The play spread through college football because of that rule. SRC-SECONDARY for the spread (Triple_option, Run-pass_option); SRC-OFFICIAL for the rule. Wikipedia dates the change to 2009; the rule's history was not checked in an older rule book.
- The conflict defender's rule: before the snap the call tells him to play the run first or the pass first. UNVERIFIED. Catalog: NEW, as a flag on any call.
- Against tempo: a simple base call the defense can always line up in, and a word that sends every man back to it. UNVERIFIED. Catalog: NEW ("tempo check").
- The substitution rule. When the offense sends in substitutes, the officials do not let the ball be snapped until the defense has had its chance to substitute. The offense may not rush to the line to catch it changing. A defense slow to react is fined 5 yards (RB26 3-5-2-e). The defense may briefly keep more than eleven men on the field while it guesses the formation, but not at the snap (RB26 3-5-3-b). The officials' guidance in the book's preface says the officials work this process every time the offense substitutes, even into the huddle. College holds it the whole game; the NFL holds the snap the same way only before the two-minute warning of each half (NFL26 5-2-10). SRC-OFFICIAL. In the game: a hurry-up with the same eleven leaves the defense with the men it has; any change of personnel gives the defense its packages back (CR-73, college-05 section 10.2).
- Calls from the sideline: the coordinator signals the call, and a fast offense leaves less time for it. A matter for the menus, not a play (UNVERIFIED).

### 3.6 The position words the calls use

Nickel (the fifth defensive back) and dime (the sixth) are SRC-SECONDARY (Nickel_defense, Dime_defense). Sam, Mike and Will are the strong-side, middle and weak-side linebackers (4-3_defense). Free safety and strong safety are SRC-SECONDARY too (3-4_defense). Jack, an edge rusher in a three-four, is SRC-SECONDARY (3-4_defense). The hybrid names star, spur, rover, bandit and money differ from school to school (UNVERIFIED). The game names a role by what it does in each call ("the hybrid back over the slot"). The position list stays the real one of rule 0.40 and college-03, so the player never has to learn a school's private words.

## 4. Special teams, tries and trick plays

Sources: the 2026 NCAA book (SRC-OFFICIAL, RB26 rule-section-article; the parts in `work\c11\parts\`) and the 2026 NFL book (NFL26). Wikipedia's pages are SRC-SECONDARY at https://en.wikipedia.org/wiki/<page>, read 2026-12-11. Gridiron Strategies articles are cited "GS" with their addresses (SRC-SECONDARY, read 2026-12-11; section 2 says why the site is used). Glazier Clinics and Scouting Academy reserve their rights, so nothing of theirs is used.

A finding for C2.3 first. The inherited catalog's LEFT_OUT table leaves out the sky kick, the surprise onside kick and the kick-off fair catch for NFL 2026 reasons: the landing zone, the declared onside kick, and coverage that may not move. It labels those rules "RB26", but they are NFL rules. None of them holds in college, so all three are legal college plays (4.1). The whole LEFT_OUT table must be checked against the college book.

### 4.1 Kick-offs

The college rules (all SRC-OFFICIAL):

- The kick-off is from the kicking team's 35, and the receivers line up 10 yards away. A free kick after a safety is from the 20 (RB26 6-1-1).
- A kick-off that touches the ground in the end zone untouched, or is downed there, is a touchback at the 25 (RB26 6-1-7-b, 8-6-2).
- A fair catch of a free kick behind the receivers' 25 gives them the ball at the 25 (RB26 6-5-1-a).
- A free kick driven into the ground once that then rises keeps the receivers' right to a fair catch and their protection (RB26 6-4-1-f).
- The kicking team may not touch the ball until it has gone 10 yards or a receiver has touched it (RB26 6-1-3).
- At least four kickers must stand on each side of the kicker (RB26 6-1-2-c-3).
- A kick out of bounds untouched lets the receivers take the ball 30 yards past the kicking line, or have a re-kick from 5 yards back (RB26 6-2-1).
- A wedge of two receivers shoulder to shoulder is a 15-yard foul, except against an obvious onside kick (RB26 6-1-10).
- No rule makes a team announce an onside kick (Rule 6 read whole).
- College has no landing zone and no set-up zone. The NFL's 2026 kick-off has both, with a touchback at the 35 (NFL26 6-1, 6-2; CR-36 to CR-40).

The plays:

- Deep kick: kicked as far as possible. At the 35 most kicks reach the goal line, and the returner downs it for the 25 or runs it out. Catalog: VARIANT of K001 (the college spots and no landing zone).
- Short kick and squib kick: a kick to the middle of the field, and a low kick bouncing along the ground. A squib that rolls out of bounds untouched is a foul by the kickers (RB26 6-2-1), a small risk worth modelling. Catalog: K002 and K003 SAME as concepts.
- Sky kick: a very high, short kick that comes down around the receivers' 25 to 35 with the coverage under it. It forces a fair catch or a fight for the ball. Coaches tell returners to fair-catch every high short kick. SRC-SECONDARY (GS, https://gridironstrategies.com/article/point-counterpoint-strategies-for-the-onside-kick); legal by RB26 6-4-1. Catalog: NEW. The NFL catalog left it out under the NFL's 2026 kick-off.
- Pooch kick-off to a corner: a short high kick to a side, away from the returner. Catalog: VARIANT of K002 with a direction; one call with a side is enough. UNVERIFIED as a separate name.
- Onside kicks. The bouncing kick hits the ground early and hops high about 10 to 15 yards out. The end-over-end kick is aimed at one front-row receiver so it touches him and becomes live. The surprise onside kick comes from a normal kick-off line, against no hands team. In the NFL, surprise onside kicks were recovered about 60 percent of the time from 2001 to 2010, expected ones under 20 percent; these are NFL numbers, not college ones. SRC-SECONDARY (Onside_kick). College needs no announcement, so the surprise kick is legal in any quarter. Catalog: K004 VARIANT; the surprise kick is NEW (left out under the NFL rule).
- The receivers' answers: the hands team, of big receivers and tight ends in front and sure-handed men behind (SRC-SECONDARY, GS onside article above), and the fair catch of an onside kick. A fair catch is valid on a kick-off, so a receiver may signal one on an onside kick, and the kickers may not touch him (RB26 6-5-1-a, 6-4-1). Catalog: the hands team is K004's receiving side; the fair catch of a kick-off is NEW (left out under the NFL rule).
- The return choices: run it out of the end zone, down it for the 25, fair-catch it behind the 25 for the 25, or fair-catch it farther out at the spot. Catalog: NEW as the kick-off return's choice; K032 Fair Catch exists for punts.
- Free kick after a safety: a punt, drop kick or place kick from the 20. College allows a tee for it (RB26 2-16-4-c); the NFL's safety kick has no tee (SRC-SECONDARY, Kickoff_(gridiron_football)). Catalog: VARIANT of K027.

### 4.2 Punts

The college rules (SRC-OFFICIAL):

- A scrimmage kick formation needs the kicker 10 yards back, or a holder and kicker 7 yards back, with nobody in the snapper's frame or in the clear path to the kicker (RB26 2-16-10).
- In it, the snapper and two linemen on each side, inside the tackle box, may wear any numbers and stay ineligible (RB26 7-1-4-a-5).
- College has no rule of seven men on the line; a lineman is any player legally on the line (RB26 2-27-4-a).
- The protection for roughing the kicker ends when he carries the ball outside the tackle box or is more than 5 yards behind his spot at the snap (RB26 9-1-16-a-4). In the NFL it ends on a quick kick, or when the kicker carries the ball outside the pocket (NFL26 12-2-12).
- The kicker's whole body and the ball must stay behind the line; past it, the kick is illegal (RB26 6-3-10-c).
- A touchback on a punt is at the 20, not the 25 (RB26 8-6-2).
- A punt that does not cross the line is live for both teams (RB26 6-3-1).

The plays:

- Spread punt: a normal tight line, two wings and two gunners wide, the punter about 14 yards back, and four men released to cover at the snap instead of two. College teams use it because their linemen may leave before the kick. SRC-SECONDARY (GS, https://gridironstrategies.com/article/schemes-and-techniques-for-success-with-the-spread-punt and https://gridironstrategies.com/article/the-spread-punt-for-better-coverage-and-simpler-protection). Catalog: K011 is the punt; the formation is NEW as a protection setting.
- Shield punt: wide splits on the line and three blockers in a wall in front of the punter, so every lineman can cover at once. UNVERIFIED (the coaching pages reserve their rights). The inherited catalog's MERGED table folds "spread punt" and "shield punt" into K011. College asks for one setting with two values that changes the protection, the coverage and the chance of a block, not two plays.
- Rugby or rollout punt: the punter runs to one side before he kicks, to aim at the sideline, make the ball bounce, and escape the rush. It is increasingly common in college and the NFL. SRC-SECONDARY (Punt_(gridiron_football)). In college the punter loses his roughing protection once he runs outside the tackle box (RB26 9-1-16-a-4). Catalog: VARIANT of K013.
- Pin punt, coffin corner and directional punt: aimed out of bounds near the goal line or toward the sideline. SRC-SECONDARY (Punt_(gridiron_football)). Catalog: K012 SAME; the directional punt is a target on K011 or K012, not a play.
- Tight punt: K014 SAME.
- Quick kick: a punt from a normal formation on an early down, when the defense does not expect it. SRC-SECONDARY (Quick_kick). The roughing protection applies only when it is obvious that a kick will be made (RB26 9-1-16), so a quick kicker may have none; that is the lead's reading. Catalog: NEW (left out); low value, rare today.
- Fake punts: the punter or an up-back runs or throws. SRC-SECONDARY (Fake_punt). A college rule only: when a potential kicker simulates a kick by throwing the ball high and deep, contact on it is not pass interference (RB26 7-3-8, item 4). A hide-out or simulated substitution to set up a fake is a 15-yard foul (RB26 9-2-2-b). Catalog: K015 SAME; K016 VARIANT (that pass-interference exception).
- Punt block, punt return, punt safe: K033, K031, K034 SAME. A blocked punt behind the line is live for both teams (RB26 6-3-1-a).

### 4.3 Field goals and the fair-catch kick

- Field goal: holder and kicker at least 7 yards back (RB26 2-16-10-a). After a miss untouched beyond the line, the receivers snap at the previous spot (the line of scrimmage), or at their 20 if it was inside the 20 (RB26 8-4-2-b-1). The NFL gives them the spot of the kick, about 7 yards farther back (NFL26 11-4-2). No tee or device for a scrimmage place kick (RB26 6-3-10-d). Catalog: VARIANT of K021 (CR-33 holds it).
- The wide hash marks give a kick from the hash a sharper angle than in the NFL (section 1). The angle's effect on the make rate is UNVERIFIED and is for C5.4.
- Fair-catch kick (new in the 2026 book). After a completed or awarded fair catch, the receivers' head coach may choose, before the ready-for-play signal, a place kick with a holder and no tee, or a drop kick, from the spot of the catch. The defense lines up 10 yards away and cannot rush. A make scores three points. The play clock is 25 seconds, and the game clock starts when the ball is kicked. If time runs out on the catch, the half gets one untimed kick (RB26 2-16-11, 6-5-1-e; CR-35). It is allowed at any time of the game. Wikipedia counts 28 college attempts of all eras with 16 made, and the first since the 2026 return, a Division III miss from 40 yards on 2026-09-12, then a 39-yard make on 2026-10-31. SRC-SECONDARY (Fair_catch_kick). Catalog: VARIANT of K025, which the NFL game offers only late in a half.
- Drop-kick field goal: legal and almost never used. Catalog: left out; keep it out.
- Fake field goals: the holder runs or throws (SRC-SECONDARY, Trick_play). The formation rules and the hide-out foul apply as for fake punts. A holder who fakes being roughed commits a foul (RB26 9-1-16-b). Catalog: K022, K023 SAME.
- Blocks: K035, K036 SAME. Three defenders may not lock together to push one blocker on a place kick (RB26 6-3-14-b).

### 4.4 The try and the two-point plays

- The try is a scrimmage down from the 3, the ball anywhere between the hash marks the offense chooses (RB26 8-3-2-c). A kick scores 1, any touchdown play 2. The defense scores 2 on a return (RB26 8-1-1, 8-3-4). An offensive fumble on the try recovered by a teammate other than the fumbler ends it (RB26 8-3-2-d-5). After a touchdown on the last play of the game, no try is played unless it could change the result (RB26 8-3-2-a, CR-32). From the second overtime a touchdown must be followed by a two-point try; from the third, each turn is a single two-point play (CR-01 to CR-10).
- The extra-point kick is about a 20-yard kick: 3 yards to the goal line, 7 to the holder, 10 to the goal posts. That is the lead's arithmetic. Catalog: VARIANT of K024.
- Success: two-point tries succeed about 40 to 55 percent of the time in general estimates, and the kick almost always. SRC-SECONDARY (Two-point_conversion_(gridiron_football)). The college numbers are in section 7.
- Swinging gate: the line, all but the center, shifts to one side, with the holder and a back or two on the other side. The offense may run, throw a quick screen, or shift back to a kick. SMU and Oregon used it on tries. SRC-SECONDARY (Swinging_gate). It is legal in college with five linemen numbered 50 to 79 on the line and at most four backs (RB26 7-1-4); that is the lead's reading. Catalog: K026 SAME on a try; NEW as a play on an ordinary down.
- The common two-point plays: the sneak, power, counter, jet sweep, option and the quick passes (slant, fade to the pylon, the rub, the boot). UNVERIFIED as a list. Catalog: the existing goal-line plays; nothing new.
- Famous two-point tricks: the Statue of Liberty won the 2007 Fiesta Bowl, and a throwback to the quarterback (the "special" kind) was run in college too. SRC-SECONDARY (Statue_of_Liberty_play, Trick_play).

### 4.5 Trick plays, legal and not

Legal, with their catalog rows:

- Flea flicker: a hand-off, then a pitch back to the quarterback, who throws deep. Its forms add a reverse, or a receiver's lateral back to the quarterback. O138 SAME. SRC-SECONDARY (Flea_flicker, Trick_play).
- Double pass and halfback pass: O140, O139 SAME. Only one forward pass a down, from behind the line (RB26 7-3-2). SRC-SECONDARY (Double_pass).
- Reverse, double reverse, end-around: O016, O014 SAME; the double reverse is a VARIANT of O016. A hand-off forward is legal only to a back behind the line, or to a lineman who has turned and is 2 yards back (RB26 7-1-6).
- Hook and lateral: O142 SAME. Laterals may be thrown at any time, any number of them (RB26 7-2-1). SRC-SECONDARY (Hook_and_ladder_play).
- Statue of Liberty: O143 SAME.
- Throwback to the quarterback, reverse pass: O141, O147 SAME. The quarterback must be an eligible receiver, a back or end numbered outside 50 to 79 (RB26 7-3-3).
- Fake spike: O154 SAME. A real spike must come at once after the snap (RB26 7-3-2-f).
- Wildcat: a direct snap to a back or receiver, the quarterback split wide. College teams were among the first to use it. SRC-SECONDARY (Wildcat_formation). O162, O163 SAME. A defensive tackle as the wildcat runner is legal. If he wears a number from 50 to 79 he is an ineligible back: he may run or throw, but he may not catch a forward pass (RB26 7-3-3). If he wears a number outside 50 to 79 he is eligible (CR-60). A VARIANT of O162.
- Tackle-eligible pass: a lineman may become eligible only by wearing an eligible number, and every eligible player must still meet the formation rule. In a scrimmage kick formation the 2-by-2 exception lets a big man line up as an end. SRC-OFFICIAL (RB26 1-4-2, 7-1-4-a-5). A 2015 bowl game saw a very big tackle score a touchdown on such a pass. SRC-SECONDARY (Tackle-eligible_play). Catalog: NEW, low value.
- The lineman-around hand-off: a guard pulls back 2 yards behind the line, turns, and takes a forward hand-off (RB26 7-1-6-b). Catalog: NEW, low value.
- Late laterals on the last play: O156 SAME.
- Victory formation pass: O155 SAME, as long as no knee is faked.

Not legal in college; never built as plays:

- Fumblerooski: the quarterback leaves the ball on the ground for a lineman. It was banned after 1992 (SRC-SECONDARY, Fumblerooski). Today it is a planned loose ball near the snapper: 5 yards and loss of down (RB26 7-1-7).
- Hide-out and fake substitution: 15 yards (RB26 9-2-2-b).
- Fake kneel: the ball is dead when the carrier fakes putting a knee down (RB26 4-1-3-o).
- Fake slide: the ball is dead when the carrier starts or fakes a feet-first slide (RB26 4-1-3-r). This matters for the quarterback-run model, not as a play.
- The "bouncerooski", a planned backward pass bounced off the ground away from the snapper, is not covered by a ruling. 7-1-7 names only the area near the snapper. UNVERIFIED; leave it out.

### 4.6 The packages the model game's playbook descriptions name

These are described as football concepts only, from the lead's private notes on the model game's playbook pages (section 5).

- Two-quarterback looks: a second passer lines up wide and the first takes the snap. SAME as O163 in effect.
- Linemen split out wide: the unbalanced alignment of the swinging gate, legal with five numbered linemen and four backs.
- A defensive lineman taking the snap or leading as a blocker in short yardage: a "jumbo" personnel package, not a play. Legal under the numbering rules above. NEW as a package.

## 5. The model game's playbook families, as football concepts

Rule 0.20 asks for every play of the leading commercial game as a football concept, and its names, numbers, ratings and texts are never copied. This section rests on three things:

- The model's own feature pages, as read in C1.3a and summed up in `spec\CFB27_FEATURE_RESEARCH.part01.md` section 3 item 6 and part02 CF-66 to CF-70 (SRC-OFFICIAL there, tags kept).
- The lead's private notes from the list of playbooks on collegefootball.gg (https://collegefootball.gg/playbooks/), read once as a person in the built-in browser on 2026-12-11. That site's robots file shuts out this vendor's crawlers, so nothing was saved and no script reads it. The notes stay in the gitignored `work\c13b\notes\`. SRC-SECONDARY.
- Sections 2 to 4 of this file for the real concepts.

Only kinds and counts are taken from the model. Every name below is a real football term or the game's own.

### 5.1 Offensive style playbooks

- The model has eleven offensive "style" playbooks that belong to no team (CF-66). The fan site's list agrees: air raid, a fast-tempo spread, multiple, option, pistol, power spread, pro style, run and shoot, spread, spread option, and veer and shoot. It has no wing-T and no wishbone. SRC-SECONDARY (notes above), matching CF-66's SRC-OFFICIAL count.
- Each is a real system of section 2:
  - air raid: 2.7;
  - tempo spread: 2.6 and 2.7 (the game's own name; the model's nickname is not used);
  - multiple: 2.7;
  - option: the flexbone triple option, 2.1;
  - pistol: 2.3;
  - power spread: 2.7;
  - pro style: 2.7;
  - run and shoot: 2.7;
  - spread: 2.7;
  - spread option: 2.3;
  - veer and shoot: 2.7.
- Correction to college-05 section 5. Its list of twelve has the wing-T but no wishbone; the model has neither. Rule 0.20 asks for every real system. The wing-T (2.2) and the wishbone (2.2) are real college systems, alive below the FBS, and the game holds every level. So the recommendation for C2.3 is thirteen offensive styles: the eleven, the wing-T and the wishbone. The split-T stays a single play (O164), not a style.
- What a style needs in the game: a run and pass share, its core concepts (section 2), its formations, its tempo, and whether its receivers use wide splits. Published shares exist only for the air raid (65 to 75 percent passes) and the academies' flexbone (83 to 89 percent runs; section 2.1 and 7). The other shares are C5.4's to measure, or UNVERIFIED defaults.

### 5.2 Defensive style playbooks

- The model has six defensive styles: man, man pressure, two-deep shell, zone, zone pressure and multiple. It has 31 defensive books, and each of its 138 teams is mapped to one (CF-66, SRC-OFFICIAL).
- The fan site lists 32 entries, named by front and style. The fronts are 3-2-6, 3-3-5, 3-4, 4-2-5 and 4-3, each played as man, man pressure, shell, zone and zone pressure. The 3-3-5 adds three-high and tite forms; the 3-4 and 4-3 add a multiple form; the 4-3 adds press quarters. There is one multiple book too. SRC-SECONDARY (notes above). The count differs from the model's 31 by one; that does not matter, because the game takes the structure, not the count.
- The structure as concepts: a defensive playbook is a front family (section 3.1: the four-three, three-four, four-two-five, three-three-five and three-two-six, with the tite and three-high forms) together with a coverage style (the six). Both are real football ideas. So the recommendation for C2.3 is that a team's defense is two values, a front family and a coverage style, with the play list built from them. That replaces "about ten" defensive styles in college-05 section 5.
- The style words in plain football terms: man is cover 1 and cover 0; man pressure is man with a blitz; two-deep shell is the cover 2 family; zone is cover 3 and quarters; zone pressure is the fire zone; multiple shows several fronts and coverages from one personnel group (section 3).

### 5.3 The model's named concepts and where they are

Each concept below is CF-67, CF-68 or section 3 item 6 of the feature research (SRC-OFFICIAL there), with this file's section and the catalog verdict.

- Power, counter, trap, wham and duo: O002 and O050, O003, O007, O057 and O060, SAME.
- The veer's forms and the midline: 2.1.
- Read runs from jet motion and from a toss: 2.3. The jet form is a VARIANT of O128 and O136. The toss form, a back on a toss path while the quarterback reads the edge for an inside keep, is a VARIANT of O065 (UNVERIFIED as a description).
- "Counter bash": a counter-blocked read with the back's and the quarterback's usual roles swapped. VARIANT of O129. UNVERIFIED; the coaching page reserves its rights.
- Veer reads, pop passes and sprint-out options: 2.1, 2.5, and the sprint-out shovel of 2.3. A sprint-out with a keep-or-throw read is a VARIANT of O119.
- Designed quarterback runs: 2.9.
- Run-pass options read off an outside defender: 2.5.
- Option routes that read leverage and the safeties: the choice route, the seam read and the back's option route (2.7).
- Chip blocks and double motion: settings before the snap (CF-69; 2.9), not plays.
- The quarterback sneak: O046 SAME. CF-67 says the push from behind is a foul in college; the book says otherwise. Pushing the ball carrier or the pile is legal, and only grasping, pulling or lifting him is a foul (RB26 9-3-2-b and its approved ruling 9-3-2-I, SRC-OFFICIAL). So O051 Sneak Push is a legal college play (SAME). CF-67 gets a C1.3b correction note.
- The swinging-gate family (screens, jet touch passes, fakes, two-quarterback and wildcat looks, linemen split out): 4.4 and 4.6.
- A wildcat with a defensive tackle taking the snap: 4.5.
- A pistol wingback family for the triple option and quick passes: VARIANT of O125, in a pistol setting with a wingback (2.3).
- A power I with two defensive linemen as lead blockers: the jumbo package of 4.6.
- An unbalanced trips with an off-ball tight end: the unbalanced setting and the trips alignment (2.9).
- Wide stack sets of the veer and shoot: the wide-splits setting and the stack alignment (2.7, 2.9).
- Defensive fronts and coverages:
  - 3-4 tite: D038.
  - 3-3-5 with a standing edge: the 3-3-5, NEW.
  - Mug fronts: VARIANT of D053.
  - Load fronts: NEW.
  - Dime with one linebacker: D028 and D029.
  - Under fronts: D036.
  - Four-safety dime: VARIANT of D028 and D029 (3.1).
  - Bracket on the top receiver: D081.
  - Zone presets that do not match: a "pure zone" tag on D022, D025 and D078.
  - Press quarters: D092.
- Gadget packages and jet touch passes: 4.5; O144 SAME.

### 5.4 What is never taken

The model's play names, formation names, playbook names, ratings, numbers of plays, art and texts are never taken. The game names its playbooks with plain football words, and its own words where the model uses a nickname. Rule 0.25's descriptions are written new in C5.6. Nothing in this file quotes the model or the fan site.

Continued in part 03.
