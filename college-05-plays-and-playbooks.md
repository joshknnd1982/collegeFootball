# college-05: college plays and playbooks (rule r6; standing rules 0.20 and 0.25)

Written 2026-11-13 in the planning session. This is the plan for the plays, not the research itself: session C1.3b (college-07) does the research from coaching sources and the model game's playbook lists and writes `spec\COLLEGE_PLAYS_RESEARCH.md`; C2.3 designs; phase CP5 builds.

Status 2026-12-11 (C1.3b done): the research is `spec\COLLEGE_PLAYS_RESEARCH.part01.md` to `part03.md` (D-1045), the authority on college plays for C2.3. The notes marked "C1.3b:" below correct this plan from it.

## 1. What the rules ask

- r6: replace NFL plays with college football plays.
- Rule 0.20 (every football game of the owner's): every real play of the sport and every play of the best-known commercial game of the sport, as football concepts, in the default mode, never a subset. For this game the commercial game is EA Sports College Football 27. Its names, art, ratings and texts are never copied.
- Rule 0.25: every play, formation and call has a plain description of at most 35 words for a person who has never watched football, heard with one key (D), and the same texts make a plays guide in the repository.
- Rule 0.28: every play is found by the player; a "More" item holds all the others; no word promises what the game does not show.
- How it plays stays Jim Kitchen's way: short spoken menus read by number or letter, the same function keys, nothing a screen would be needed for.

## 2. What the NFL game already has (the base)

From college-01: 167 offense concepts, 92 defense calls and the special teams entries in `extras\plays\catalog.py`; outcome models for the pass, the run, the quarterback run, the option and the run-pass option in `model.py`; numbers calibrated to NFL play-by-play data in `model_data.py`; the computer's play calling in `calling.py`; seven playbook styles; menus with Right for a family's lists, M for More Plays, F favourites, A again, O formation and tempo, N find by name, W what the playbook would pick, R the receiver, L the blitzer, D the description.

"Replace" in r6 therefore means three things, not throwing the catalog away:

1. Add what college football has and the NFL game lacks or has thinly (section 3).
2. Remove or rename what is the NFL's only (very little: plays are football's; some names and a few formations).
3. Make the mix and the numbers college's: which plays teams call, how often, and what they gain (sections 5 and 6).

## 3. What college football adds

Each line is a family to research in full in C1.3b, with its real variants, tagged SRC-OFFICIAL (a coaching association's or a school's own teaching material), SRC-SECONDARY or UNVERIFIED.

### 3.1 Option football

- The triple option from under center (the flexbone of the service academies): the dive, the quarterback keep, the pitch; inside veer, outside veer, midline; the counter option; the rocket toss; the play-action passes that live off it.
- The wishbone and the wing-T (buck sweep, trap, waggle, belly) as playbooks of their own: rare in the FBS, alive at the lower levels the game will hold.
- Spread option: zone read, read option with a bubble or arrow behind it, inverted veer (power read), the speed option, the shovel option, the triple option from the shotgun.
- The pistol's version of all of these.
- The NFL game has `option_play` and an "Option" style; college needs the whole family with the three-way decision modelled: who the defense's read man takes decides give, keep or pitch.
- C1.3b: research sections 2.1 to 2.4 and 2.10. Every form above is studied. The model's coin-flip reads become reads of one named defender (the dive key, then the pitch key), with the defense's call (squeeze, scrape, slow play, mesh charge, assignment) moving him (D-1048). No cut block outside the tackle box (RB26 9-1-6), so the option model must not assume the perimeter men are cut. The trap and load options are UNVERIFIED as plays of their own. The academies run on 83 to 89 percent of plays (research 7.4).

### 3.2 Run-pass options

- First-level, second-level and third-level reads: the quarterback gives the ball or throws by what one named defender does.
- Why college has more: linemen may be 3 yards downfield on a pass (CR-53; the NFL allows 1). The play model's success and its "ineligible downfield" foul rate both follow that.
- The common pairs: inside zone with a bubble screen, with a slant or a glance route, with a stick route; power with a pop pass; the run with a "now" screen.
- C1.3b: research 2.5. Wikipedia dates the college rule that allows three yards to 2009. The pairs are mapped to the catalog: the arrow route, the counter with a bubble and the pass-pass option are NEW. The pop pass and the three levels of read are UNVERIFIED (no allowed source); C2.3 keeps the read as "which defender" only.

### 3.3 Tempo

