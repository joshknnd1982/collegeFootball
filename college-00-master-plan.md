# college-00: the master plan for the college football audio game

Written 2026-11-13 in the planning session (Claude Code, Fable 5.2); reviewed and added to on 2026-12-10 (section 8). Start here. This file says what the game is, how each of the owner's rules is carried out, what was decided, where everything is, and the phases in short. The owner's own words are in `college.md`; nothing here overrides them.

## 1. What is being made

A screenless audio game of college football for blind players: no graphics, no pictures, no video; a blank window that only receives the keys; every word sent to the screen reader (NVDA or JAWS) or to the Windows voice the player chose. It is made from the owner's NFL Football 4 (version 1.1.0: the review of 2026-12-10 found the copy renewed; the plan was first written against 1.0.0), keeps the way that game plays (short spoken menus, the same function keys, a radio broadcast, real sounds), and replaces the NFL with college football: the college rulebook, college plays, the real college teams with their players and coaches, and a Dynasty mode. Its model for features is EA Sports College Football 27, as ideas only.

- Name: College Football, by Josh Kennedy, inspired by Jim Kitchen.
- Game folder: `C:\Users\joshk\OneDrive\dev\games\collegefootball`
- Repository: `https://github.com/joshknnd1982/collegeFootball`, public, created 2026-12-10 in session C0.1b (the remote `origin`).
- Language: Python 3.14, as every game of the owner's.

## 2. The files of the plan

All in `C:\Users\joshk\OneDrive\dev\games\collegefootball`. Each is under 55,000 bytes.

