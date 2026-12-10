# College Football

An audio-only college football game for blind players, by Josh Kennedy, inspired by Jim Kitchen. It is Josh Kennedy's own game, loosely based on Jim Kitchen's games; it is not a clone or a copy of them. You play with the keyboard. The game tells you everything in speech and sound, through your screen reader or the Windows voices. There are no pictures, no video and no graphics: a blank window only receives the keys.

**Status: in development.** There is no build of College Football yet. It is being made from NFL Football 4, Josh Kennedy's NFL game. The program in this repository has its own name now: it says "Welcome to Josh Kennedy's college football", its versions start again from the beginning, and it keeps your settings and saves in a folder of its own. Apart from its name it still plays as NFL Football 4: the same menus, teams and rules. The work toward college football is done step by step, and every step is pushed here. Test installers will be published on the [Releases page](https://github.com/joshknnd1982/collegeFootball/releases) as pre-releases, for testers.

**What has changed:** [CHANGELOG.md](CHANGELOG.md) lists every change, newest first, with how to test each one. Each release on GitHub will carry its own version's part of it as its notes.

## What College Football will be

- **College rules** in place of the NFL's: the college clock, overtime, kicking, penalties, targeting and replay, from the NCAA football rule book, each rule researched and tested.
- **The real college teams**: the schools of the Football Bowl Subdivision and the Football Championship Subdivision first, with their conferences, players and head coaches, so you type no names; the other levels later.
- **College plays**: the option, run-pass options, tempo and the rest of the college game, each play with a plain description for people who do not know football.
- **A Dynasty**: your school from season to season, with standings, polls, bowls and the playoff, recruiting, transfers, players who grow and graduate, and your coach's career.
- **A college radio broadcast** with a made-up crew, modelled on real college radio broadcasts.
- **The way you play stays like Jim Kitchen's games**: short spoken menus, the same function keys, the same pace and sounds.

The features of EA Sports College Football 27 are the measure of what such a game can have; as many of them as work by ear are planned, in the game's own plain words. The plan is in the files at the top of this repository:

- [college.md](college.md): the maintainer's objective and his rules for this game.
- [college-00-master-plan.md](college-00-master-plan.md): start here: how each rule is carried out, the decisions, the phases.
- [college-02-rules-ncaa-vs-nfl.md](college-02-rules-ncaa-vs-nfl.md): the college rules that differ from the NFL's.
- [college-03-teams-and-data.md](college-03-teams-and-data.md): the teams, the conferences and where the data comes from.
- [college-04-features-cfb27.md](college-04-features-cfb27.md): the features, each with a verdict.
- [college-06-dynasty-mode.md](college-06-dynasty-mode.md): the Dynasty.
- [college-07-phases-and-sessions.md](college-07-phases-and-sessions.md): the phases and sessions, in order.
- [college-08-open-questions-and-risks.md](college-08-open-questions-and-risks.md): what is still open.

## Inspired by Jim Kitchen

This is inspired by Jim Kitchen. Jim Kitchen was blind from birth and made many free games for the blind community. He died in 2015. NFL Football 4, which this game is made from, is loosely based on his "NFL football version 4", and it has grown well beyond it. It is new code, written from a description of how his program behaves, and it contains none of his program code. It plays his original sound files (see "Sounds and rights" below).

## Requirements

- Windows 10 or 11, 64-bit or 32-bit.
- A screen reader (NVDA or JAWS) or the Windows speech voices (SAPI 5), and speakers or headphones.
- To run it from source: Python 3.14. The libraries are listed in [game/requirements.txt](game/requirements.txt).

Speech output is automatic: NVDA when it runs, else JAWS, else the game's own Windows voices. When a screen reader runs and you have not chosen yet, the game asks once whether to speak through it.

## Your files

Your settings, saved games, seasons, own sounds, customization files and the log are in your AppData Roaming folder, in `Kitchensinc Revival\College Football`. NFL Football 4 keeps its own folder beside it, `Kitchensinc Revival\NFL Football 4`: College Football never reads or writes that folder, so both games can be on one computer with their own saves.

## Run it from source