- No-huddle as the normal way to play for many teams; the hurry-up; the "check with me" look at the sideline (the offense lines up, the play is changed from the sideline); the freeze or hard count; sugar huddle.
- What tempo does in a simulation: less time off the clock a play, more plays a game, a defense that cannot substitute (tired men, fewer special packages), a higher chance of a defensive substitution foul or a busted coverage, and a tired offense too when drives fail fast.
- The NFL game has O for formation and tempo. C2.3 designs tempo as a standing choice (huddle, no-huddle, hurry-up, slow it down) that stays until changed, said in one word in the play menu's prompt.
- C1.3b: research 2.6. The four standing choices hold. The sideline look is a VARIANT of no-huddle, and the hard count is SRC-SECONDARY. The names "check with me", sugar huddle and muddle huddle are UNVERIFIED: C2.3 folds them into the no-huddle or leaves them out (Q-1044). In college the defense may match a substitution all game; the NFL holds the snap for it only before the two-minute warning (NFL26 5-2-10).

### 3.4 Spread and passing systems

- The air raid (mesh, Y-cross, four verticals, Y-stick, shallow cross, the fast screens), the run and shoot (choice routes), the veer-and-shoot with its very wide splits and deep choice routes, the power spread, the pro style, the multiple offense.
- Screens of every kind: bubble, tunnel, slip, jailbreak, the swing.
- The quarterback as a runner by design: draw, power, counter, sweep. (The NFL game has QB runs: `qb_runs.py`.)
- Unbalanced lines, tackle-over, the swinging gate on a try, heavy sets with extra linemen (legal by number rules: CR-60).
- C1.3b: research 2.7 to 2.9. The systems are studied as styles. The veer and shoot's details are UNVERIFIED. The slip screen is NEW. A lineman numbered 50 to 79 can never report eligible in college (RB26 7-3-3-c, unlike NFL26 5-3-1), so an unbalanced line adds blockers, never a receiver.

### 3.5 Trick plays and special plays

- The flea flicker, the double pass, the reverse and double reverse, the halfback pass, the hook and lateral, the Statue of Liberty, the fumblerooski's legal cousins, the "Philly special" kind of reverse pass, the wildcat package.
- Fake punts and fake field goals (the NFL game has them), the swinging gate, the muddle huddle on a try.
- The late laterals on the last play of a game.
- C1.3b: research 4.5. Never built, because the college book bars them: the fumblerooski (RB26 7-1-7), the hide-out and fake substitution (9-2-2-b), the fake kneel (4-1-3-o) and the fake slide (4-1-3-r). The muddle huddle is UNVERIFIED. The tackle-eligible pass and the lineman-around are NEW and of low value. The wildcat with a defensive tackle is a VARIANT.

### 3.6 Defense

- Fronts and families: 4-3, 3-4, 4-2-5, 3-3-5 (and its three-high-safety looks), 3-2-6 dime, the "tite" and "mint" fronts made to stop the spread, the 46 or bear front against option teams, goal-line and short-yardage.
- Coverages: cover 0, 1, 2, 3, 4 (quarters), 6, 2-man, pattern-matching versions, bracket and double calls, the three-high rotations.
- Pressures: zone blitzes, simulated pressures (four rush but not the usual four), corner and safety blitzes, stunts and twists.
- Option defense as calls of their own: who takes the dive, the quarterback and the pitch (assignment football); "squeeze and scrape" against the zone read.
- Tempo defense: a simple call the defense can always get lined up in.
- C1.3b: research section 3. The 4-2-5 is a base front (NEW); the 3-3-5 is NEW; the 3-2-6 is a VARIANT of the dime. "Tite" and "mint" as one front has one source only. "Cover 7" is dropped as a name. Cover 9 needs a source or is dropped. The run-first or pass-first rule for the conflict defender and the tempo check are NEW.

### 3.7 Special teams

- The college kickoff (CR-36 to CR-40): deep, squib, sky kick, the pooch to the corner, onside kicks of several kinds, and on the return side the fair catch for the 25 (CR-38).
- The punt: the spread or "shield" punt formation, rugby-style rollout punts (very common in college), the coffin corner, the pooch punt by the quarterback, and the punt block or return call on the other side.
- The fair-catch kick (CR-35).
- C1.3b: research section 4. The inherited catalog leaves out the sky kick, the surprise onside kick and the kick-off fair catch for NFL reasons that do not hold in college (D-1050). The spread punt and the shield punt are one punt with a protection setting. A punt's touchback is at the 20 (RB26 8-6-2). A missed field goal returns to the previous spot (RB26 8-4-2-b-1); in the NFL it is the spot of the kick (NFL26 11-4-2).

