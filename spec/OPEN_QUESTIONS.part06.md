## College Football: questions from session C1.3b on (part 6)

Part 5 is full; new college questions start here, in the same format (ID; question; why; status; answers-by; answer or default; tag; session).

Session C1.3b (2026-12-11), the sweep of Q-1000 to Q-1044 (listed by a script):
- Answered: Q-1020 and Q-1023.
- Q-1001: its condition for asking again is met, so it is asked as Q-1043.
- Q-1022 keeps C2.3, with the real tempo choices settled.
- Q-1005 and Q-1008 are unchanged. Research 3.2 gives C2.2 the two sides of the field in yards: 20 to the short side and about 33 to the wide side in college.
- Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1033 (C1.4), Q-1034 (C2.6), Q-1044 (C2.3).
- Owner-needed and blocking nothing now: Q-1000 (before C4.2), Q-1002 (the listening gates), Q-1041 (gate G3). Q-1043 was answered by the owner the same day ("Not now").
- All the others are answered or have accepted defaults.
- No question of this session is one a player can answer, and the college repository has no tester yet, so nothing was asked on GitHub (rule 0.41).

- **Q-1043 A free CollegeFootballData key, asked again (Q-1001's condition met).** Why: the only clean source of real college play-by-play for calibrating the models (D-1046). With the owner's own free key, private caching and publishing derived numbers are allowed; without it, the models are fitted to a few published rates and stated defaults. Status: owner-needed, blocks nothing before C5.4. Asked once in the closing message of C1.3b, with the recommended answer yes. The key would go in his per-user settings, never in the repository, and nothing of the rows would ever be published. Default: no key; C5.4 uses the published rates (research part 3 section 7) and says which numbers are defaults. Answers-by: the owner, before C5.4. Tag: PLAN. Session: C1.3b. ANSWERED 2026-12-11 by the owner in chat, after C1.3b: "Not now". So the default holds: no key, and C5.4 fits the published rates and says which numbers are defaults. The question is not asked again; the owner may give a key at any time, and C5.4 then uses it. Tag: SRC-OWNER. Status: answered (no key for now).
- **Q-1044 The UNVERIFIED play concepts of the college plays research (part 3 section 9).** Why: rule 0.20 asks for every real play, and a concept with no allowed source cannot be described truly (rule 0.25). The list: the pop pass, the sugar and muddle huddles and "check with me", the levels of a run-pass option's read, the counter bash, the shield punt as its own protection, the veer and shoot's details, reverse cover 6, cover 9, tite and mint as one front, the trap and load options, the bunch, stack and quads names, and the bouncerooski. Status: accepted-default: each stays out of the catalog, or is folded into its nearest real concept, until an allowed source is found (a person's reading of a coaching page counts, D-1047). Answers-by: C2.3. Tag: PLAN. Session: C1.3b.

Session C1.4 (2026-12-11), the sweep of Q-1000 to Q-1045 (listed by a script):
- Answered: Q-1033. Whole college radio broadcasts are on the Internet Archive: a school network's call of a ranked game of 2010, an HBCU network's web stream of 2005, classic calls of 1974 and 1946, and a Division III college station's call of 2019, each a whole game, none with a license label; the site's terms allow reading and a private copy for research (D-1047). Missing: a named rivalry game and any big-network call after 2015; video sites' terms bar downloads. The guide says both gaps.
- Unchanged, with a note from the study: Q-1027 (the calls gave a team's rank in both polls at the sign-on, which fits the default of naming the media poll and the coaches poll); Q-1031 (the real calls speak at 197 to 248 words a minute, within the range the game was measured at); Q-1035 (the crews talk about the band on some calls only; the sound stays a slot); Q-1034 keeps C2.6.
- Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6), Q-1045 (C2.6).
- Owner-needed and blocking nothing now: Q-1000 (before C4.2), Q-1002 (the listening gates), Q-1041 (gate G3). Q-1043 is answered (no key for now).
- All the others are answered or have accepted defaults.
- Q-1045 is one a player could answer, but the college repository has no tester yet, so it waits for C2.6 and is asked on GitHub when the game has testers (rule 0.41), as C1.3b did.

- **Q-1045 A neutral radio crew, or a home crew for the player's team?** Why: the real school networks lean to their own team (they name it up to twice as often as the other, and some say "we" for it), while the national calls are even (`spec\RADIO_COLLEGE_FOOTBALL_STYLE.md` sections 2 and 4). A home crew sounds like a school's own radio; a neutral one fits any matchup. Status: asked-on-github (D-1057): issue 1, https://github.com/joshknnd1982/collegeFootball/issues/1, asked 2026-12-11 in C1.6; the default stays neutral (D-1052) until a player answers, and C2.6 decides whether a home crew is a setting. Answers-by: C2.6, which reads the answers on issue 1. Tag: PLAN. Session: C1.4.

Session C1.5 (2026-12-11), the sweep of Q-1000 to Q-1045 (listed by a script, `work\c15\list_questions.py`), with the requirements file:
- No question was answered by C1.5: the requirements needed no new evidence, and each item's verdict names the question that may still change it (part 5 section 11 of `spec\COLLEGE_REQUIREMENTS`).
- Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6); partly answered: Q-1024 (C2.5), Q-1031 (C2.4a), Q-1040 (C3.1).
- Owner-needed and blocking nothing now: Q-1000 (gate G1, before C4.2), Q-1002 (the listening gates), Q-1041 (gate G3).
- Accepted defaults kept: Q-1005, Q-1006, Q-1008, Q-1012, Q-1013, Q-1016, Q-1017, Q-1021, Q-1026, Q-1027, Q-1028, Q-1029, Q-1035, Q-1036, Q-1039, Q-1042, Q-1044, Q-1045; the other nineteen are answered.
- New: Q-1046. It and Q-1045 are ones a player could answer, but the college repository has no tester and no issue yet, so both wait and are asked on GitHub when the game has testers (rule 0.41).

- **Q-1046 Is a time out asked for during a play still charged when the play stopped the clock anyway?** Why: rule 0.42 keeps a T pressed while the ball is live and calls the time out when the play ends; when the play itself stops the clock (a score, an incomplete pass, a change of possession), the time out saves no time, and rule 0.42 (5) asks each game to decide. Status: asked-on-github (D-1057): issue 1, https://github.com/joshknnd1982/collegeFootball/issues/1, asked 2026-12-11 in C1.6; the default stays charged, as in the NFL game (D-1054; nfl4 D-251, Q-104), until a player answers. Answers-by: C3.2 builds and tests the default and reads the answers on issue 1. Tag: PLAN. Session: C1.5.

Session C1.6 (2026-12-11), the audit and the freeze; the sweep of Q-1000 to Q-1046 (listed by a script, `work\c15\list_questions.py`: 47 items, none missing, none twice):

- Read first (rule 0.41): the college repository had no issue and no comment. nfl4's issue 23, where its Q-104 (the same question as Q-1046) was asked on 2026-12-08, had no tester's answer by 2026-12-11 (read only).
- Asked on GitHub (rule 0.41, D-1057): Q-1045 and Q-1046, in issue 1, https://github.com/joshknnd1982/collegeFootball/issues/1 (label `question`), each with the present behaviour first; their defaults stand and no work waits.
- Settled further by this session: Q-1044's concepts are each built, merged or recorded as no distinct real play before C8.1 (D-1059); the missing key of Q-1043 has a fallback for rule 0.32's second roster source (D-1058). No item is newly answered.
- Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6); partly answered: Q-1024 (C2.5), Q-1031 (C2.4a), Q-1040 (C3.1).
- Owner-needed and blocking nothing now: Q-1000 (gate G1, before C4.2), Q-1002 (the listening gates), Q-1041 (gate G3).
- Accepted defaults kept: Q-1005, Q-1006, Q-1008, Q-1012, Q-1013, Q-1016, Q-1017, Q-1021, Q-1026, Q-1027, Q-1028, Q-1029, Q-1035, Q-1036, Q-1039, Q-1042, Q-1044; asked on GitHub: Q-1045, Q-1046; the other nineteen are answered.
- No new question: every choice the audit made is technical and recorded in D-1056 to D-1060.

