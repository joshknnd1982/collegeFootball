"""SX.14: how long the automatic save takes on the real disk (a whole simulated game, one write per play). Run with the venv's python -I."""
import random, statistics, sys, tempfile, time, pathlib
GAME = __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
sys.path.insert(0, GAME + "\\tests")
sys.path.insert(0, GAME + "\\src")
from cfb.data.files.store import FileProgramStore
from cfb.game.rules import CLASSIC
from nflrig import SimEngine, RecordingRules, QUARTERBACKS
from pagrig import make_rig

for kind in ("classic", "nfl"):
    root = pathlib.Path(tempfile.mkdtemp())
    store = FileProgramStore(str(root / "data"), str(root / "data" / "customize"))
    times, sizes = [], []

    def sink(record):
        t = time.perf_counter()
        ok = store.autosave(record)
        times.append((time.perf_counter() - t) * 1000)
        return ok
    rig = make_rig(root / "rig", rng=random.Random(7), fast=True, vtrnt=2)
    rules = CLASSIC if kind == "classic" else RecordingRules(penalties_on=True, onside_on=True, qb_on=True, playbooks_on=True)
    engine = SimEngine(rig.game, rules, quarterback_names=lambda s: QUARTERBACKS, autosave_sink=sink)
    rig.game.play_engine = engine
    engine.run()
    size = (root / "data" / "autosave.sav").stat().st_size
    print("%s: %d writes, median %.2f ms, p95 %.2f ms, max %.2f ms, file %d bytes" % (
        kind, len(times), statistics.median(times), sorted(times)[int(len(times) * .95)], max(times), size))
