"""The fingerprint of the random draws of seeded whole games (written for NFL Football 4 in its session BC.2, D-180; kept for College Football).

Six seeded whole games are played on the test rig with comments OFF: three of Classic (the original's exact game, with a player who presses
keys at random) and three of the owner's mode (the rules mode with every extra on, both sides by the computer). For each the script
prints the number of random draws, the SHA-256 of the sequence of their sizes and the score.

The use: run it before and after a change that must NOT move a seeded game (a rename, a text change, the removal of a commentary pool,
a refactor) and compare the two outputs: they must be equal. A change that is meant to change the draws (a college rule, a college play)
moves the fingerprint on purpose; the session says so and records the new output (college-08, risk R-11: when Classic leaves in C3.1 its
three games leave with it and the college golden transcript of C3.9 takes over).

Usage, from any folder (it finds the game folder from its own place):
    <cfb-64 python> -I tools\\soaks\\draw_fingerprint.py <out.json>
The baseline of C0.3 (2026-12-10) is in tools\\soaks\\baseline\\draw_fingerprint_c03.json.
"""
import hashlib
import json
import random
import sys
from pathlib import Path

GAME = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(GAME / "src"), str(GAME / "tests")]

import tempfile                                                    # noqa: E402

from nflrig import QUARTERBACKS, RecordingRules, SimEngine         # noqa: E402
from pagrig import make_rig, play                                  # noqa: E402
from test_pag_games import lively_policy                           # noqa: E402


def digest(trace) -> str:
    return hashlib.sha256(",".join(str(n) for n in trace).encode()).hexdigest()


def classic(seed: int, player_seed: int, tmp: Path) -> dict:
    rig = make_rig(tmp, rng=random.Random(seed), vtrnt=2)
    rig.keys.policy = lively_policy(rig, player_seed)
    rig.game.comtog_source = lambda: 1
    rig.rnd.trace = []
    result = play(rig)
    return {"draws": len(rig.rnd.trace), "sha256": digest(rig.rnd.trace), "scores": repr(result.scores)}


def nfl(seed: int, tmp: Path) -> dict:
    rig = make_rig(tmp, rng=random.Random(seed), fast=True, vtrnt=2, gtp=1)
    rig.game.comtog_source = lambda: 1
    rig.rnd.trace = []
    rules = RecordingRules(penalties_on=True, onside_on=True, qb_on=True, challenges_on=True, playbooks_on=True,
                           broadcast_on=True, stadium_on=True)
    engine = SimEngine(rig.game, rules, quarterback_names=lambda state: QUARTERBACKS)
    rig.game.play_engine = engine
    try:
        result = engine.run()
    finally:
        rig.game.play_engine = None
    return {"draws": len(rig.rnd.trace), "sha256": digest(rig.rnd.trace), "scores": repr(getattr(result, "scores", result))}


def main(out: str) -> None:
    report = {}
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        for seed, player_seed in ((2034, 3034), (11, 12), (77, 78)):
            report["classic_%d" % seed] = classic(seed, player_seed, base / ("c%d" % seed))
        for seed in (2034, 11, 77):
            report["nfl_%d" % seed] = nfl(seed, base / ("n%d" % seed))
    Path(out).write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
