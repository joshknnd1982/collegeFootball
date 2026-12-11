# College plays research (session C1.3b)

Status: written 2026-12-11 in phase CP1, session C1.3b. It is the authority on college plays for C2.3 (decision D-1045). The design stays in `college-05-plays-and-playbooks.md`, which points here. Parts: this file and the parts after it, each under 55 KB, to be read in order.

What it is. A study of the plays of real college football: the option, the run-pass option, tempo, spread and passing systems, defense, special teams and trick plays. It also turns the model game's playbook families into football concepts and settles which concepts are distinct. Finally it gives the data that exists for calibration (Q-1020) and for the computer coach's decisions (Q-1023). Every play is a football concept in plain words. Nothing here is a commercial game's text, name, number or rating (rules 0.20 and 0.25).

## How it was made

- Tags. SRC-OFFICIAL is a rule book or the publisher's own page about itself. SRC-SECONDARY is a reliable secondary page. UNVERIFIED is a claim with no allowed source. Each fact carries its address. Every page was read on 2026-12-11 unless a line says otherwise.
- Rules. The 2026 NCAA rules book (C1.1's text, `work\c11\parts\`) is cited as RB26 with rule, section and article, for example RB26 7-3-10. The 2026 NFL rule book is cited as NFL26. The lead read every rule line cited here in the book's text.
- Pages are read before anything is saved. A shared fetch tool (`work\c13b\tools\fetch_page.py`, not committed) reads each site's robots file first. It refuses a host that has no recorded verdict on its terms, a host on the barred list, and a robots file that shuts out this vendor's crawlers. It waits five seconds between pages of one host and saves pages raw into the gitignored `work\c13b\`. Facts were read from those saved copies, never from a tool's summary.
- Sites that bar scripts or copying, that shut out AI crawlers, or that reserve all rights. Their pages are not saved (D-1047). A person may read such a page in the built-in browser and keep notes of facts in plain words in the gitignored `work\c13b\notes\`. That was done for the playbook list of collegefootball.gg and two USA Football blog posts, each named where it is used. EA's pages were not read in this session (D-1042); the model's concepts come from C1.3a's research.
- Helpers. Four Tier 2 helper agents studied one topic each: the option, spread and tempo, defense, and special teams with data. The lead checked their key claims in the saved pages and the rule texts, and corrected the mappings against the inherited catalog. A claimed error in a helper's work was settled by the lead (B-T179).
- The saved copies were cleaned. Before the lead's terms check, the helpers saved some pages from sites whose terms turned out to bar copying. The lead read those terms clauses and deleted all 160 such files (section 8). No fact in this file rests on a deleted copy alone: each one was either checked in an allowed source or is marked.
- Catalog words. The inherited catalog is `game\src\cfb\extras\plays\catalog.py`, with 282 concepts and ids O (offense), D (defense) and K (kicks). Each concept here is marked against it:
  - SAME: the catalog has it and college plays it the same way.
  - VARIANT: the catalog has it, and college plays it differently or needs a setting.
  - NEW: the catalog lacks it.
  These marks are proposals for C2.3, which builds the college catalog.

## 0. The answers in brief

1. The option is a real, living part of college football. The triple, midline, speed and rocket-toss forms are studied in 2.1 and 2.2. The service academies still run the flexbone, and Air Force, Army and Navy run on 83 to 89 percent of plays (7.4). The spread and pistol reads (zone read, power read, shovel option) are in 2.3. The base model's coin-flip reads must become real reads of one defender (2.10).
2. Run-pass options are wider in college, because linemen may be three yards downfield before a pass, against one yard in the NFL (RB26 7-3-10; 2.5). The common pairs, and the defense's answers, are in 2.5 and 3.5.
3. Tempo has four standing choices: huddle, no-huddle, hurry-up and slow down. It also has two tactics: the sideline look and the hard count (2.6). In college the defense may match a substitution all game; the NFL allows it only before the two-minute warning of each half (RB26 3-5-2-e; NFL26 5-2-10). How tempo is said stays Q-1022, for C2.3.
4. The real systems behind the model game's eleven offensive style books are studied, with two more real ones the model lacks, the wing-T and the wishbone. That makes thirteen styles (5.1). A team's defense is a front family plus a coverage style (5.2).
5. Distinct concepts (section 6): 32 NEW, 39 VARIANT, 14 merges and splits, and 5 plays never built because the college book bars them. The catalog's LEFT_OUT and MERGED tables give NFL reasons and must be redone (6.5).
6. Special teams differ a great deal (section 4):
   - the kick-off from the 35 with no landing zone, so the sky kick and the surprise onside kick are legal;
   - the fair catch of a kick-off for the 25;
   - a missed field goal returns to the line of scrimmage;
   - the fair-catch kick;
   - the try from the 3;
   - overtime two-point tries.
7. Q-1020, the data (7.1). Free play-by-play copies exist for FBS and FCS from 2004 on, but each carries its source's bar on collecting or re-publishing. The clean route is CollegeFootballData with the owner's own free key. The owner was asked once more (Q-1043) and answered "Not now" on 2026-12-11, so C5.4 fits the published rates. Division II, Division III and the NAIA have no public play-by-play.
8. Q-1023, the coaches' decisions (7.2). FBS teams tried 25.4 percent of fourth downs in 2024 and made 53.1 percent of the tries. They went for two 493 times in 2024 and made 45.8 percent. No open data on clock decisions exists. An open fourth-down model gives a structure to follow.
9. Corrections:
   - college-05 section 5 (its style list; the defensive styles as two values);
   - CF-67 of the feature research: the sneak push is legal in college (RB26 9-3-2-b and its approved ruling);
   - the inherited catalog's LEFT_OUT reasons (NFL rules mislabelled RB26).

## 1. The college rules that shape the plays

Every line read by the lead in the 2026 NCAA rules book's text (`work\c11\parts\`, the book of C1.1, SRC-OFFICIAL, cited RB26 rule-section-article) and, for the comparison, the 2026 NFL book's text (`work\c11\nfl_2026.txt`, cited NFL26). The plan's CR items that already hold the rule are named; this section says what each rule does to the plays.

- Linemen downfield on a pass (CR-53). College: no originally ineligible player may be more than three yards beyond the neutral zone, any part of the body counting, until a legal forward pass that crosses the neutral zone is thrown; 5 yards; a throw-away to the sideline is excepted (RB26 7-3-10). NFL: the entire body more than one yard beyond the line (NFL26 8-3-1). What it does: the offensive line can run-block for three yards and the quarterback can still throw beyond the line, which is the ground of the college run-pass option (section 2.5) and of the pop pass; the model's "ineligible man downfield" foul is rarer per run-pass option in college than the same play would draw under the NFL's yard.
- Blocking below the waist (CR-59). College 2026: on offense only linemen who start wholly inside the tackle box, on their initial charge and inside the box (a block one yard past the neutral zone counts as inside), and stationary backs inside the box, from the front (between 10 and 2 o'clock) and until the ball leaves the box; every other offensive player may not block below the waist; on defense only men set within one yard of the line inside the box, on the initial charge; on any kick, and after any change of possession, nobody except against the ball carrier (RB26 9-1-6). What it does: the perimeter cut blocks the old option offenses used (a slotback or wide receiver cutting a defender in the alley or on a crack) are illegal in college today; option teams block high on the edge, and the defense's alley and pitch players are harder to remove. The outcome model of the option's pitch (section 2.1) must not assume cut blocks outside the box.
- The wide hash marks (CR-47, CR-77). The hash marks are 60 feet from each sideline (RB26 1-2-1-j); the NFL's are 70 feet 9 inches (NFL26 3-11-7). On a field 160 feet wide the college marks are 40 feet apart, the NFL's 18 feet 6 inches. What it does: a ball on a hash leaves a wide side ("the field") of about 33 yards and a short side ("the boundary") of about 20, so college offenses and defenses set strength, coverage rotation and personnel by the side (section 3.2); kicks from a hash have a sharper angle.
- The defense may match a substitution (CR-73). When the offense sends in substitutes, the officials hold the snap until the defense has had the chance to substitute, and the offense may not rush to the line to catch it in the change; a slow defense is delayed 5 yards (RB26 3-5-2-e). What it does: tempo is only fast with the same eleven; a change of personnel gives the defense its packages back (section 2.6).
- Handing the ball forward and the planned loose ball. A back may hand the ball forward only to another back behind the line, or to a lineman who leaves his line position turning toward his own end line and is at least two yards behind the line when he gets it (RB26 7-1-6); no Team A player may advance a planned loose ball near the snapper (RB26 7-1-7). What it does: the fumblerooski (the ball left on the ground for a lineman) is illegal; the lineman-around hand-off is legal (section 4.5). No offensive lineman may take a hand-to-hand snap (RB26 7-2-3); a defensive lineman who lines up as a back, wearing a number from 90 to 99 (eligible in college, CR-60), may take a direct snap.
- The fourth-down fumble. On fourth down before a change of possession, a Team A fumble caught or recovered by a teammate other than the fumbler is dead, and if it went forward it comes back to the spot of the fumble (RB26 7-2-2-a, exception 2). The NFL's rule is the same on fourth down and also holds after the two-minute warning and on a try (NFL26 8-7-5, 8-7-6). Backward passes are not fumbles: the late laterals (section 4.5) are not touched.
- Deception. Hiding the ball in clothing, simulated replacements or substitutions, every hide-out tactic and equipment that confuses are 15-yard team fouls (RB26 9-2-2-a to c). The ball is dead when the ball carrier simulates placing a knee on the ground (RB26 4-1-3-o) and when he begins or fakes a feet-first slide (4-1-3-r).
- The formation (CR-60). At least five linemen numbered 50 to 79 and at most four backs (RB26 7-1-4); every end and back not numbered 50 to 79 is eligible, so a man in the 90s can catch a pass; a lineman numbered 50 to 79 may never become eligible by reporting (no reporting rule). What it does: the tackle-over, unbalanced and heavy sets are legal when the five numbered linemen are on the line; a tackle-eligible trick needs a scrimmage kick formation's numbering exception (section 4).
- Kicks (CR-35 to CR-41, CR-48). The kickoff from the 35 with no landing zone (RB26 6-1-1), a touchback at the 25 (6-1-7-b), a fair catch of a kickoff inside the 25 brings it out to the 25 (6-5-1-a), onside kicks need no declaration (6-1-3, 6-1-6) and a receiver has fair-catch protection on a kick driven into the ground for one bounce (6-4-1-f), a kickoff out of bounds gives the receivers the 35 (6-2-1), the wedge is a foul except on an obvious onside kick (6-1-10). The fair-catch kick is in the book since 2026 (2-16-11, 6-5-1-e). The punt team may release downfield before the kick (CR-42: no rule limits it), which is why spread punt formations rule college (section 4.2).
- The try from the 3 (CR-31), the clock that stops on first downs only after the Two-Minute Timeout (CR-13), the spike (CR-21) and pass interference's 15-yard cap (CR-49): they shape the two-point plays (section 4.4), the hurry-up late in a half (section 2.6, and the computer coach, section 7) and the value of the deep shot.

## 2. Offense

Sources for this section:

- Wikipedia's pages, SRC-SECONDARY at https://en.wikipedia.org/wiki/<page>, read 2026-12-11.
- Three articles of Gridiron Strategies, a coaches' magazine of play diagrams written by high school and small-college coaches. They are cited "GS" with their addresses. The site has no terms page; its robots file allows reading. SRC-SECONDARY, read 2026-12-11.
- Posts of Triple Option Football Academy, a flexbone coaching site. They are cited "TOFA" with their addresses. The site has no terms page and its robots file allows reading. SRC-SECONDARY, read 2026-12-11.
- The rule books (section 1).

Sites whose terms bar copying or scripts, or that reserve all rights, were not saved or used (section 8). The exception is two USA Football pages, read by the lead as a person in the built-in browser with notes only. The site's terms license viewing, and the session prompt allows that. Football knowledge that no allowed source backs is marked UNVERIFIED.

### 2.1 The option from under center

- The idea: one play offers up to three ball carriers. The dive back runs straight into the line, the quarterback can keep, and a trailing back can take a pitch. The quarterback decides during the play. He reads a "dive key", usually a defensive end, to give the ball or keep it, and then a "pitch key", usually a linebacker or a defensive back, to keep it or pitch it. The give and the keep are decided at "the mesh", while the quarterback rides the ball in the dive back's belly. SRC-SECONDARY (Option_offense, Triple_option).
- The two read men are not blocked, so two blockers are free for other defenders. That is the point of the whole system. SRC-SECONDARY (Wishbone_formation).
- The pitch man keeps a fixed spacing to the quarterback, about five yards wide and one yard back. SRC-SECONDARY (GS, https://gridironstrategies.com/article/4-midline-right-series).
- The game's model today. `read_keeps()` decides give or keep from the call's tags and a coin flip. `option_play()` adds a pitch by a coin flip. Neither looks at what the read man does. College needs the read itself: the dive key's action decides give or keep, the pitch key's decides keep or pitch, and the defense's call (section 3.4) decides what those two men do. C2.3 designs it.

The distinct plays of the family:

- Inside veer: the dive goes inside the offensive tackle. The quarterback reads the first defender outside the guard or tackle, then the end or outside linebacker for the pitch. It is credited to Bill Yeoman's Houston teams of the 1960s. SRC-SECONDARY (Veer, Triple_option). Catalog: VARIANT of O127 Inside Veer, which is a shotgun play; the under-center play has a real pitch back.
- Outside veer: the same play with the dive outside the tackle, so the outside linebacker must stop the dive and the defensive backs the pitch. SRC-SECONDARY (Triple_option, Veer). Catalog: NEW.
- Midline: the dive aims straight up the middle and the read man is an inside defensive tackle. The base form is a double option, give or keep, with no pitch. In the "arc" form, after a keep the quarterback reads the end for a pitch, which makes it a triple option. SRC-SECONDARY (GS, https://gridironstrategies.com/article/4-midline-right-series). Flexbone teams teach the midline triple option as a core play (TOFA, https://tripleoptionfootball.com/2025/12/10/the-simplest-most-effective-way-for-the-quarterback-to-read-the-stack-on-midline-triple-option/). Catalog: VARIANT of O126 Midline Option, a shotgun play. One play with a pitch flag covers both forms.
- Speed option: a double option with no dive. The quarterback runs at the end and pitches if the end comes at him, keeps if the end takes the pitch. The pitch man sits about five yards out and two back. SRC-SECONDARY (GS, https://gridironstrategies.com/article/simple-adjustments-add-diversity-to-your-offense; Option_offense). Catalog: O015 SAME; from under center a formation VARIANT.
- Rocket toss: an immediate pitch wide to a slotback, away from the fullback's fake. It works as a counter against a defense that keys the fullback, and against an edge that blitzes every snap. There is no read. SRC-SECONDARY (TOFA, https://tripleoptionfootball.com/2019/09/16/how-rocket-toss-is-a-counter/ and https://tripleoptionfootball.com/2024/11/13/counter-blitzes-with-rocket-toss-in-flexbone/). Catalog: VARIANT of O065 Quick Toss and O011 Toss Sweep.
- Counter keep: the backs go one way, and the quarterback keeps and runs the other way behind counter blocking. Army and Air Force use it. SRC-SECONDARY (TOFA, https://tripleoptionfootball.com/2025/03/31/flexbone-triple-option-offense-counter-keep-schematic-breakdown/); the blocking details are UNVERIFIED. Catalog: VARIANT of O121 Quarterback Counter.
- The fullback dive with zone blocking is the flexbone's base run. SRC-SECONDARY (TOFA, https://tripleoptionfootball.com/2025/03/12/flexbone-triple-option-formations-plays-and-personnel/). Catalog: O059 Fullback Dive SAME.
- Trap option and load option: named only in course titles. Read as football knowledge, the trap option has a guard trap the first defender past the center, and the load option sends the pitch back ahead to block. UNVERIFIED. C2.3 either merges them into the inside veer with a blocking tag or drops them.

Merge verdict. "Triple option", "veer", "flexbone option" and "wishbone triple" name the formation and the backfield, not different plays. The play is dive, keep, pitch, with different dive tracks. Six plays are truly different, because their blocking or their read differs: inside veer, outside veer, midline, speed option, rocket toss and counter keep. Two more come in section 2.3: the power read and the shovel option. The keep is part of every option play, not a play of its own, so O049 Read Option Keep is the keep outcome of O124 and is not a separate call. SRC-SECONDARY for the parts; the merge is the lead's verdict.

What beats it: a defense that gets into the backfield breaks the read and leaves only short fullback dives, forcing the offense to pass, which option teams do poorly. Safeties that ignore the quarterback and hit the pitch man take the pitch away. SRC-SECONDARY (Veer).

Who uses it: the service academies; FCS flexbone teams (Kennesaw State, Wofford, Georgia Southern in its title years); Division II teams. Harding's 2023 Division II champions ran for over 6,000 yards, a record for all divisions. SRC-SECONDARY (Flexbone_formation, Option_offense).

### 2.2 The wishbone, the split-T and the wing-T as playbooks

- Wishbone: the quarterback under center, a fullback about four yards behind him, and two halfbacks deeper and to each side. It was credited to Emory Bellard at Texas in 1968. Its triple option has a lead blocker: one halfback blocks the end or the safety. Oklahoma ran for 472.4 yards a game in 1971, an NCAA season record. It is nearly extinct at the top level and alive in high school and small colleges. SRC-SECONDARY (Wishbone_formation). Catalog: O157 Wishbone Dive SAME; the wishbone triple with its lead blocker is a VARIANT of O125.
- Split-T: Don Faurot at Missouri in 1941, the first option offense, with a quick dive, keep and pitch. SRC-SECONDARY (Split_T). Catalog: O164 SAME.
- Wing-T: a formation with a wingback beside the end. It lives on misdirection: traps, crosses, fakes, pulling linemen, sweeps and counters, and later it added the veer. It is used by high schools and small colleges. SRC-SECONDARY (Option_offense).
- The wing-T's core series puts three threats on each play: the fullback runs a trap, the wing runs the buck sweep behind pulling linemen, and the quarterback fakes and runs the waggle or the flood. The waggle is a roll-out away from the sweep that is usually a pass. A "boot" is always a run. The flood rolls with the sweep. SRC-SECONDARY (GS, https://gridironstrategies.com/article/buck-package-keeps-defense-guessing). Catalog: buck sweep O160 SAME; trap off the sweep fake VARIANT of O062 Fullback Trap; waggle O118 SAME; flood off the sweep VARIANT of O111 Play Action Flood; belly O058 SAME; counter O003 SAME. The series numbers coaches use (the 30 series and so on) were not found in an allowed source; the game needs only the plays.

### 2.3 Spread and pistol options

- Zone read: the line zone-blocks one way and leaves the backside end unblocked. The quarterback gives to the back if the end stays wide and keeps if the end crashes down. Rich Rodriguez at West Virginia is credited with spreading it; others are also named. SRC-SECONDARY (Option_offense, Veer, Read_option). Catalog: O124 SAME.
- Power read, also called inverted veer: power blocking, with the play-side linemen blocking down and a backside guard pulling, but the end man on the line is read instead of blocked. The back runs the sweep and the quarterback the power. If the end goes outside with the back, the quarterback keeps inside behind the pulling guard; if the end crashes down, the back gets the ball outside. It reverses the zone read, in which the back runs inside and the quarterback outside. In the inverted power read the roles swap: the quarterback runs the sweep and the back the power, and the quarterback keeps when the contain man crashes. The defense's answer is the end and a linebacker exchanging jobs. SRC-SECONDARY (https://blogs.usafootball.com/blog/4488/variations-of-the-power-option-play , posted 2017-09-22, read by the lead as a person in the browser on 2026-12-11, notes only, because the site licenses viewing only). Catalog: O128 Inverted Veer and O129 Power Read are two names for one concept; merge them. The inverted power read is a VARIANT, with the carriers swapped.
- Shovel option: three forms. In the power read shovel, a widening end makes the quarterback shovel inside instead of running, and a squeezing end gets the hand-off to the back. In the shovel option, read like a triple option, the shovel replaces the dive: the end widens, shovel; the end stays in and the alley defender stays with the pitch man, keep. In the sprint-out shovel, a pass concept holds the alley defender instead of a pitch man: the end widens, shovel; the end pinches, the quarterback rolls on to throw or run. It was popularized at Utah and Florida, often with jet motion away to slow the linebackers. SRC-SECONDARY (https://blogs.usafootball.com/blog/6605/take-a-look-at-former-university-of-pittsburgh-offensive-coordinator-matt-canada-s-shovel-option , posted 2018-09-07, read the same way). Rule: a shovel is a forward pass if the ball first strikes a player beyond the spot it was thrown from, so it is the down's one forward pass and the receiver must be eligible (RB26 2-19-2-a, 7-3-2, SRC-OFFICIAL). Catalog: O076 Shovel Pass exists as a screen; the three read forms are a VARIANT of it, or one play with three reads.
- Speed option from the shotgun: O015 SAME.
- Triple option from the shotgun or the pistol: the quarterback reads the end for the give, then an outside linebacker or a defensive back for the pitch. SRC-SECONDARY (Triple_option). In the pistol the quarterback stands four yards back with a back behind him; the hand-off is closer to the line than from the shotgun, and the back can go either way. Chris Ault started it at Nevada in 2005. SRC-SECONDARY (Pistol_offense). Catalog: VARIANT of O125. The catalog has no pistol formation kind (section 2.9).
- Option runs with jet motion: a receiver in jet motion is the outside runner of a read instead of the back. UNVERIFIED. Catalog: VARIANT of O128 and O136.

### 2.4 The passes that live off the option

- Veer pass: the line and backs sell the veer. The first back through the line runs deep behind a safety who came up for the run, and the slot runs deep behind the corner. It is best in short yardage and near the goal line. SRC-SECONDARY (Veer). Catalog: NEW as a play, nearest O041 Play Action Deep.
- Waggle and flood from the wing-T: section 2.2.
- A boot off counter blocking: the line blocks counter, the quarterback fakes to the back and rolls away, run first, then pass. SRC-SECONDARY (GS, https://gridironstrategies.com/article/simple-adjustments-add-diversity-to-your-offense). Catalog: O042 Bootleg Short and O117 Naked Bootleg SAME in idea.
- Pop pass: a run fake inside, then a short throw over a linebacker who stepped up. UNVERIFIED here; see section 2.5.

### 2.5 Run-pass options

Two film-study blogs are used here, each SRC-SECONDARY, read 2026-12-11, cited by address. Both are hosted where Google's terms bar only access against a page's robots rules, and their robots files allow the posts.

- KOU: Coach Kou's blog. Its pages are https://coachkoufootball.blogspot.com/search/label/run%20pass%20option , https://coachkoufootball.blogspot.com/search/label/air%20raid and https://coachkoufootball.blogspot.com/2022/03/RyanDay.html .
- SF: Smart Football's old blog, https://smartfootball.blogspot.com/ , with its posts named in place.

The facts:

- What it is: a run with a pass built in. The quarterback reads one defender after the snap and throws if he plays the run, hands off or keeps if he plays the pass. SRC-SECONDARY (Run-pass_option). Catalog: O030 SAME.
- Why college has more of them: linemen may be three yards downfield before a pass crosses the line, against one yard in the NFL (RB26 7-3-10; NFL26 8-3-1; SRC-OFFICIAL). Wikipedia dates the college change to 2009. It also says a 2016 plan to bring back the old limit was dropped after coaches objected. In college a run-pass option can be a downhill run with a throw farther downfield; in the NFL the throw stays near the line. SRC-SECONDARY (Run-pass_option, Triple_option). The model's "ineligible man downfield" rate per play follows the three yards (CR-53).
- Before or after the snap. In the pre-snap form the quarterback picks the throw or the run by what he sees in the line-up. One college team sends a receiver in motion to make three receivers to one side, then chooses a bubble screen or a run by the count. In the post-snap form he reads one defender after the snap. SRC-SECONDARY (KOU, run-pass option label).
- Which defender is read. Coaches speak of three levels: an end (the first level), a linebacker (the second, the classic man caught between a gap and a zone), a safety (the third). UNVERIFIED (one search result). The game needs only "which defender is read" as a property of each play.
- The common pairs:
  - Inside zone with a bubble screen: VARIANT of O131. SRC-SECONDARY (KOU).
  - Inside zone with a slot slant or glance, the most common of all: VARIANT of O132. SRC-SECONDARY (Run-pass_option).
  - Inside zone with a stick route: O134 SAME (KOU).
  - A zone or duo run with an out route: O133 SAME in the flat; with the out at ten yards it is a VARIANT (KOU).
  - The run with an arrow route to the flat behind two blockers: NEW (KOU).
  - The run with a tight end up the seam, read off a linebacker and a safety: VARIANT of O135 (KOU).
  - Same-side run and slant, reading the safety: VARIANT of O132 (KOU).
  - Counter with a bubble: NEW (KOU).
  - The run with a screen as the first throw: VARIANT of O131 (KOU, RyanDay post).
  - Pass-pass options (no run; a slant or a swing by the corner's leverage and the count): NEW (KOU).
  - Jet option, tight end option and alert throw: O136, O135 and O137 SAME.
- Pop pass: a run fake inside while the line run-blocks, then a quick throw to a tight end or slot popping up behind the linebackers. UNVERIFIED (no allowed source). It differs from play-action because the line run-blocks and the throw is short. College only, because of the three yards. Catalog: NEW.
- Published shares: no page that may be read gives how often college teams call run-pass options. One team's 2021 run and pass shares were 46 and 54 percent (KOU, RyanDay post). No rate is invented; C5.4 measures it if the data allow (section 7).
- What beats it: a safety in the box so the linebacker has one job, man coverage, and the run-first or pass-first rule for the conflict defender (section 3.5). UNVERIFIED.

### 2.6 Tempo

- The choices. A huddle is the normal pace. No-huddle at a normal pace threatens a quick snap and denies the defense its substitutions and its talk. The hurry-up snaps as soon as the ball is ready. College teams also hurry to the line and then look to the sideline, where the coaches change the play after seeing the defense. SRC-SECONDARY (Hurry-up_offense, No-huddle_offense).
- The hard count: an uneven count to draw the defense offside, mostly on fourth and short. If it fails, the offense takes a timeout, a delay penalty or a kick. SRC-SECONDARY (Hard_count_(gridiron_football)).
- The sugar huddle (a quick huddle near the line, then a sprint into a set before the defense aligns) and the muddle huddle: UNVERIFIED. No allowed source; C2.3 leaves them out or folds them into the no-huddle.
- Slowing down: the 40-second play clock, 25 seconds after some stops (RB26 3-2-4-b and c, SRC-OFFICIAL), lets an offense spend about 40 seconds a play. The first-down clock rule decides how much time a slow offense can burn: in college the clock stops on a first down only after the two-minute timeout (CR-13).
- The two-minute drill: sideline passes and the spike; the clock plays O152 Kneel Down and O153 Spike the Ball SAME; O154 to O156 are trick plays (4.5). SRC-SECONDARY (Hurry-up_offense).
- What tempo does: it limits the defense's substitutions and its signals, and it tires the defense. Teams with less talent and teams that are behind use it. SRC-SECONDARY (Hurry-up_offense, Air_raid_offense). One college coach said his offense was more about tempo than scheme. SRC-SECONDARY (SF, https://smartfootball.blogspot.com/2009/06/gus-malzahnauburn-tigers-run-game.html).
- The rule that limits it: the defense may match a substitution for the whole game in college (section 3.5; RB26 3-5-2-e). The NFL has the same hold only before the two-minute warning of each half (NFL26 5-2-10). Simulated substitutions are a 15-yard foul in college (RB26 9-2-2-b) and unsportsmanlike conduct in the NFL (NFL26 5-2-11).
- National pace: no allowed page gives seconds per play or plays per game for college. Search results put FBS offenses near 25 to 26 seconds a play in recent seasons. UNVERIFIED; not used. For the NFL, one team averaged about 22 seconds a play in 2014, the fastest then recorded. SRC-SECONDARY (Hurry-up_offense).
- Catalog: the inherited SETTINGS hold tempo values ("normal", "no_huddle", "hurry_up"). College needs four standing choices: huddle, no-huddle, hurry-up and slow down. The sideline look is a VARIANT of no-huddle that lets the play be changed after the defense sets. The hard count stays a separate key.

### 2.7 Passing systems and their concepts

These are the real systems behind the model game's style playbooks (section 5). Each is a style, NEW as a style, whose plays mostly map to existing catalog rows.

- Air raid: a pass-first spread from the shotgun, with four receivers and one back, wide line splits and no huddle. 65 to 75 percent of its plays are passes, and the quarterback may change the call at the line; in one reported season up to 90 percent of run calls were changed at the line. SRC-SECONDARY (Air_raid_offense). Its core concepts:
  - Mesh: two receivers cross under the linebackers at about six yards; against man they keep running, against zone they sit in the first hole. O027 SAME. SRC-SECONDARY (KOU, air raid label).
  - Four verticals, with the back's option route up the middle: O032 SAME. The back's option route is NEW.
  - Shallow cross: O028 SAME.
  - Dagger: O101 SAME.
  - Y-stick, Y-cross, snag and sail: O025, O090, O078 and O097 SAME (UNVERIFIED as the air raid's list).
  - Its fast screens: section 2.8.
  - Users include Texas Tech, Washington State and Oklahoma State. SRC-SECONDARY (Air_raid_offense).
- Run and shoot: a pass-first system with four receivers, two of them slotbacks just off the line, one back, motion, and a quarterback who rolls or sprints out. Receivers change their routes by the coverage. SRC-SECONDARY (Run_and_shoot_offense; SF, https://smartfootball.blogspot.com/2009/03/simple-approach-to-run-and-shoot-part-1.html). Its concepts:
  - The choice route: the single receiver picks among three routes by the corner's leverage. Against inside leverage, a speed out at 10 to 12 yards; against press, a go; against outside leverage, a skinny post. VARIANT of O096. SRC-SECONDARY (SF, https://smartfootball.blogspot.com/2009/03/run-and-shoot-series-part-3-choice.html).
  - The seam read (the slot reads the near safety): VARIANT of O098.
  - The streak read (up, then back at 14 to 15 yards if the defender sits): VARIANT of O035.
  - The switch, with two receivers crossing deep: NEW.
  - Cover 2 with a rolled-up corner is its hardest look; the streak beats it (same SF post).
  - Users include Portland State, Houston and Hawaii. SRC-SECONDARY (Run_and_shoot_offense).
- Veer and shoot: run-and-shoot choice routes with veer and power read runs, very wide receiver splits and fast tempo. UNVERIFIED (search results only). A "wide splits" setting, deep choice routes, the veer, the power read and tempo cover it.
- Power spread: spread sets with gap runs (counter, power, the zone read with a bubble) and a running quarterback, from the shotgun or the pistol, with much motion and a back who is half fullback, half tight end. One such team ran about as often as it threw. SRC-SECONDARY (SF, the 2009/06 post above). A balanced cousin is a team with wide, mid and tight zone runs, counter and a speed sweep, boots, back screens and an unbalanced package each week (KOU, RyanDay post).
- Spread: the shotgun with three or four receivers and one back, the field spread from sideline to sideline, often no-huddle. SRC-SECONDARY (Spread_offense). Its run-pass share is UNVERIFIED.
- Spread option: the shotgun option of section 2.3. SRC-SECONDARY (Spread_offense).
- Pistol: section 2.3. Nevada led the nation in rushing in 2009 at 345 yards a game. SRC-SECONDARY (Pistol_offense).
- Pro style: balanced, with fullbacks and tight ends, zone and power runs, and drop-back and play-action passes from under center and the shotgun. SRC-SECONDARY (Pro-style_offense). The base game already plays it.
- Multiple: a mix of pro style, spread and pistol that is hard to scout. In college, with short practice time, it risks being average at everything. SRC-SECONDARY (Multiple_offense).

### 2.8 Screens

- Running back screen, with the line holding a moment and releasing: O017 SAME. Tight end screen O019, jailbreak O074, middle screen O073, throwback to the quarterback O141: SAME. SRC-SECONDARY (Screen_pass).
- Tunnel screen (the receiver comes back inside behind blocking receivers) and bubble screen (a receiver steps up, then arcs back toward the sideline behind receivers who block): O020 and O021 SAME. SRC-SECONDARY (Screen_pass).
- Slip screen: a back or receiver fakes a block, then slips out behind the rush. NEW. SRC-SECONDARY for the name (Screen_pass); its uses are UNVERIFIED.
- The quick screen to an outside receiver, with another receiver blocking the corner and no linemen ("now", "smoke"): VARIANT of O018. A motion man taking a quick throw across the formation (the "rocket" screen) is a VARIANT of O018 too. UNVERIFIED as names.
- Shovel pass: O076 SAME. The overhand form some spread teams throw is a VARIANT. SRC-SECONDARY (Screen_pass).
- A screen packaged with a read run: VARIANT of O113 or O131 (KOU, RyanDay post).
- College difference: blockers on a screen may be three yards past the line before the throw (RB26 7-3-10).

### 2.9 Quarterback runs and formations

- Designed quarterback runs: draw O048, power O050, counter O121, zone O122, sneak O046 and keeper O047 SAME. A quarterback sweep behind a pulling lineman is a VARIANT of O123. An iso with the quarterback carrying is NEW only as a carrier choice. Power and counter are SRC-SECONDARY for their blocking (SF, the 2009/06 post); the quarterback as carrier is UNVERIFIED. The game needs one "quarterback carries" choice on a run, not a second copy of each run.
- The college sliding rule: the ball is dead when a runner starts or fakes a feet-first slide (RB26 4-1-3-r). A quarterback's slide ends his run where it starts.
- Pistol: the catalog has a "pistol" setting but no pistol plays by kind; the option and power plays of the pistol are VARIANTS of their shotgun rows (section 2.3).
- Unbalanced line and tackle-over: more linemen on one side of the center. Every college team needs at least five linemen numbered 50 to 79, and no more than four backs (RB26 7-1-4-a). A lineman numbered 50 to 79 is never eligible, and college has no way to report him eligible (RB26 7-3-3-c). The NFL lets such a player report a change of position (NFL26 5-3-1). So in college an unbalanced line gives extra blockers, never an extra receiver. SRC-OFFICIAL; SRC-SECONDARY (Tackle-eligible_play) agrees. Catalog: NEW as a setting.
- Heavy sets (jumbo, goal line): O150 and the heavy setting SAME. Full house: O161 SAME. Maryland I (three backs in a line): VARIANT of the I formation. SRC-SECONDARY (List_of_formations_in_American_football).
- Trips: three receivers to one side, to flood a zone. SRC-SECONDARY (Trips_formation). Bunch, stack and quads: UNVERIFIED as names. All are receiver alignments, not backfield settings.
- Wildcat: section 4.5.
- Tackle spread (the tackles split wide; they cannot catch): a change of pace. SRC-SECONDARY (List_of_formations_in_American_football). NEW, low value.
- Motion: one back may be in motion at the snap, never toward the opponent's goal line (RB26 7-1-4-b), and after a shift all players must stop for a full second before the snap (RB26 7-1-2-a). Double motion is two men moving one after the other. It is a setting before the snap (CF-69 to CF-72), not a play.

### 2.10 What the base game's models lack for college

The inherited models are in `game\src\cfb\extras\plays\model.py`. These items go to C2.3; this session only names them.

- The option: `read_keeps()` and `option_play()` use coin flips and the call's tags. College needs the read itself: which defender is read, how the defense's call (squeeze, scrape, slow play, mesh charge, assignment) moves him, and the three outcomes. The pitch is a backward pass, so a missed pitch is a live ball for either team (RB26 2-19-2, 8-2-2).
- The run-pass option: `rpo_play()` throws by the box count alone. College needs the conflict defender's rule (run first or pass first), the three-yard limit, and the read's level.
- Cut blocks: no model may assume a cut block outside the tackle box (RB26 9-1-6). A flexbone slotback split outside the box may not cut. A stationary fullback inside the box may block below the waist only from the front and inside the box (RB26 9-1-6-a-2; approved rulings 9-1-6-V and VI, SRC-OFFICIAL). The pitch and alley defenders are therefore harder to remove than in older option football.
- Tempo: the inherited tempo values change the clock but not substitution. College needs the CR-73 hold and the defense's packages tied to it.
- The wide side and the short side: plays to the field and to the boundary, and defenses set by side (section 3.2; CQ-15).
- A "quarterback carries" choice and a "wide splits" setting.

Continued in part 02.
