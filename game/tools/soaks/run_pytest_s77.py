"""Run the clone's tests from the clone folder with numpy blocked (CLAUDE.md 0.11, B-X12, B-T34: no cd in the shell).

Usage: <venv python> game\\tools\\soaks\\run_pytest_s77.py [pytest arguments]
The default arguments are "-q". The process exits with pytest's exit code.
"""
import os
import sys

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
os.chdir(CLONE)
sys.modules["numpy"] = None           # the default build needs no numpy: any import of it fails here
import pytest  # noqa: E402

args = sys.argv[1:] or ["-q"]
sys.exit(pytest.main(args))
