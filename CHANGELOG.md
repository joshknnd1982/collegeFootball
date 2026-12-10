# Changelog: what is new, and how to test it

This file lists everything new in each build of College Football, newest first, so that players and outside testers know what changed and what to try. College Football is in development and has no build yet. It is made from NFL Football 4, Josh Kennedy's NFL game; the changelog of that game, up to its release of 2026-12-08, is kept whole in [nfl-baseline/CHANGELOG.md](nfl-baseline/CHANGELOG.md). Test builds of College Football will be published on GitHub as pre-releases, on the [Releases page](https://github.com/joshknnd1982/collegeFootball/releases).

## Before you start

- **Report a bug with a problem report.** In the game press F9, choose Speech settings, press Down until you hear "Save a problem report", then press Enter. The game saves one file and says where. Send that file with a few words: what you did, what you heard, what you expected. The file holds no passwords and no account name.
- **Your files** (settings, saved games, your own sounds and texts, logs): in `%APPDATA%\Kitchensinc Revival\College Football`. NFL Football 4 keeps its own folder, `%APPDATA%\Kitchensinc Revival\NFL Football 4`; College Football never reads or writes it.
- **Keys:** F1 repeats the last prompt, F5 lists every key, F6 explains the game, F7 explains football words, F9 opens the added functions.
- **Questions for players** are asked on the repository's issues: anyone who plays the game may answer them there.
- Where a test says "Tell us", that is a question the maintainer wants answered.

## Unreleased (since NFL Football 4, released 2026-12-08)

Apart from its name, the program still plays as NFL Football 4 as released on 2026-12-08: the same menus, teams and rules. The work on College Football starts here.

### The game's own name, version 0.1.0, and a folder of its own
The program is now College Football, version 0.1.0. Its window is called "College Football by Josh Kennedy, inspired by Jim Kitchen". At every start it says "Welcome to Josh Kennedy's college football, loosely inspired by Jim Kitchen's original games.", and when you leave it says "Thank you for playing college football by Josh Kennedy, inspired by Jim Kitchen." The week of a season is said as "This is week 1 of Josh Kennedy's college football", and F9 ends with "About College Football." It keeps everything of yours in its own folder, `%APPDATA%\Kitchensinc Revival\College Football`, and its program file is `cfb.exe`. If NFL Football 4 is on your computer too, the two games share nothing: each has its own settings, saved games, seasons, logs and entry in Windows' list of programs.

**How to test:** start the game: the first words are the new welcome. Press F9 and go Up once: you hear "About College Football."; press Enter to hear its version, 0.1.0. Leave the game with Escape: you hear the new thank-you sentence. Open your AppData Roaming folder, then Kitchensinc Revival: a College Football folder is there with the settings and logs. If you have NFL Football 4, start it afterwards: its settings, saved game and season are as you left them.

**Tell us:** whether anything still says "N. F. L. football" where the game names itself (the radio crew and the rules still speak of the N. F. L. until the college parts are built).

### A new game in the making
College Football by Josh Kennedy, inspired by Jim Kitchen, will be a screenless audio game of college football for blind players: college rules, college plays, the real college teams with their players and coaches, a Dynasty that lasts from season to season, and a college radio crew, all in speech and sound with no pictures. The plan is in the files that start with "college" at the top of this repository. The first test build, 0.1.0, will play one game between two real college teams under college rules.

**How to test:** nothing to test in the program yet. When a test build is published, its section here lists each new thing with how to test it.
