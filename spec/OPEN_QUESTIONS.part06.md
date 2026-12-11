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

- **Q-1045 A neutral radio crew, or a home crew for the player's team?** Why: the real school networks lean to their own team (they name it up to twice as often as the other, and some say "we" for it), while the national calls are even (`spec\RADIO_COLLEGE_FOOTBALL_STYLE.md` sections 2 and 4). A home crew sounds like a school's own radio; a neutral one fits any matchup. Status: accepted-default (D-1052): neutral by default; C2.6 decides whether a home crew is a setting. Answers-by: C2.6, then testers on GitHub (rule 0.41) once the game has them. Tag: PLAN. Session: C1.4.

Session C1.5 (2026-12-11), the sweep of Q-1000 to Q-1045 (listed by a script, `work\c15\list_questions.py`), with the requirements file:
- No question was answered by C1.5: the requirements needed no new evidence, and each item's verdict names the question that may still change it (part 5 section 11 of `spec\COLLEGE_REQUIREMENTS`).
- Still open, each with its session: Q-1022 (C2.3), Q-1025 (C2.4b), Q-1034 (C2.6); partly answered: Q-1024 (C2.5), Q-1031 (C2.4a), Q-1040 (C3.1).
- Owner-needed and blocking nothing now: Q-1000 (gate G1, before C4.2), Q-1002 (the listening gates), Q-1041 (gate G3).
- Accepted defaults kept: Q-1005, Q-1006, Q-1008, Q-1012, Q-1013, Q-1016, Q-1017, Q-1021, Q-1026, Q-1027, Q-1028, Q-1029, Q-1035, Q-1036, Q-1039, Q-1042, Q-1044, Q-1045; the other nineteen are answered.
- New: Q-1046. It and Q-1045 are ones a player could answer, but the college repository has no tester and no issue yet, so both wait and are asked on GitHub when the game has testers (rule 0.41).

- **Q-1046 Is a time out asked for during a play still charged when the play stopped the clock anyway?** Why: rule 0.42 keeps a T pressed while the ball is live and calls the time out when the play ends; when the play itself stops the clock (a score, an incomplete pass, a change of possession), the time out saves no time, and rule 0.42 (5) asks each game to decide. Status: accepted-default (D-1054): it is charged, as in the NFL game (nfl4 D-251, Q-104). Answers-by: C3.2 builds and tests the default; testers on GitHub (rule 0.41) once the game has them. Tag: PLAN. Session: C1.5.