- `college.md`: the owner's objective and rules r1 to r14. His words; edited only at his word.
- `college-00-master-plan.md`: this file.
- `college-01-nfl4-baseline.md`: the NFL game we start from: what it has, what is kept, replaced, reworked.
- `college-02-rules-ncaa-vs-nfl.md`: every college rule that differs from the NFL's, as items CR-01 to CR-77.
- `college-03-teams-and-data.md`: the teams of every level, the 2026 conferences, where rosters, coaches and schedules come from, the terms of each source, and the note on real names.
- `college-04-features-cfb27.md`: the features, with the model game as the measure, as items CF-01 to CF-114, each with a verdict.
- `college-05-plays-and-playbooks.md`: what college football adds to the plays, tempo, playbooks, calibration, the computer coach's game management.
- `college-06-dynasty-mode.md`: the Dynasty, as items DY-01 to DY-67, and how the Franchise becomes it.
- `college-07-phases-and-sessions.md`: phases CP0 to CP12, every session with its model and effort, and the list of the review's items by session.
- `college-08-open-questions-and-risks.md`: what is open, who answers it, and the risks.
- `college-09-real-college-sound.md` (added 2026-12-11 at the owner's word): the sub-plan for real crowd sounds, real college band music and real sound effects from American college football sources (YouTube among them), phase CPS, sessions CS.1 to CS.7; the owner's rule r15 and the use of ffmpeg.
- `NEXT_PROMPT.md`: where we are and the prompt for the next step, rewritten whole after every completed prompt, phase and session (the owner's rule 0.44 of 2026-12-10; it was `NEXT_PROMPT.txt` until C0.2).
- `PROJECT_STATE.md`, `SESSION_LOG.md`: the college game's state files. The NFL game's own state files are in `nfl-baseline\`, as a record only.
- Working material, never committed: `work\rulebooks\ncaa_football_rules_2026.pdf` and `nfl_rules_2026.pdf`; the NFL game's kept scratch scripts in the rest of `work\`.

A session reads `college.md`, this file and `NEXT_PROMPT.md` always, and the other files its line in college-07 names.

## 3. The owner's rules, and how each is carried out

- r1 Phases, and sessions in each phase: college-07 (CP0 to CP12, 66 sessions to version 1.0).
- r2 A model and a thinking effort recommended after each session and phase: every session in college-07 has its starting recommendation; every session ends with a Next Session block in `NEXT_PROMPT.md` (rewritten after every completed prompt too, rule 0.44) that names the next session's model and effort with a reason (AGENTS.part02.md 3.3, 3.4).
- r3 As many features of EA Sports College Football 27 as possible: college-04 lists them with a verdict each; session C1.3a confirms them from EA's pages; C1.5 freezes the list; C8.1 checks every one has a test.
- r4 Dynasty mode: college-06; five design sessions (C2.4a to C2.4e) and phase CP7.
- r5 College rules in place of NFL rules: college-02; C1.1 reads the rulebook; phase CP3 builds; C3.9 audits against the book.
- r6 College plays in place of NFL plays: college-05; C1.3b, C2.3 and phase CP5.
- r7 U.S. college teams in place of NFL teams: college-03; phase CP4 for the FBS and FCS (266 schools) in version 1.0; phase CP12 for Division II, Division III, the NAIA and the junior colleges.
- r8 A new collegeFootball repository on github.com/joshknnd1982: DONE 2026-12-10 in session C0.1b (`https://github.com/joshknnd1982/collegeFootball`, public, `origin`, master pushed and checked); planned as session C0.1b (the local half of C0.1 was done on 2026-12-10). Checked 2026-12-10: `gh` is signed in as joshknnd1982 and no repository of that name exists yet.
- r9 All source code, sounds and documentation in that repository: C0.1 (the program, its assets with every sound, the spec, these plan files, the rule files) and C0.3 (the soak and calibration scripts, which the NFL game kept outside its repository). Never committed, as always: `original\`, `work\`, `extracted\`, built files, tokens, anything private.
- r10 Every change pushed to GitHub: item 6 of "what every session does" in college-07; the standing rule 0.35.
- r11 Installers under the Releases section: test builds as pre-releases at four milestones (C4.6, C6.4, C7.4, C7.13) by rule 0.37; version 1.0.0 as a full release at the owner's word (C11.1). An installer is never committed into the source; it is a release asset.
- r12 The repository is public: created public in C0.1b on 2026-12-10 and checked there (gh says PUBLIC; the page answers without sign-in).
- r13 Research of college rules, teams, players, coaches and the rest, and all of it built into the game: phase CP1 (seven research sessions, every fact tagged with its source), then CP3 (rules), CP4 (teams, players, coaches), CP5 (plays), CP7 (the Dynasty's real-world rules).
- r14 Written in Python: the program stays the NFL game's Python 3.14 code; no other language is introduced; sound math stays without numpy unless the owner chooses it (rule 0.11).
- r15 (2026-12-11) Always free, made for blind players, so the sound may take liberty with audio, sounds and music, but every sound, song, band and crowd comes from American college football: college-09 section 0 says what that liberty allows and which limits stay (no real person's speech, no commercial records, no broadcast audio, a ledger, true notices, removal on request); phase CPS carries it out.

## 4. The standing rules that shape this game

The rule files (`AGENTS.md` and its parts) apply in full. The ones that need a college answer:

- 0.13 (the NFL game's seven extras belong to nfl4 only and are never copied into another game): the owner's `college.md` orders this game to be made from the NFL game, so the ban does not apply to it. C0.1 writes that into the master rule files as a short new rule that points to `college.md` (decision CD-16), so no later session stops on 0.13.
- 0.16, 0.18 The welcome and the exit sentence: "Welcome to Josh Kennedy's college football, loosely inspired by Jim Kitchen's original games." and "Thank you for playing college football by Josh Kennedy, inspired by Jim Kitchen."
- 0.19, 0.32 Real names with no typing, real rosters researched in full with an update script: phase CP4 is this game's phase PR. See CQ-1 in college-08 for the one decision that belongs to the owner.
- 0.20, 0.25 Every real play and every play of the leading commercial game, each with a plain description: college-05.
- 0.22 The T key calls a timeout at once: kept as built; the college rule is NCAA 3-3-4.
- 0.27, 0.33, 0.36 The radio crew, modelled on real broadcasts, with the excited voice: a college crew with new made-up names; the study of real college radio broadcasts is session C1.4.
- 0.30, 0.34, 0.40 Depth charts, the order moved man by man, each real position on its own, returners like every man, one whistle: kept as built. Their NFL-only parts have college forms: the practice squad's like is the redshirt and scout team; free agents' like is the transfer portal; injured reserve's like is "out for the season" with the medical hardship year (college-06, DY-09, DY-14, DY-15).
- 0.31 No music and no celebration sounds unless the player or the developer adds them: the school sound slots of CF-80 follow this. AMENDED 2026-12-11: the owner, as the developer, asks for real college band music and crowd celebrations (college-09, SD-2), so they ship and play by default, and the player can switch the band off.
- 0.35, 0.37, 0.39 Every commit pushed; test installers as pre-releases; the changelog kept on GitHub: as r10 and r11.
- Section 10 Sounds and licence: Jim Kitchen's sounds ship as in the NFL game, with the same truthful note; the licence is MIT.

## 5. Decisions made in the planning session

Each is a default the owner can overturn in a sentence. C0.1 copies them into the game's DECISIONS file.

- CD-1 The game folder is `C:\Users\joshk\OneDrive\dev\games\collegefootball` (slug `collegefootball`), and it becomes the Git root: the contents of the `nfl4` subfolder move up one level in C0.1. DONE 2026-12-10: the subfolder is emptied and the game folder is the Git root (an empty shell `nfl4\game` that a running program held is deleted in C0.1b). Why: the plan files then sit in the repository's root beside the program (r9), and the layout matches every other game's.
- CD-2 The Git history of the NFL game is kept in the new repository (it is already public), the old remote is renamed `nfl-upstream` with pushing disabled, and the NFL version tags are deleted in this copy. DONE 2026-12-10 (the remote also fetches no tags, so a later fetch does not bring them back). Why: a later fix in either game can be carried to the other, and nothing can be pushed to the NFL repository by mistake.
- CD-3 The name is "College Football"; the import package is `cfb`; the per-user folder is `%APPDATA%\Kitchensinc Revival\College Football`; the installer has a new ID; the versions start at 0.1.0. Why: two games on one PC must never share saves, settings or an uninstall entry. "NCAA" is not in the name (it is a trade mark of the association).
- CD-4 Teams by level: the FBS and the FCS in 1.0 (266 schools with real rosters; the model game has 138 and generic FCS teams); Division II, Division III and the NAIA after 1.0; the junior colleges last. The database, the save and the menus are built for every level from the start. Why: 266 schools and about 30,000 players is already a large research job; about 880 schools and 90,000 players at once would delay the first playable game by months.
- CD-5 The college game has one rule set: college rules. The Classic mode (Jim Kitchen's exact NFL game) and the "N. F. L. rules" mode are removed from it; they live on in NFL Football 4. The engine and its rule hooks stay. Why: r5, r6 and r7 replace the NFL's rules, plays and teams; an exact NFL game inside a college game would keep all three.
- CD-6 The game stays turn-based: the player calls plays and the engine plays them, as in Jim Kitchen's games. Two timed moments (the option pitch, the kick) are tried as options that are off by default (college-05 section 8).
- CD-7 High school prospects in recruiting are always made-up people. Why: they are minors, and their published ratings are the work of the services that rate them.
- CD-8 Real players as the owner's rules say, with four safeguards (a separate data file, a made-up-rosters option, removal on request, facts only), unless the owner chooses otherwise at CQ-1.
- CD-9 The published data comes from official sources: the NCAA's directory for the team list and each school's own pages for rosters and coaches. Other sources (CollegeFootballData, ESPN's public data, Ourlads, Wikipedia) only check, or supply plain facts such as stadium names, within their terms; nothing pulled raw from them is ever committed.
- CD-10 The game uses its own plain names for features ("the player career", "create a school", "home field", "the program budget"), never the model game's product names; "Dynasty" is the owner's word and an ordinary one. Not built: play over the internet in 1.0, the card-collecting mode, the mascot game, anything for sale, anything that is only a picture (college-04 section 8).
- CD-11 Rules that change by season (targeting's carry-over, the challenges, eligibility, the portal window, the playoff's size, the season's length) are data in a rules-year table. A dynasty follows the real changes by default; the player may freeze one year's rules.
- CD-12 The game continues the inherited spec files. AMENDED 2026-12-10: new decisions are numbered from D-1000 and new open questions from Q-1000. (The plan first said D-300, when the NFL game stood at D-228; four weeks later the NFL game is at D-253 and Q-104 and still gets fixes, so it would soon have reached the college numbers, and a fix carried from one game to the other would bring a decision with a number already taken.) The NFL research and design files stay in `spec\` as the record of where the code came from.
- CD-13 Test builds at four milestones: 0.1.0 (one game between real teams under college rules), 0.2.0 (college plays, broadcast and sound), 0.3.0 (one whole Dynasty season), 0.5.0 (the whole Dynasty). Each is published as a pre-release. Version 1.0.0 waits for the owner's word.
- CD-14 Models: Tier 3 for the 36 judgment sessions, Tier 2 or Tier 1 for the 30 routine ones, Tier 4 for none unless a Tier 3 session fails the same check twice. Why: the project's own observed results (MODEL_GUIDE.md) show that this is enough, and the top tier costs more of the owner's plan for no gain on this kind of work.
- CD-15 The soak, calibration and fingerprint scripts the college game needs are kept in the repository this time (`game\tools\soaks\`), not in the gitignored work folder.
- CD-16 A short rule is added to the master rule files in C0.1: the college football game exists, it is made from nfl4 at the owner's word, its rules are `college.md` and these plan files, and rule 0.13's ban on copying the NFL extras does not apply to it. AMENDED 2026-12-10: `AGENTS.part03.md` exists since 2026-11-15 (rules 0.41 and 0.42) and the entry file and the sync script already know it, so the college rule is simply the next number at its end (0.43 as things stand).
- CD-17 `NEXT_PROMPT.txt` stays a .txt file. A model reads both kinds equally well, and the name is written into every rule file and every game's prompts. AMENDED 2026-12-10 (D-1020): the owner's rule 0.44 makes it `NEXT_PROMPT.md`, rewritten after every completed prompt, phase and session; C0.2 renamed it.

## 6. The phases in short

Details, sessions, models and efforts: college-07.

- CP0 Set-up (3 sessions): the folder and the public repository (the folder done on 2026-12-10, the repository in C0.1b); the game's own name; the baseline measured.
- CP1 Research (7): the rulebook; teams and the season's rules; the model game's features; college plays; the radio study; the requirements; their audit and freeze.
- CP2 Design (10): architecture; rules; data and speed; plays; the Dynasty in five sessions; broadcast and sound.
- CP3 The college rules (9): the switch; the clock; overtime; catches, fumbles and scoring; kicking; penalties; targeting and replay; the words; the audit.
- CP4 Teams, players, coaches (6): the league as data; the roster script; the roster in the game; coaches and the FCS; the season's data; test build 0.1.0.
- CP5 College plays (6): the catalog and models; tempo and pre-snap; playbooks; calibration; the optional timed moments; descriptions.
- CP6 Game day (5): the college radio crew; home field, weather and school sounds; Play Now made whole; listening to a game, playing part of a game and statistics by ear; test build 0.2.0.
- CP7 Dynasty (13): the frame; standings and polls; the postseason and awards; test build 0.3.0; the players through the years; recruiting in two sessions; the portal; the coach, director and budget; schedules, custom conferences and create a school; several coaches and the menus; the long runs; test build 0.5.0.
- CP8 Verification (3), CP9 to CP11 compile, installer, release 1.0.0 (4).
- CP12 After 1.0: Division II, Division III, the NAIA, the junior colleges, the player career, real history.
- CPS Real college football sound (7, added 2026-12-11; college-09): the sources and the sound list (CS.1, before C2.6); crowds, bands and field sounds collected (CS.2 to CS.4); the engine for real sound (CS.5, before C6.2); each school's band (CS.6); the check and the listening before test build 0.2.0 (CS.7).

The owner is needed at seven points only (college-07, "Owner gates"): one decision, one optional sign-up, four listening rounds and the word for 1.0.0.

## 7. What the owner should know before saying go

1. The folder was moved and made safe on 2026-12-10: the NFL game's repository is now the remote `nfl-upstream` with pushing disabled, so nothing can reach it by mistake. The next session (C0.1b) creates the public repository `joshknnd1982/collegeFootball` and pushes for the first time.
2. One decision is yours and has a legal side: real college players' names in a public repository (college-08, CQ-1). It is asked before the first rosters are pulled, not now.
3. This is a large project: 66 sessions to version 1.0 as planned. You hear a first college game after 23 of them.
4. Rules of college football changed in 2026 and change again in 2027 (the playoff grows to 24 teams, eligibility becomes age-based, the season gets 14 weeks; C1.2: the age-based eligibility is already in the 2026-27 rules for the men who choose it, and the 14 weeks fix the start date while the limit stays 12 games). The plan holds such things as data by season, and a yearly upkeep session keeps the game current.
5. Nothing in this plan was built or tested yet. The facts in college-02 to college-04 were researched once on 2026-11-13; phase CP1 confirms each from its raw source before anything is built on it.

## 8. The review of 2026-12-10

A review session (Claude Code on Fable 5.2) read the whole plan and the rule files again, measured the renewed copy of the NFL game, added what was missing, and did the local half of session C0.1. It changed no code of the game.

What it found:

- The copy in the `nfl4` subfolder had been renewed: it is NFL Football 4 version 1.1.0 (commit a763ba5 of 2026-12-08), 52 commits after the 1.0.0 the plan was written against. college-01 section 0 says what that changes.
- Two owner rules are newer than the plan: 0.41 (questions a player can answer are asked on GitHub issues) and 0.42 (a T pressed during a live play is kept). Both are now in the plan (college-07, and CR-74 in college-02).
- The plan was thin where a blind player needs the most: hearing what a sighted player reads off a screen (statistics, ratings, long lists), keeping a long game short, and the Dynasty's settings and safeguards.

What it added (41 items; each has a verdict and a session):

- college-04 section 11, CF-90 to CF-114: a single season; listen to a game; two players at one keyboard; play only part of a game; the length of a game said; the spring game (later); a favourite school; statistics by ear; results as text files; team ratings in the team choice; who is favoured; optional sound cues and a field-position cue; one list component for every long list; a what-is-different help for players of the NFL game; a braille display (not built unless the owner asks); the player's own playbook and call sheets; player types; editing a team; sharing by file; the opponent's scouting report; the place as data (dome, turf, altitude, night); college moments; a version check on request; small data updates by a manifest; saves that outlive test builds.
- college-06 section 14, DY-57 to DY-67: the Dynasty's settings as a list; the coach's contract; the coordinator who calls only his side; team needs by ear; athletes and early enrollees; weekly honours; projections; who may play in the postseason; future games as agreements; a question before what cannot be undone; and the rule that the game never invents trouble off the field for a named person.
- college-02 section 13, CR-73 to CR-77, read in the rulebook's text: the defense may match a substitution (the price of tempo); a timeout only while the ball is dead (the base of rule 0.42); a live-ball unsportsmanlike foul can take a touchdown away; a rout may be shortened by agreement but the clock may not simply run; the wide side and the short side (a design question).
- college-05 section 10: the computer coach's game management under college rules (fourth downs, the try, overtime, the late clock, kicks, penalties, routs), tempo under CR-73, call sheets, player types.
- college-03 section 10: the data fields those items need.
- college-08 section 6: question CQ-70 answered; new questions CQ-15, CQ-16, CQ-28, CQ-43, CQ-57, CQ-58, CQ-63, CQ-74, CQ-80; new risks R-12 to R-15.
- college-07: session C6.3 split in two (66 sessions now), C0.1 marked with what is done and what is left, and the list of the added items by session.

What it changed in decisions: CD-12 (numbers from D-1000 and Q-1000) and CD-16 (the rule file part exists already). CD-1 and CD-2 are carried out.

What it did to the folder: college-01 section 0. In short: the remote made safe, the NFL tags deleted in this copy, the NFL state files moved to `nfl-baseline\`, the built NFL installers and about 1.2 GB of NFL scratch files sent to the Recycle Bin (every one of them is still in the NFL game's own folder, or for three old builds on the NFL repository's releases page), the empty leftover folders deleted, and the contents of `nfl4\` moved up so that this folder is the Git root.
