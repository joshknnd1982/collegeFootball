r"""A sweep of the fast run (written for the NFL game's Franchise, kept for College Football; SX.8f): each argument is one setting, "NAME=VALUE;NAME=VALUE" (the names of
simulate_franchise_sx8f.OVERRIDES, a value written as Python), run for SEEDS leagues of SEASONS seasons, and one summary block is printed
and appended to work\sweep_sx8f_log.txt. The first argument is SEEDS x SEASONS, e.g. 100x20. "base" is the settings as they stand.
Usage: <venv python> work\sweep_sx8f.py 100x20 base "FR_DRAFT_WEAK=66" "FR_ROOKIE_RATING=(42,19)"
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "work", "soaks")
os.makedirs(REPORTS, exist_ok=True)
sys.path.insert(0, HERE)
KEYS = ("I8 rating", "I8 age", "I8 spread", "I8b", "I11 strengths", "I11 bottom three", "C-F1", "I5", "I2")


def main():
    seeds, seasons = (int(x) for x in sys.argv[1].split("x"))
    import simulate_franchise_sx8f as S
    log = open(os.path.join(REPORTS, "sweep_sx8f_log.txt"), "a", encoding="utf-8", newline="\n")
    for spec in sys.argv[2:]:
        for name in S.OVERRIDES:
            os.environ.pop(name, None)
        if spec != "base":
            for part in spec.split(";"):
                name, value = part.split("=", 1)
                os.environ[name.strip()] = value.strip()
        t0 = time.time()
        lines, verdicts = S.run_fast(seeds, seasons, 16)
        keep = [line for line in lines if any(line.startswith(("PASS %s" % k, "FAIL %s" % k)) for k in KEYS)]
        keep += [line for line in lines if line.startswith(("C-F5", "C-F6"))]
        table = [line for line in lines if line[:3].strip().isdigit() and "  " in line][:0]
        rows = [line for line in lines if line.split(" ")[0].strip().isdigit()]
        ratings = [float(line.split()[3]) for line in rows if len(line.split()) > 8]
        block = ["=== %s (%dx%d, %.0f s)" % (spec, seeds, seasons, time.time() - t0)] + keep
        if ratings:
            block.append("mean rating by season %.2f..%.2f" % (min(ratings), max(ratings)))
        text = "\n".join(block)
        print(text, flush=True)
        log.write(text + "\n")
        log.flush()
    log.close()


if __name__ == "__main__":
    main()
