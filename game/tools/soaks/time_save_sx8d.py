"""How long one write of league.sav takes in the middle of a draft (written for the NFL game's Franchise, kept for College Football; SX.8d): the check, the JSON, the disk."""
import os
import sys
import tempfile
import time

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
for path in (CLONE + r"\src", CLONE + r"\tests"):
    sys.path.insert(0, path)
sys.modules["numpy"] = None

from test_fr_draft import mid_draft  # noqa: E402
from cfb.extras.franchise.files import DiskFiles  # noqa: E402
from cfb.extras.franchise.store import FranchiseStore  # noqa: E402

league, draft = mid_draft(picks=120)
store = FranchiseStore(DiskFiles(tempfile.mkdtemp()), None)
store.league = league
store.strict = True
t0 = time.time()
n = 20
for _ in range(n):
    store.save()
per = (time.time() - t0) / n
print("one save: %.1f ms, the file %d bytes; 224 saves: %.1f seconds" % (per * 1000, len(league.to_json()), per * 224))
t0 = time.time()
for _ in range(n):
    league.check()
print("the check alone: %.1f ms" % ((time.time() - t0) / n * 1000))
