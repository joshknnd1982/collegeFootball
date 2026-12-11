# College football radio broadcast style guide (C1.4, D-1051, written 2026-12-11)

The college game's guide for its radio broadcast (AGENTS.md 0.33, playbook 7.24, template `games\shared\broadcast-style\STYLE_GUIDE_TEMPLATE.md`). It sits beside the NFL guide this game inherited, `spec\RADIO_NFL_STYLE.md`, and says what a college call does differently. This is inspired by Jim Kitchen.

The owner's rules in `college.md` ask for a college football game, and its plan asks for a radio crew modelled on real college radio (CF-81, rule 0.33). This guide is the result of the study. It holds numbers, patterns and lines written NEW for the game. The audio and the full transcripts are the broadcasters' property and stay in the gitignored `work\radio\` folder (never committed, shipped or quoted); only section 1 names the broadcasts. No real person, team, school, conference, station, sponsor or statistic is named anywhere else in this file. The radio lines themselves are written in CP6 (C6.1); the examples here show the pattern only.

## 1. Sources studied

All five are whole broadcasts from the Internet Archive (the robots file and the Terms of Use were read first and recorded in `work\radio\terms\LEDGER.tsv`: reading and a private copy for research are allowed, nothing is republished, D-1047). None carries a license label. Video sites were not used: their terms bar downloads.

- C1. A ranked road game of October 2010 between two top-ten teams of the top division (FBS), called by one school's own radio network: play-by-play announcer, analyst, sideline reporter, a studio host, a two-hour pre-game show, the post-game show. 6 h 02 min; live game counted 2:10:40 to 5:09:31 (179 min). Item `florida-at-alabama-football-10-2-2010`, https://archive.org/details/florida-at-alabama-football-10-2-2010. Modern school network.
- C2. A game of September 2005 between a historically Black university of the second division (FCS) and a top-division school, called by the visiting university's radio network on its web stream: announcer, analyst, guests. 4 h 00 min; live game 0:15:40 to 3:34:00 (198 min). Item `grambling-state-vs-washington-state-9-17-2005`, https://archive.org/details/grambling-state-vs-washington-state-9-17-2005. HBCU network.
- C3. A November 1974 game between two major independents, a whole game call: announcer and analyst, a halftime interview. 3 h 04 min; live game 0:03:00 to 2:44:25 (161 min). Item `pitt-notre-dame-football-november-1974`, https://archive.org/details/pitt-notre-dame-football-november-1974. Classic call.
- C4. A November 1946 game between the two top-ranked unbeaten teams, called on a national radio network by one announcer (four parts of a recording that starts at the kick-off; a short fifth file was skipped). 2 h 13 min; live game 0:00:31 to the end (132 min). Item `b7ab7dba-ecb9-46ac-9830-c25a186d5d57` (collection oldtimeradio), https://archive.org/details/b7ab7dba-ecb9-46ac-9830-c25a186d5d57. Classic national network.
- C5. A Division III conference game of October 2019, called by the home college's own student and community station, uploaded by the station: announcer, analyst, a sideline voice, a halftime interview with a senior player. 3 h 24 min; live game 0:30:30 to 3:07:55 (157 min). Item `EmoryandHenryFootball2019`, file "E&H vs. Hampden Sydney 10-05-19.mp3", https://archive.org/details/EmoryandHenryFootball2019. Small college station.
- For comparison, the NFL guide's two calls (B1 2022, B2 1969, its section 1), counted again here with the same script.

Gaps, said plainly: no named rivalry game was found on the Archive (searched by rivalry and trophy names), so rivalry talk is measured only where it turned up; no big-network game after 2015 is there, so the newest top-division call is from 2010; and none of the five has the college Two-Minute Timeout of the current rules (CR-12), which is newer than all of them.

Whisper (faster-whisper 1.2.1 on CTranslate2 4.9.2, model large-v3-turbo in float16, Python 3.14, an RTX 5060 laptop GPU, about 30 times real time, voice-activity filter on) transcribed all five in full on 2026-12-11, 18 h 43 min of audio. Transcripts with times: `work\radio\c1_fbs_network_2010.md`, `c2_hbcu_network_2005.md`, `c3_classic_1974.md`, `c4_classic_1946.md`, `c5_d3_station_2019.md` (machine transcripts: names and numbers may be wrong). Statistics: `work\radio\stats_compare.md` and one `stats_<name>_game.md` per broadcast. Whisper, the audio and the study scripts were deleted after the study (rule 0.33).

## 2. Numbers

Counted on the live game only (kick-off to the final whistle, breaks included), with one script and one set of word patterns for all seven calls. The NFL calls' share and pace differ from the NFL guide's own figures (89 and 83 percent, 199 and 194 words a minute) because that study counted speech another way; the same script is what makes the rows comparable.

Words, speech share, pace:
- C1 school network 2010: 30,988 words; speech 88 percent of the time; 197 words a minute of speech.
- C2 HBCU network 2005: 34,339 words; 85 percent; 204.
- C3 classic 1974: 34,102 words; 92 percent; 230.
- C4 classic network 1946: 28,362 words; 86 percent; 248 (one voice for the whole game).
- C5 college station 2019: 29,502 words; 88 percent; 212.
- NFL B1 2022: 36,935 words; 80 percent; 224. NFL B2 1969: 31,784 words; 73 percent; 223.

Sentence length in words (median, 75th, 90th percentile):
- C1 9, 14, 23. C2 8, 14, 21. C3 11, 17, 25. C4 8, 13, 19. C5 9, 13, 20.
- NFL B1 8, 13, 20. NFL B2 10, 16, 24.

Recurring moves, sentences an hour of live game (C1, C2, C3, C4, C5; then NFL B1, B2):
- Down and distance: 53, 77, 98, 96, 110; NFL 69, 68.
- The score said: 21, 17, 28, 20, 24; NFL 24, 18.
- The clock said: 15, 19, 20, 18, 18; NFL 14, 25.
- Station or network identification: 10.4, 7.6, 1.5, 0, 1.5; NFL 7.0, 2.5.
- Crowd, noise, weather: 11.7, 9.1, 14.9, 15.4, 9.9; NFL 10.8, 10.5.
- The band, fight song, music: 0, 4.5, 0, 10.4, 0; NFL 0, 0.6.
- Students and the student section: 0, 0.9, 1.5, 0.5, 0; NFL 0, 0.
- Rivalry, series history, trophy: 0.7, 0, 0, 0.5, 0; NFL 0, 0.
- Polls and rankings: 5.4, 1.5, 0.4, 8.2, 0.8; NFL 2.9, 0.6.
- Scores from other games: 3.0, 2.7, 0.7, 0.5, 0; NFL 0, 1.8.
- The conference: 4.0, 6.4, 1.5, 3.2, 3.4; NFL (the league's divisions) 1.5, 8.6.
- National awards: 0.7, 0.3, 0.4, 2.3, 0; NFL 0.3, 0.3.
- Traditions, homecoming, mascots: 0, 0.3, 0.4, 0.5, 0; NFL 0, 0.3.
- Class years (freshman to senior): 4.7, 3.0, 14.1, 3.6, 10.3; NFL 0, 0.6.
- Home town or high school: 2.3, 1.5, 10.4, 0, 0.8; NFL 0.3, 1.8.
- Recruiting: 2.3, 1.5, 0.4, 0, 0.8; NFL 0, 0.3.
- A coach named as Coach: 11.1, 17.8, 6.3, 0.9, 7.2; NFL 5.0, 5.2.
- Sponsor reads: 3.4, 1.5, 0, 0, 1.1; NFL 7.0, 0.9.
- Replay and review: 3.7, 1.5, 0.4, 0.9, 0.4; NFL 2.3, 0.3.
- Penalties and flags: 13.1, 25.1, 10.8, 10.0, 24.0; NFL 9.7, 12.6.
- Injuries: 6.4, 3.0, 14.1, 10.4, 1.1; NFL 11.7, 4.6.

How much a crew leans to its own team: "we", "us" and "our" per thousand words were C1 4.1, C2 11.9, C3 5.7, C4 3.6, NFL 8.2 and 5.9 (much of it is the crew's own "we will be right back"); but the school networks named their own team far more often than the other (C1 about 1.6 times as often, C2 about 2 times), and the HBCU network and the small station say "we" for the team itself. The national calls (C4, NFL) name both sides evenly.

Reading of the numbers:
- A college call keeps the NFL call's pace and sentence band: median 8 to 11 words, 90th percentile 19 to 25. The game's NFL limits (median at most 13, 90th at most 22) hold for the college lines too.
- The local and classic calls say the down and distance on nearly every play (one every 33 to 37 seconds on C3 to C5); the big modern network says it less (one every 68 seconds) and fills the air with numbers of the season instead.
- What is college and not NFL, by the counts: the class year of a player (up to 14 an hour, against almost none on an NFL call), the home town, the coach named as Coach, the polls and the ranks, the conference race, the scores of other games at the breaks, and on some calls the band. Rivalry, traditions, students and awards are rare during play: they live in the pre-game, at halftime and at the final whistle.
- The band depends on the call: the 1946 national call describes it at every timeout and for minutes at halftime, the HBCU network features it, while the 2010 big-school network never says the word in six hours and the 2019 station mentions it only in the pre-game.
- More flags on the second-division and Division III calls (about 25 an hour against 10 to 13): that is the teams, not the style, and the engine's penalty rates decide it, never the radio lines.

Most common openers: "there's the snap", the team's name, "all right", "second and", "play action", "it'll be", "three wide", "yeah", "here's" plus the reporter's name (a hand-off). Word groups that are the sport's vocabulary: the down and distance, "on the ... yard line", "first down", "the snap". Voice habits not to copy: "you know", "I mean", "uh".

## 3. The shape of a broadcast

1. Pre-game (the big school network: two hours; the station: half an hour; the classic calls: a few minutes). A show from the stadium: scores of the early games about every 35 minutes, a look at the opponent with the history of the series (the rivalry talk is here), keys to the game, interviews with the coach and a player, the school's own report, the band's pre-game performance mentioned by the small station and the classic calls. The game keeps only the short form (sign-on, section 5).
2. Sign-on before the kick-off: the network or station identified, the announcer at the stadium, both teams' records and conference records and their ranks in the polls, the night or the weather, a hand-off to the sideline reporter (the atmosphere, one player's health, the kicker warming up, then back to the booth), the crowd size, the identification break, the season numbers of both teams, the coin toss (who won it and who deferred), then the kick-off.
3. Every play: as in the NFL guide's section 3 (the situation, the snap, short fragments, the result, the next down). A college call adds the player's class year and position to his name on a big play, and the home town now and then (the classic and local calls do it constantly).
4. A score: the call, the analyst's reason, the try, then the break with the score said; on return, the drive summary (plays, yards, time) and a recap of the drive before it. On the big network a sponsored pledge to the school for every field goal made came in this break (the game leaves sponsors out).
5. Breaks: at a score, a quarter's end and the media timeouts. At a break near the end of the first quarter, the network's control room read other games' scores (one at the half, one final with the teams' ranks) and handed back; the announcer came back with the clock, the score and the down.
6. Halftime: the sideline reporter talks with the head coach on the way to the locker room (two or three short questions, then a good-luck), the score at the half, then the studio's halftime show (highlights, first-half numbers, the scoreboard with the conference first and then the ranked teams). The HBCU network gave halftime to the marching band and an alumnus guest (a former player and his alumni chapter's work); the 1946 call described the bands' formations on the field; the 1974 call interviewed a university official; the small station interviewed a graduating senior about his studies, his campus life and his plans.
7. The last minutes and the final: the clock every play, the timeouts counted, the kneel-down, the final score with what it means (the record, the conference record, the place in the series, sometimes the first win of its kind in years), the analysts' recap, the final numbers, next week's opponent and kick-off time, thanks to the crew and the engineers, the sign-off.
8. Post-game: the scoreboard show (the conference first), the head coach's interview, the band's fifth-quarter rally on the HBCU call. The game keeps only the final and the sign-off.

## 4. The voice

- Play-by-play and the analyst: as the NFL guide's section 4. The college difference is the person behind the jersey: a player is a sophomore or a senior, comes from a town, was a recruit, will graduate; the coach is Coach plus the name, again and again.
- The school network is a home crew: it is glad when its team scores and quiet when the other one does, it says the team's name more than the opponent's, and its sideline reporter is on the team's side of the field. A national call is even-handed. The game chooses which kind its crew is (C2.6, section 7).
- Excitement is said in words (rule 0.36: the excited voice carries the pitch and rate; the lines stay in normal case).
- The sideline reporter: short reports, opened by a hand-off and closed by a hand back, about a player's health (only "being looked at", "back on the sideline"), the weather and the crowd, a coach's word at the half.
- Never said: swearing, betting, a claim about a person's health beyond what a trainer would say in public, anything about a player's grades or private life beyond his major and his plans.

## 5. Recurring moves, with example lines written new

The game's own play-by-play (the radio calls of the NFL game's design, `NFL_BROADCAST_DESIGN.md` section 13) stays; these are the college voices around it. The pool names are settled in C2.6 (the crew and the format) and the lines are written in C6.1; each example below is one new line in the game's slot style. Placeholders: `<announcer>`, `<analyst>`, `<sideline>`, `<network>`, `<team>`, `<opponent>`, `<player>`, `<coach>`, `<class_year>`, `<position>`, `<town>`, `<record>`, `<rank>`, `<conference>`, `<stadium>`, `<award>`, `<tradition>`, `<major>`, `<other_team>`, `<other_opponent>`, `<score>`, `<next_opponent>`.

- Network identification. When: at a dead ball, about every six to eight minutes on a school network, rarely on a station. Pattern: you are listening to the game on the network. Example: "College football on <network> continues after this. Stay with us."
- Sign-on with records and ranks. When: before the kick-off. Pattern: where we are, both records, both ranks, what is at stake. Example: "Good evening from <stadium>. <team> is <record> and ranked <rank>. A win tonight would mean a great deal."
- The class year. When: on a big play, about four to fourteen times an hour. Pattern: class year, position, name, sometimes the town. Example: "What a catch by <player>, the <class_year> <position> out of <town>."
- The coach by title. When: at a timeout, a challenge, a fourth down, a penalty. Pattern: Coach plus the name plus what the coach wants. Example: "Coach <coach> has seen enough and calls the team over."
- The poll and the rank. When: at the sign-on, at the half, at the final, and now and then after a score (one to eight an hour). Pattern: the rank and what this game does to it. Example: "Ranked teams fall fast in this sport. <team> knows it is in a fight tonight."
- Scores from other games. When: at a break, at the half and after the final, never during a play. Pattern: around the country, a game, its state, why it matters. Example: "Around the country, <other_team> and <other_opponent> are in the third quarter. It is <score>."
- The conference race. When: at the sign-on, a score late in the game, the final (three to six an hour). Pattern: what the result does in the conference. Example: "This one counts double in <conference> play, and both sidelines know it."
- The band. When: at a timeout or before a kick-off, at the half; only on a crew that is set to talk about it (section 7). Pattern: the band, what it plays, the crowd with it. Example: "Here comes the fight song. The band has the whole stadium on its feet."
- The students. When: at a big defensive stop or before a kick-off, once or twice a game. Pattern: the student section, how loud, how long. Example: "The student section has stood since the opening kick. Nobody there is sitting down now."
- Rivalry and the series. When: at the sign-on, a lead change late, the final; almost never during play. Pattern: the history in plain words, what this game adds. Example: "This series has been one-sided for years. A win tonight would change the talk."
- The award race. When: after a big play by a star player, at the half, at the final (up to two an hour). Pattern: the player, the award, the plays behind the talk. Example: "Plays like that keep <player> in the talk about the <award>."
- A tradition. When: once, before the kick-off of a home game (CF-87). Pattern: the school, one tradition, said as a fact. Example: "Before every home game, <team> keeps one of its oldest customs: <tradition>."
- The halftime coach. When: at the half, by the sideline reporter. Pattern: where the coach is, one or two questions, thanks. Example: "<sideline> catches up with Coach <coach> on the way to the locker room. Coach, what has to change?"
- The student-athlete. When: at the half on a crew of the small-station kind, about a senior. Pattern: the class year, the studies, campus life, the plans after school. Example: "Meet <player>, a senior who studies <major>. Off the field a student, on it the leader of this defense."
- The final with its meaning. When: at the final whistle. Pattern: the final score, the record and the conference record, the next game. Example: "That will do it. <team> moves to <record>, and next week it is <next_opponent> at <stadium>."
- The home lean (a crew set as the home team's). When: after a score by either side. Pattern: warm for the home side, short and fair for the other. Example: "That is how you answer. The home folks have their voices back. This one is far from over."
- The booth's review. When: a play is reviewed (in college football the replay official in the booth stops the game to look at a play). Pattern: the booth wants a look, the crew waits, the ruling. Example: "The booth wants another look at that one. We will wait for the word."

## 6. Filler and atmosphere

- As on the NFL calls, the air between plays is mostly the situation, the reason things happen and the numbers of the season, not jokes. Crowd, noise and weather come about ten to fifteen times an hour, a little more than on the NFL calls.
- The college topics that fill a pause, by how often they came: the coach and the coach's decisions; a player's class year and home town; the conference race; the polls; the scores of other games (at breaks only); the band (on some crews); students, traditions and the series (rare, kept for the start, the half and the end).
- The station and network calls thank the listeners and name where they listen; the school network names the campus and its fans; the small station names the town and the families in the stands.

## 7. What the game takes, and what it leaves

Takes, passed to C2.6 (the crew, its names Q-1034, the format) and C6.1 (the lines):
- The college moves of section 5, each a pool of its own or a topic of the aside pool, with the ten-wordings rule of 0.36 for every kind of play result as in the NFL game.
- A college aside pool weighted by the counts of section 2: the coach and the situation first; class years, home towns, the conference and the polls next; the band, students, traditions, the series and the award race as a small share kept mostly for the sign-on, the half and the final.
- The scores of other games at the breaks and at the half (CF-83, DY-45): only when the dynasty or season has simulated those games to that point, so the scores are true; in a single game, none.
- The halftime: the sideline reporter with the coach, the score at the half, the scoreboard of the week in a season; the student-athlete feature as a sometimes-segment.
- The final with the record, the conference record and the next opponent, when the game knows them.
- One choice for C2.6 to settle: a neutral crew (as the national calls) or a home crew for the player's team (as the school networks), or a setting with the neutral crew as the default. When C2.6 makes it a player's choice it is asked on GitHub (rule 0.41).
- The draw rule of 0.27 stays: the broadcast draws only from its own generator, so the game's random sequence is untouched.

Leaves out: the pre-game and post-game shows and the studio host, listeners' e-mails and call-ins, sponsor reads and sponsored segments (the player's own commercials of rule 0.14 take that slot), any real school, conference, song, mascot or person, the band's real music (the band and fight song are sound slots for the player's own files, CF-86, rule 0.31), and the voice habits ("you know", "uh").

What a synthetic voice cannot carry: the roar of a home crowd under the call, a band playing behind the booth. The game's own crowd beds and the player's own band files do that; the lines stay short and let the excited voice (0.36) lift the big plays.

College rules the calls did not have: the Two-Minute Timeout (CR-12) and the current clock rules are newer than every source, so the lines for them are written from the NFL guide's two-minute warning moves (the clock said every play, the timeouts counted) with the college wording of college-02.

## 8. Checks the lines pass

- A line-check script written for the session, deleted afterwards with Whisper (rule 0.33), checked this file on 2026-12-11 against the five college transcripts and the two NFL transcripts: every example line of section 5 is plain ASCII, 2 to 150 characters, has no digit and no bracket outside the placeholders, no stop-list word and no line twice, and no run of eight words of this file outside section 1 is in any transcript. Result: PASS.
- `game\tests\test_c14_college_radio_guide.py`: this guide has the eight headings in order, names Whisper and `work\radio`, every example line passes the text rules above, the example sentences sit in the band of section 2 (median at most 13 words, 90th percentile at most 22), and, on a PC that still has the gitignored transcripts, no run of eight words of this file outside section 1 is in any of them (skipped elsewhere).
- The lines of C6.1 pass the game's text rules (ASCII, at most 150 characters, no digit, only their pool's placeholders) and the sentence band of section 2 (median at most 13 words, 90th percentile at most 22), in the tests of C6.1, and the owner hears a whole game of them in the listening round (PLAYTEST_LIST).
