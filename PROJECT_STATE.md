# PROJECT_STATE: College Football (collegefootball)

Newest first. A new paragraph goes at the top.

## 2026-12-10, the review session (the plan reviewed, the folder cleaned, the local half of C0.1)

- Phase and session: CP0. The local half of C0.1 is done. Next: C0.1b (the public repository, the first push, the shared rule files). See `NEXT_PROMPT.txt`.
- The program: NFL Football 4 version 1.1.0, unchanged code (commit a763ba5), now directly in `C:\Users\joshk\OneDrive\dev\games\collegefootball`: `game\`, `spec\`, `release\` and the rest are subfolders beside the plan files. The package is still `nfl4` and the game still says NFL everywhere; C0.2 renames it.
- The plan: reviewed in full against the rule files (rules 0.1 to 0.42) and the renewed copy. 41 items added: CF-90 to CF-114, DY-57 to DY-67, CR-73 to CR-77; nine new questions and four new risks; the session list grew to 66 (C6.3 split). The summary is `college-00-master-plan.md` section 8; the facts about the folder are `college-01-nfl4-baseline.md` section 0.
- Git: the top of the repository is this folder. Branch `master`. Commits of this session, on top of a763ba5: d5d60a8 (the NFL state files moved to `nfl-baseline\`), then one commit with the plan and the state files (its number is in `git log`). LOCAL ONLY: nothing was pushed, and nothing can be: the only remote is `nfl-upstream` (the NFL game), its push address is disabled, it fetches no tags, `master` follows no remote branch. There is no `origin`. The 34 NFL version tags were deleted in this copy.
- Removed, all to the Windows Recycle Bin, nothing deleted for good: 57 built NFL installer, zip, checksum and manifest files from `release\` (233 MB), and the old `work\` folder (10,596 files, 1,197 MB) after a slim copy of its scripts and of the files tests read was kept (1,416 files, 24 MB). Deleted: the empty folders `32\`, `64\`, `clone\`, `.claude\` and the cache folders. `original\`, `extracted\`, `observations\` untouched.
- Left over: an empty folder `nfl4\game`. A running program held it open, so its contents were moved instead and the empty shell stayed. It holds nothing. C0.1b deletes `C:\Users\joshk\OneDrive\dev\games\collegefootball\nfl4` first thing.
- Checks run (MEASURED 2026-12-10): the full 64-bit suite before any change: 7,205 passed, 11 skipped. After the cleanup and the move, from `game\` in the new place: 64-bit 7,205 passed, 11 skipped, 0 failed (8 min 52 s); 32-bit 7,205 passed, 11 skipped, 0 failed (13 min 21 s). The same counts as the NFL game's own record for 1.1.0, so the slim `work\` lost no file a test reads.
- Not run: the stand-alone tests (audio alone, real engines alone, the random-bytes test); no build, no installer, no game was started. `games\tools\sync_playbooks.py --check` was not run.
- Not done, on purpose, left for C0.1b: the public repository and the first push; the new README, CHANGELOG and PLAYTEST_LIST (tests pin today's README and CHANGELOG, so they change together); teaching `sync_playbooks.py` this folder; the rule of decision CD-16 in the master rule files; the line in MODEL_GUIDE.md; the lessons in the master `fixesforgames` (they are listed in `NEXT_PROMPT.txt`); copying the CD decisions and CQ items into the spec files.
- Blockers: none. Owner-needed later: real player names before C4.2 (college-08, CQ-1); optional: a CollegeFootballData key in C1.2, a braille display at the first listening (CQ-80).

## 2026-11-13, the planning session (before CP0)

- Phase and session: planning, done. Next: CP0, session C0.1 (the game folder and the public repository). See `NEXT_PROMPT.txt`.
- Status: the plan is written in `college-00-master-plan.md` to `college-08-open-questions-and-risks.md`; the owner's rules r1 to r14 are in `college.md`. No code was changed, no test was run, nothing was committed or pushed, no repository exists yet.
- The program: still the unchanged copy of NFL Football 4 version 1.0.0 in the subfolder `nfl4\` (its Git remote is still the NFL game's: commit and push nothing from it before C0.1).
- Blockers: none. Owner-needed later: the decision on real player names before C4.2 (college-08, CQ-1).
- This file was started by the planning session; C0.1 keeps it as the college game's state file when it moves the NFL game's own state files into `nfl-baseline\`.
