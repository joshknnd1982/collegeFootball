"""The draw fingerprint with `subs.rest_due` switched off (the computer never rests a man): runs another script of this folder that way.

Usage: <cfb-64 python> -I tools\\soaks\\fp_norest.py tools\\soaks\\draw_fingerprint.py <out.json>
(any script that prints or writes a fingerprint may be the first argument; the rest of the arguments go to it).
Written for NFL Football 4 in its issue-15 work (dq3_1115); kept for College Football.
"""
import runpy
import sys
from pathlib import Path

GAME = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(GAME / "src"), str(GAME / "tests")]
from cfb.extras import subs  # noqa: E402
subs.rest_due = lambda *a: False
script = sys.argv[1]
sys.argv = [script] + sys.argv[2:]
runpy.run_path(script, run_name="__main__")