## 4. Before the snap (features CF-69 to CF-72)

- Offense: audible to another play; hot route for one receiver; shift and motion (jet motion changes the run's numbers and tells the offense man or zone); protection (slide, max protect, name the blitzer); tempo; and the snap count (hard count to draw the defense offside, with the home crowd making it harder for the visitor: CF-61).
- Defense: show blitz or disguise; press or play off; shade inside or outside; double one receiver; spy the quarterback; adjust to motion; the two dials (gap discipline, aggression).
- Presets: up to ten saved sets of adjustments, each applied with one key.
- All of it must stay quick by ear: one short menu a side, each item one or two words, letters that never clash with T (rule 0.22) or D (rule 0.25). C2.3 writes the key table before anything is built and checks it against the master key list.

## 5. Playbooks

- One style playbook for each real system (CF-66): on offense air raid, fast spread, multiple, flexbone option, pistol, power spread, pro style, run and shoot, spread, spread option, veer and shoot, wing-T; on defense the families of 3.6 played as man, man pressure, shell, zone, zone pressure or multiple. The NFL game's seven styles become about twelve offensive and about ten defensive ones.
- C1.3b correction (research 5.1 and 5.2, D-1049): the model game's eleven offensive styles have an "option" style and no wing-T and no wishbone. This game takes thirteen: the eleven (its own name for the fast-tempo spread), the wing-T and the wishbone. A team's defense is two values: a front family (4-3, 3-4, 4-2-5, 3-3-5, 3-2-6, with tite and three-high forms) and a coverage style (man, man pressure, two-deep shell, zone, zone pressure, multiple), not "about ten" styles.
- Every team is mapped to an offensive and a defensive style from researched facts about what its coordinators run (college-03 section 4.4), in a data file (`team_styles.txt` exists in the NFL game). A team's playbook is its style's plays plus the formations that team is known for.
- The player may take any playbook for his team, and in a dynasty the playbook follows the coordinators he hires.
- Scheme fit: a roster recruited for one system plays another less well (a pocket passer in an option offense). C2.3 and C2.4c design this as one modest number per unit, never a hidden penalty: the depth chart says "fits your offense" or "does not".
- The computer's calling by style: an air raid team throws on first down; an academy runs the triple option 80 times in 100. The calling tables (`calling_data.py`) get one profile a style, each calibrated to real play-calling shares.

## 6. The numbers: calibrating to college football

- The NFL game's models were fitted to public NFL play-by-play data. College football is a different game in its numbers: more plays a game, more points, more big plays, more turnovers by young quarterbacks, a far wider gap between the best and the worst team, worse kicking (shorter field-goal range, more misses, more missed extra points even from the 3), more penalties, and option teams that live on four yards a carry.
- Source: public college play-by-play data. CollegeFootballData's play-by-play is the known free source (its terms allow analysis and private caching: college-03 section 4.2; the calibration publishes only the fitted numbers, never the data). C1.3b names the tables, the seasons and the size, and what a free key allows.
- C1.3b (research section 7, D-1046): free copies of college play-by-play exist (FBS and FCS, ESPN's feed from 2004, CollegeFootballData's from 2014, the NCAA site's from 2013), but each carries its source's bar on collecting or re-publishing, so none is used. The clean route is CollegeFootballData with the owner's own key (raw plays from 2001; 1,000 calls a month), asked again as Q-1043; the owner said "Not now" (2026-12-11). Division II, Division III and the NAIA have no public play-by-play: their numbers are scaled from FCS and the game says so. No national averages were collected from an allowed site. Without a key, C5.4 fits the published rates and states its defaults.
- Targets to fit, per level where the data reaches: plays a game, points a game, yards a play by play type, completion rate, sack rate, interception and fumble rates, explosive-play rate, third-down and fourth-down conversion by distance, field-goal make rate by distance, punt net yards, kickoff return and touchback and fair-catch shares, penalties a game by kind, and the spread of scores between unequal teams.
- The talent gap: the models take both units' ratings; a top-five team against an FCS team must usually win by 40, and sometimes lose. C5.4 fits the "mismatch curve" on real results between rated tiers; this matters more than any single play number, because a dynasty is mostly unequal games.
- The method is the NFL game's: a probe script that prints every model number beside its target, sweeps in parallel, 10,000-game measurements, and a fresh reviewer who measures the distributions, not only the means (MODEL_GUIDE observed results, SX.10b and SX.8b).

## 7. Descriptions and the guide

- Every new play, formation, defense, adjustment and tempo gets its description row in the master text table (`spec\strings_nx.tsv`, renamed in C0.2), with the three checks of rule 0.25: one for every choice, at most 35 words, and no football word that the sentence or the glossary does not explain.
- The glossary help (F7) gains the college words: option, read, pitch, mesh, tempo, targeting, redshirt and so on.
- `game\PLAYS_GUIDE.md` is generated again by `make_docs.py`.
- Writing about 250 new short texts is a one-pass job for the everyday model once the catalog states each play's strength and weakness (MODEL_GUIDE, SX.10b2).

## 8. An optional timed moment: the option pitch (CF-73)

The triple option is the one college play where the quarterback's choice is the play. C2.3 designs, and C5.5 builds for a listening test, an OPTIONAL setting (off by default until the owner has heard it): when the player calls an option play, the crew says what the read man does in two or three words ("end crashes", "end stays wide") and the player has a short moment to press one of three keys: give, keep or pitch. No key in time means the quarterback decides by his own rating. Nothing in the game needs sight or fast hands when the setting is off.

## 9. Sessions that carry this file

- C1.3b: research of college plays and of the model game's playbook families. Done 2026-12-11.
- C2.3: design (catalog additions, option and run-pass-option models, tempo, pre-snap menus and keys, playbook styles, scheme fit, calibration plan).
- CP5 (C5.1 to C5.6): the catalog and models, tempo and pre-snap, playbooks and team styles, calibration, the optional pitch, descriptions and the guide.
- Model and effort for each: college-07.

## 10. Added in the review of 2026-12-10

### 10.1 The computer coach's game management under college rules

The plan named the computer's play calling by style (section 5) but not its decisions between plays, and every one of them changes with the college rules. C2.3 designs them as one table per decision, C5.3 builds them with the calling profiles, and C5.4 checks them against real college shares where data exists.

- Fourth down: go, punt or kick, with the college numbers: the missed field goal comes back to the line of scrimmage, not to the spot of the kick (CR-33), college kickers have less range, and college coaches go for it more often.
- The try: the two-point chart for a try from the 3 (CR-31), and no try at all when it cannot matter (CR-32).
- Overtime (CR-01 to CR-10): defense first after winning the toss; knowing what is needed on the second series; the forced two-point tries from the second period; the choice of the play for the tries from the 3 in the third period and after.
- The clock late in a half: first downs stop the clock only after the Two-Minute Timeout (CR-13), so the hurry-up, the spike (CR-21) and the use of timeouts differ from the NFL's; how many kneel-downs end a game under the college clock; the ten-second runoff as a choice (CR-20).
- Kicks: the fair catch for the 25 on a short kickoff (CR-38); when to try an onside kick (CR-40); the fair-catch kick as a half ends (CR-35); a safety taken on purpose.
- Penalties: accept or decline by the down, the distance and the clock, with college's yardages (CR-49 to CR-55).
- A rout: when the computer's coach puts in his backups, and when he agrees to shorten the game (CR-76).
- The same tables answer the player's W key and "suggest a play" (CF-74), so the game never recommends by NFL habits.
- C1.3b (research 7.2, Q-1023 answered): FBS teams tried 25.4 percent of fourth downs in 2024 and made 53.1 percent of the tries; the share tried rose from 20.0 percent in 2016. They went for two 493 times in 2024 and made 45.8 percent. No open data on clock decisions exists. An open fourth-down model (cfb4th, MIT) gives the structure: field position, distance, score and time.

### 10.2 Tempo and substitution

CR-73 (the defense may match a substitution) is the rule under the tempo design of section 3.3: a hurry-up call keeps the same eleven men; a call that changes personnel gives the defense time and its packages. C2.3 writes this into the tempo design before the menus are fixed.

### 10.3 The player's own playbook and call sheets

Feature CF-105 (college-04 section 11.3): a playbook the player builds himself, and plays marked for situations that the menu then offers first. Section 5's "the player may take any playbook" becomes "take any, or make his own". C5.3.

### 10.4 Player types

Feature CF-106: a short list of player types by position, the game's own. Section 5's scheme fit reads them (a pocket passer in an option offense), and so do the option and keeper models of section 3.1. C2.5 defines the list before C2.3 uses it.

### 10.5 The wide side and the short side

Rule item CR-77 and question CQ-15: whether plays and defenses can be set to the field or the boundary. C2.2 decides; if yes, C2.3 adds one item to the formation menu and one word to the play menu's prompt.
