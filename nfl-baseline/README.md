# nfl-baseline: the NFL game's own state files, kept as a record

These files belong to NFL Football 4, the game this college football game is made from. They are its state as of version 1.1.0 (commit a763ba5, 2026-12-08). They were moved here from the root on 2026-12-10 so that the root holds only the college game's state files.

- `NEXT_PROMPT.txt`: where the NFL game's last session stopped. Its paragraph "How to run things" (tests, build, installer, smoke checks) is still the way to run this code until session C0.2 carries it into the college game's `PROJECT_STATE.md` with the new names.
- `PROJECT_STATE.part01.md` to `part11.md`, `SESSION_LOG.part01.md` to `part03.md`, `PLAYTEST_LIST.part01.md` to `part03.md`: the NFL game's history.

Nothing reads these files: no test, no tool, no build. Do not edit them and do not append to them. The college game's own state is in the root: `NEXT_PROMPT.txt`, `PROJECT_STATE.md`, `SESSION_LOG.md`.

The NFL game itself lives on in its own folder and its own repository (https://github.com/joshknnd1982/nfl-football-4-audio-game); a college session never writes there.