- **Q-1047 Two players at one keyboard: how does one coach's play call stay secret from the other?** Why: both coaches hear the same speakers or headphones, so the second coach hears the first coach pick his play, and a game between two people is no contest (CF-92, DY-55, architecture section 8.3). Status: asked-on-github: issue 2, https://github.com/joshknnd1982/collegeFootball/issues/2 (label `question`), asked 2026-12-11 in C2.1, question 1, with the present plan first. Default until a player answers (D-1069): before each call the game asks the other coach to take off his headphones or step away and says when he may listen again; a chosen play is confirmed only with "called". The other choices offered: the play menus not read aloud in a two-player game (a play picked by its number from the plays guide), or both as a setting. Answers-by: C2.4a designs it with the answers; C7.11 builds it. Tag: PLAN. Session: C2.1.
- **Q-1048 Two players at one keyboard: whose time out is the T key?** Why: in a one-player game T always calls the player's own time out (rules 0.22, 0.42); with two coaches the game must know whose it is (CF-92, DY-55). Status: asked-on-github: issue 2, https://github.com/joshknnd1982/collegeFootball/issues/2, asked 2026-12-11 in C2.1, question 2, with the present plan first. Default until a player answers (D-1069): the coach whose menu is open; while the ball is live, a T belongs to the coach who pressed it during his own call and is called when the play ends. The other choice offered: a time-out key for each coach. Answers-by: C2.4a; C7.11 builds it. Tag: PLAN. Session: C2.1.

Session C2.1 (2026-12-11), the architecture; the sweep of Q-1000 to Q-1048 (listed by a script, `work\c15\list_questions.py`):

- Read first (rule 0.41): issue 1 of the college repository (Q-1045, Q-1046) had no comment by 2026-12-11; its defaults stand.
- Answered: Q-1039 (fixes carried by hand between the two games, confirmed; a carried fix names the renamed rules file in both games, D-1062).
- Settled further: Q-1040's rest leaves in C3.1, step 7 of the architecture's order (D-1063); Q-1032's nine engine steps are the ones listen mode and two players change (D-1069, D-1070).
- Asked on GitHub (rule 0.41): Q-1047 and Q-1048, in issue 2, https://github.com/joshknnd1982/collegeFootball/issues/2, each with the present plan first; nothing waits on them.
- Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6); partly answered: Q-1024 (C2.5), Q-1031 (C2.4a), Q-1040 (C3.1).
- Owner-needed and blocking nothing now: Q-1000 (gate G1, before C4.2), Q-1002 (the listening gates), Q-1041 (gate G3).
- Accepted defaults kept: Q-1005, Q-1006, Q-1008, Q-1012, Q-1013, Q-1016, Q-1017, Q-1021, Q-1026, Q-1027, Q-1028, Q-1029, Q-1035, Q-1036, Q-1042, Q-1044; asked on GitHub: Q-1045, Q-1046, Q-1047, Q-1048; the other twenty are answered.
- Every choice of this session's decisions that a player could make is asked (Q-1047, Q-1048); the rest are technical and recorded in D-1061 to D-1071.
