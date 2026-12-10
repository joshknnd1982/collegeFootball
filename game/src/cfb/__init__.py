"""College Football. This is inspired by Jim Kitchen ("NFL football version 4", Kitchens Inc).

Jim Kitchen, blind from birth, made his games free for the blind community; he died in 2015.
This is new code written from the behavior described in spec/GAME_SPEC.md (version 1.0, frozen); no original code.

Packages:
  game    pure logic and the key fields (no window, no sound card needed)
  speech  SAPI 5 (five speakers on one queue), NVDA and JAWS behind one manager
  audio   wav playback, pitch and pan (P7 S7.2 builds the original's seven sound slots on it)
  ui      the Win32 window that receives keys and typed characters
  data    per-user paths, settings, logging, the voice crash guard, the process's start and end
"""

VERSION = "0.1.0"          # C0.2, 2026-12-10: College Football begins at 0.1.0 (D-1002, CD-3), made from NFL Football 4 version 1.1.0 (its history: nfl-baseline, CHANGELOG.md)
TITLE = "College Football"
