"""What one whole game costs today, in computer time and in listening time (C0.3; college-04 CF-93, CF-94; Q-1031).

Seeded whole games on the test rig (the real engine, the owner's mode with every extra on: penalties, onside kicks,
quarterback runs, challenges, playbooks, the radio broadcast and the stadium), played two ways:

* `fast`: both sides by the computer on the fast virtual clock, as every calibration plays (the wall seconds of one game,
  the counted plays, the spoken characters);
* `ear`: the player's side by a key policy (Enter or a digit, as the tests' random policy), the virtual clock at its true pace and
  the fake voice taking `seconds per character` to speak: the game's length IN MINUTES TO HEAR when the player decides at once.
  A real player also thinks before he chooses: the report counts the key waits so that a session can add his think time.

A voice at 180 words a minute speaks about 16.5 characters a second (0.06 s a character, a screen reader's usual rate), at
300 words a minute 27.5 (0.036 s, a fast user).

Usage (from the game folder, 64-bit environment, nothing else running):
    py -I tools\\soaks\\measure_game_time.py fast <games> [<first seed>]
    py -I tools\\soaks\\measure_game_time.py ear <games> [<seconds per character>] [<first seed>]
The report is written to work\\soaks\\measure_game_time_<mode>.txt and printed.
"""
import os
import random
import statistics
import sys
import tempfile
import time
from pathlib import Path

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
REPORTS = os.path.join(os.path.dirname(CLONE), "work", "soaks")
os.makedirs(REPORTS, exist_ok=True)
for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests")):
    if path not in sys.path:
        sys.path.insert(0, path)
sys.modules["numpy"] = None

EXTRAS = dict(penalties_on=True, onside_on=True, qb_on=True, challenges_on=True, playbooks_on=True, broadcast_on=True,
              stadium_on=True)


def spoken_characters(rig) -> int:
    return sum(len(item[0]) for item in rig.sapi.said)


def fast_game(seed: int, folder: Path) -> dict:
    from nflrig import QUARTERBACKS, RecordingRules, SimEngine
    from pagrig import make_rig
    rig = make_rig(folder, rng=random.Random(seed), fast=True, vtrnt=2, gtp=1)
    rig.game.comtog_source = lambda: 1
    rules = RecordingRules(**EXTRAS)
    engine = SimEngine(rig.game, rules, quarterback_names=lambda state: QUARTERBACKS)
    rig.game.play_engine = engine
    started = time.perf_counter()
    try:
        result = engine.run()
    finally:
        rig.game.play_engine = None
    wall = time.perf_counter() - started
    return {"seed": seed, "wall": wall, "plays": len(engine.steps), "chars": spoken_characters(rig),
            "virtual": rig.clock.now - 1000.0, "scores": repr(getattr(result, "scores", result))}


def ear_game(seed: int, per_char: float, folder: Path) -> dict:
    from nflrig import QUARTERBACKS, RecordingRules
    from pagrig import make_rig, random_policy
    from cfb.game.pag import PlayEngine
    rig = make_rig(folder, rng=random.Random(seed), fast=False, vtrnt=2, gtp=1, speech_per_char=per_char,
                   policy=random_policy(seed + 1000))
    rig.game.comtog_source = lambda: 1
    rules = RecordingRules(**EXTRAS)
    engine = PlayEngine(rig.game, rules, quarterback_names=lambda state: QUARTERBACKS)
    rig.game.play_engine = engine
    start = rig.clock.now
    started = time.perf_counter()
    try:
        result = engine.run()
    finally:
        rig.game.play_engine = None
    wall = time.perf_counter() - started
    return {"seed": seed, "wall": wall, "virtual": rig.clock.now - start, "chars": spoken_characters(rig),
            "waits": rig.keys.waits, "scores": repr(getattr(result, "scores", result))}


def main(argv) -> int:
    mode = argv[0] if argv else "fast"
    games = int(argv[1]) if len(argv) > 1 else 5
    if mode == "fast":
        first = int(argv[2]) if len(argv) > 2 else 1
        per_char = None
    else:
        per_char = float(argv[2]) if len(argv) > 2 else 0.06
        first = int(argv[3]) if len(argv) > 3 else 1
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for seed in range(first, first + games):
            folder = Path(tmp) / ("g%d" % seed)
            rows.append(fast_game(seed, folder) if mode == "fast" else ear_game(seed, per_char, folder))
            print(rows[-1], flush=True)
    lines = ["# measure_game_time %s, %d games from seed %d%s" % (mode, games, first, "" if per_char is None else ", %.3f s a character" % per_char)]
    lines.append("wall seconds a game: mean %.1f, min %.1f, max %.1f" % (statistics.mean(r["wall"] for r in rows),
                                                                      min(r["wall"] for r in rows), max(r["wall"] for r in rows)))
    lines.append("spoken characters a game: mean %d" % statistics.mean(r["chars"] for r in rows))
    if mode == "fast":
        lines.append("counted plays a game: mean %.1f, min %d, max %d" % (statistics.mean(r["plays"] for r in rows),
                                                                          min(r["plays"] for r in rows), max(r["plays"] for r in rows)))
    else:
        minutes = [r["virtual"] / 60 for r in rows]
        lines.append("MINUTES TO HEAR a game (the player decides at once): mean %.1f, min %.1f, max %.1f" % (
            statistics.mean(minutes), min(minutes), max(minutes)))
        lines.append("key waits a game: mean %.0f (at 4 seconds of thought each: +%.1f minutes)" % (
            statistics.mean(r["waits"] for r in rows), statistics.mean(r["waits"] for r in rows) * 4 / 60))
    text = "\n".join(lines) + "\n"
    with open(os.path.join(REPORTS, "measure_game_time_%s.txt" % mode), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