In a Command Prompt or PowerShell (the program's package is `cfb`):

1. `cd game`
2. `py -3.14 -m venv .venv`
3. `.venv\Scripts\python -m pip install -r requirements.txt`
4. `cd src`
5. `..\.venv\Scripts\python -m cfb`

The game opens a small window that receives the keys, and speaks its welcome.

## Documents

These describe the program as it is today, which is still NFL Football 4; each will be rewritten for college football as its part of the game changes.

- [game/README_keys.md](game/README_keys.md): every key, as below.
- [game/README_nfl_rules_and_franchise.md](game/README_nfl_rules_and_franchise.md): the rules, the Franchise, saved games, the real names, and the radio broadcast.
- [game/PLAYS_GUIDE.md](game/PLAYS_GUIDE.md): every play with a short plain description.
- [game/CUSTOMIZE.md](game/CUSTOMIZE.md): names, commentary and sounds.
- [game/README_if_something_goes_wrong.md](game/README_if_something_goes_wrong.md): problem reports.
- [PLAYTEST_LIST.md](PLAYTEST_LIST.md): what the maintainer listens for in each test build.
- [spec/](spec/): the specification, the decisions and the research the game is built from.
- [nfl-baseline/](nfl-baseline/): NFL Football 4's own records and its whole changelog, as they stood when this game was started.

<!-- keys:start -->
## Keys

Every key the game handles, where it works and what it does. This list is made from the game's master list of keys (`game/src/cfb/game/key_list.py`); the same keys are spoken by F5 (the special keys) and F6 (the game instructions). Keys marked "N. F. L. rules" work only with the N. F. L. rules; Classic is the original game exactly.

- **F1**: Anywhere. Repeats the current prompt, then says where the help is. (original game)
- **F2**: Anywhere, and in questions and lists. Plays the instant replay of what was just said. (original game)
- **F3**: Anywhere in a game. Says the score. (original game)
- **F4**: Anywhere in a game. Says the game clock; with the N. F. L. rules and F9, Rules, Clock updates on (the default) it says the time as it runs down while you choose your play, and whether the clock is running, stopped, or starts again on the referee's signal. (original game)
- **F5**: Anywhere. Reads the special key instructions. (original game)
- **F6**: Anywhere. Reads the game instructions. (original game)
- **F7**: Anywhere. Reads the football words and hints; in Classic it also describes the original's plays. (original game)
- **F8**: Anywhere. Switches the comments off and on: with them on, the radio crew of the broadcast speaks (the sign-on, the color analyst, the sideline reporter, the breaks and the sign-off). (original game)
- **F9**: Anywhere. Opens the added functions: the speech settings, the sounds, the names and the commentary, the rules, the franchise and the about text. (added)
- **F11**: Anywhere. Adjusts the volume of the voices and the sounds: Up and Down, Enter for the next (with the comments and the broadcast on, the volumes of the color commentator and the sideline reporter too, and with the N. F. L. rules the referee's). (original game)
- **F12**: Anywhere. Changes the voices (with the comments and the broadcast on, the voices of the color commentator and the sideline reporter too, and with the N. F. L. rules the referee's). (original game)
- **Control**: Anywhere. Adjusts the rate of speech: Up and Down, Enter to keep it. (original game)
- **Escape**: Anywhere. Exits the game; in a play menu it asks whether you concede the game; in the F9 menus and lists it goes back. (original game)
- **Alt, or F10**: Anywhere. Does what Escape does. (original game)
- **The volume, mute and media keys**: Anywhere. Belong to Windows: they change your computer's volume or control its music as always, and the game does not answer them, so what it is saying goes on. (added)
- **Up and Down**: In every menu. Move to the previous or the next item; they go around from the last item to the first. (original game)
- **Digits 1 to 9 and 0**: In the play menus and the kick off menu. Make the item with that number the current item; 0 is the tenth. (original game)
- **Enter**: In every menu and question. Takes the current item or the answer. (original game)
- **Y, N, Tab**: In a yes or no question. Y says yes and N says no at once; Up, Down or Tab change the answer and Enter takes it. (original game)
- **H, T, R, K**: At the coin toss, and at the coin toss before over time in the N. F. L. rules. H is heads and T is tails; then R receives the kick off and K kicks off. (original game)
- **Letters, digits, Backspace**: When you type a name. Letters and digits type, Backspace deletes the last one and Enter finishes. (original game)
- **Left, Right, Page Up, Page Down, Home, End, Space, letters**: In the F9 menus and lists. Left and Right change a value, Page Up and Page Down move ten items, Home and End go to the ends, Space chooses where that fits, and typing letters jumps to a name. (added)
- **Page Up and Page Down**: In the saved game, franchise and season questions. Turn to the previous or the next page of a long list; F1 says the question again and F2 plays the replay. (added)
- **Open bracket, close bracket, semicolon, apostrophe**: Everywhere Page Up, Page Down, Home and End work, except while you type a name. Stand in for keys that many laptop keyboards lack: the open bracket is Page Up, the close bracket Page Down, the semicolon Home and the apostrophe End (on a US keyboard the brackets are right of P and the semicolon and the apostrophe right of L). (added)
- **T** (N. F. L. rules only): Anywhere in a game being played, until the play is run. Calls your time out at once; before a field goal, a punt or a kicked try that is until the holder or punter has said hike, so you can ice the kicker; T pressed after the snap or the kick, while the play is running, is kept and your time out is called as soon as that play ends, so no seconds run off before the next snap; before a two-point try it asks again whether to kick or go for two; after you chose your kick off and before the kick it asks your kick off again. (added)
- **Backspace or Left, B** (N. F. L. rules only): In a list of plays or a playbook group. Go back one level, from a list of plays to the menu it came from; B chooses the Back item. (added)
- **Right** (N. F. L. rules only): In the offense and defense menus of the N. F. L. rules with a playbook. On a play family opens its lists of plays, and in a list goes to the family's next list; on Punt it opens the kinds of punts and the fake punts, and on Field Goal the fake field goals. (added)
- **Plus and Minus** (N. F. L. rules only): In a list of plays. Plus adds the current play to your favourites and minus takes it off; the main row's plus and the keypad's plus both work. (added)
- **Enter on a play type** (N. F. L. rules only): In the offense and defense menus of the N. F. L. rules with a playbook. Lets the playbook pick a play of that type for the down, the distance and the field position, and tells you its name; Enter on a play in a list calls that play. (added)
- **M** (N. F. L. rules only): In the offense and defense menus of the N. F. L. rules with a playbook. Opens More Plays, which holds every other list of plays; on defense it holds every list of defensive calls and the situation defenses. (added)
- **F, A, K, P, O, N** (N. F. L. rules only): In the offense and defense menus of the N. F. L. rules with a playbook. F opens your favourites, A calls your last play again, K kneels down and P spikes the ball when they help, O opens formation and tempo, and N in More Plays finds a play by its name; the defense menu has F, A, O and N as well, and on fourth down P opens the kick defense. (added)
- **W** (N. F. L. rules only): In the offense and defense menus of the N. F. L. rules with a playbook. Says which play the playbook would most likely pick for the play type you are on, or call in the list you are in, and how often; it draws nothing, so asking changes nothing in the game. (added)
- **R** (N. F. L. rules only): In the offense menu of the N. F. L. rules with a playbook. Chooses who your next pass goes to: the first item keeps the play's own pick, then the receivers, and the first two running backs when the play can throw to one. (added)
- **L** (N. F. L. rules only): In the defense menu of the N. F. L. rules with a playbook. Chooses who blitzes on your next blitz call: the first item picks a player by chance. (added)
- **U** (N. F. L. rules only): In a play menu, on offense and on defense. Opens the substitutions: put all your backups in for the rest of the game (the backup kick and punt returners too), put your starters back in, or choose a place (the running backs, the receivers, the linebackers and every other) and the player who comes in there, for the next play only or for the rest of the game; its last item, Formation and kick packages, sets the players who come in for every play called in a formation (shotgun, goal line, nickel, dime and the others) and for the kick-off, kick return, punt, punt return and field goal teams; in its lists D says what a position does and Escape goes back. (added)
- **Letters, Backspace, Enter** (N. F. L. rules only): In Find a Play by Name. Type the first letters of a word of the play's name, here T is a letter too; Backspace deletes the last one and Enter finds the plays. (added)
- **S** (N. F. L. rules only): In a play menu. Chooses the Save Game item, the last one; at the penalty question it saves the game with the question kept. (added)
- **C** (N. F. L. rules only): In a play menu. Chooses Challenge the Ruling, or says why you cannot challenge. (added)
- **D** (N. F. L. rules only): In a play menu and the kick off menu. Says a plain description of the current item for a person who knows nothing of football; the menu stays on the item. (added)
- **Up and Down, Left and Right, Page Up and Page Down, Home, End, letters, Enter** (N. F. L. rules only): In F9, Franchise, your roster. Up and Down go player by player, Left and Right and Page Up and Page Down go position by position, Home and End go to the first and the last, a letter goes to the next position that starts with it (E goes to the tight ends and T is never used), and Enter opens the player's items: make him a starter, the kick returner or the punt returner, his place on the depth chart, change his name, or release him (a player of your 53 or of your practice squad, with one confirmation). (added)
- **Enter on a position** (N. F. L. rules only): In F9, Franchise, the depth chart (your depth chart in a franchise, Depth charts outside one), in the starting lineup and in the positions' items. Opens the list of the players who may start there, the starter first, then the players of his family who can move there and the practice squad's players; Enter on a player makes him the starter, and a practice squad player is brought up for the game. (added)
- **D in a depth chart** (N. F. L. rules only): In F9, Franchise, the depth chart (your depth chart in a franchise, Depth charts outside one), in the starting lineup and in the positions' items. Says a plain description of the position the list is on, for a person who knows nothing of football. (added)
- **U, N and the digits 1 to 9** (N. F. L. rules only): In F9, Franchise, the depth chart (your depth chart in a franchise, Depth charts outside one), and in the roster's his place on the depth chart, in a position's list of players. U moves the player up one place on the depth chart and N moves him down one place; a digit puts him at that place and the others move down one; the order is kept until you change it, and the next game uses it. (added)
- **A and D** (N. F. L. rules only): At a penalty question. A accepts the penalty and D declines it; Up and Down change the answer and Enter takes it. (added)
- **8, 9 and 0** (N. F. L. rules only): In the offense menu with quarterback runs. 8 is the quarterback sneak, 9 the keeper and 0 the draw. (added)
<!-- keys:end -->

## If something goes wrong

The game writes down what it does, so that a problem on your computer can be found and fixed. The log stays on your computer. The game never sends it anywhere: you decide whether to send a file.

1. In the game press F9, choose Speech settings, press Down until you hear "Save a problem report", then press Enter.
2. Choose "Save the report without my saved games" (or the second item if the problem has to do with a saved game and you are happy to send it too).
3. The game says where the zip file is, usually on your Desktop.
4. If the game does not start at all, run `python -m cfb --problem-report` from source. It makes the same zip without opening the game.
5. Open a new issue in this repository, say in a few words what happened and what you pressed, which screen reader and version you use, and attach the zip.

The report holds the newest logs, a description of your Windows, voices and sound device, your settings and the names of your customization files. It does not hold your Windows account name (it is replaced by `<user>`), your computer name, e-mail addresses, passwords or the text you type. More in [game/README_if_something_goes_wrong.md](game/README_if_something_goes_wrong.md).

Questions about how the game should behave are asked on this repository's issues, so that players and testers can answer them; anyone who plays the game may answer.

## Sounds and rights

- The 26 sound files `foot0.wav` to `foot25.wav` in `game/assets/sounds` are Jim Kitchen's original wav files from his game "NFL football version 4", copied unchanged (each checked by its SHA-256 fingerprint against the original). The maintainer, Josh Kennedy, says that Jim Kitchen gave him permission to use the wav files of his games, but the original e-mail is lost, so that permission cannot be shown to anyone. The files are included on the maintainer's own responsibility. If a rights holder asks for them to be removed, they will be removed.
- The stadium, crowd and whistle sounds in `game/assets/sounds_nx` are generated by this project's own code. They are new work under the MIT license.
- The program code, tests and documents are new and under the MIT license (file `LICENSE`). The license does not cover Jim Kitchen's wav files. Third-party parts keep their own licenses: see [game/THIRD_PARTY_NOTICES.txt](game/THIRD_PARTY_NOTICES.txt) and [SOUNDS_NOTICE.txt](SOUNDS_NOTICE.txt).

## Names and trademarks

- NCAA is a trademark of the National Collegiate Athletic Association. EA Sports College Football is a trademark of Electronic Arts. Madden NFL is a trademark of Electronic Arts. NFL is a trademark of the National Football League. This project is not made, endorsed or supported by the NCAA, any conference, school or team, EA or the NFL. The game's name does not use any of these marks.
- School and team names will be used plainly, to say which team is which. An audio game has no logos, uniforms or mascot art, and none are used. No text, play name, play list, ratings, art or sound of EA's games is copied; the plays are football concepts named in plain football words.
- The names of real players and coaches are facts (names, positions, numbers), used descriptively, from public sources that will be named with their terms in the `spec` folder. Today's program holds the NFL's real names, as described in [spec/NFL_NAMES_RESEARCH.md](spec/NFL_NAMES_RESEARCH.md). High school recruits in the Dynasty will always be made-up people. A person who asks for his name to be removed will have it removed.

## Tests and building

- The tests are in `game/tests`: more than 7,000, run in both the 64-bit and the 32-bit Python. From the `game` folder: `.venv\Scripts\python -m pytest`.
- `game/tools/build.ps1` builds the 64-bit and 32-bit programs with PyInstaller. `release/installer.iss` is the Inno Setup script for one installer that holds both. Test installers will be published on the Releases page as pre-releases.

## License and credits

MIT License, Copyright (c) 2026 Josh Kennedy. The license covers the new code, tests and documents only, as explained under "Sounds and rights".

By [Josh Kennedy](https://github.com/joshknnd1982), inspired by Jim Kitchen.
