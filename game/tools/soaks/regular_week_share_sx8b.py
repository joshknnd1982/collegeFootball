"""The exact win share of the stronger team in a regular week of the Franchise (written for the NFL game's Franchise, kept for College Football; NFL_FRANCHISE_DESIGN 5.2 and 5.4
C-F2, SX.8b). Not a simulation: the engine's draws enumerated. Team A draws an index a = 1 to 32 (each 1 in 32), team B draws b again
while T(b') = T(a') (the original's redraw, on the shifted indices a' = clamp(a + shift(A)), b' = clamp(b + shift(B))), and the
higher index wins. With shifts of the two teams from their z (distance from the league's mean in standard deviations):

    shift(z) = sign(z) * min(MAX, round_half_up(|z| * PER_SD))

Usage: <venv python> game\\tools\\soaks\\regular_week_share_sx8b.py [PER_SD] [MAX]   (defaults: the values of extras\\tuning.py)
Prints the share of the stronger team for a gap of 0.25 to 4 standard deviations, the two teams placed symmetrically (z = +-gap / 2),
and for a team z standard deviations above an average team.
"""
import math
import os
import sys
from fractions import Fraction

CLONE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # the game folder (game\tools\soaks\this file)
sys.path.insert(0, os.path.join(CLONE, "src"))
sys.modules["numpy"] = None
from cfb.extras import tuning  # noqa: E402
from cfb.game.playoffs import SCORE_TABLE  # noqa: E402

TABLE = SCORE_TABLE


def shift(z: float, per_sd: float, cap: int) -> int:
    value = int(math.floor(abs(z) * per_sd + 0.5))
    value = min(cap, value)
    return value if z >= 0 else -value


def share(shift_a: int, shift_b: int) -> Fraction:
    """P(team A wins) when A's index is shifted by shift_a and B's by shift_b."""
    total = Fraction(0)
    for a in range(1, 33):
        a1 = max(1, min(32, a + shift_a))
        candidates = [b for b in range(1, 33) if TABLE[max(1, min(32, b + shift_b)) - 1] != TABLE[a1 - 1]]
        wins = sum(1 for b in candidates if a1 > max(1, min(32, b + shift_b)))
        total += Fraction(wins, len(candidates)) / 32
    return total


def main() -> None:
    per_sd = float(sys.argv[1]) if len(sys.argv) > 1 else tuning.FR_SHIFT_PER_SD
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else tuning.FR_SHIFT_MAX
    print("shift per standard deviation %g, at most %d places" % (per_sd, cap))
    print("equal teams: %.4f" % float(share(0, 0)))
    print("gap in sd   shifts (stronger, weaker)   share of the stronger (symmetric)   share of a team z above an average team")
    for tenths in (2, 5, 7, 10, 12, 15, 17, 20, 25, 30, 40):
        gap = tenths / 10
        a, b = shift(gap / 2, per_sd, cap), shift(-gap / 2, per_sd, cap)
        vs_average = share(shift(gap, per_sd, cap), 0)
        print("%5.2f       (%+d, %+d)                    %.4f                          %.4f" % (gap, a, b, float(share(a, b)), float(vs_average)))


if __name__ == "__main__":
    main()
