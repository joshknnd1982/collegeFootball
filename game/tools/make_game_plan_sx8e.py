"""Work out the staff's game plan (nfl4 only, rule 0.13; NFL_FRANCHISE_DESIGN 8.1 T2, SX.8e) and write it as data.

For each opponent defense style (and Classic) the player's offense style that gains the most expected yards, and for each opponent
offense style (and Classic) the player's defense style that gives up the fewest, by the expected-yards yardstick of
tests/playbook_ev.py (the same yardstick that centered the styles in SX.7). No draw, no game: the result is frozen as
`FR_GAME_PLAN` in extras/tuning.py (the report below is the proof), and play only looks it up.

    <venv python> -I game\\tools\\make_game_plan_sx8e.py   writes work\\soaks\\make_game_plan_sx8e.txt (the report) and
                                                    work\\soaks\\game_plan_sx8e_data.txt (the dict to paste into tuning.py), prints a short summary
(Moved here from the work folder by C0.3: tests\\test_fr_todo.py reads it, and a fresh clone of the repository now runs that test.)

The value of an offense style `s` against a defense style `d`: the plays of both, each by its weight, on the row of the two plays'
families, moved by their combined (bounded) mods; the five families only (the quarterback runs are the player's choice). The
original's rule chooses the defense call (the six families with equal chances, as playbook_ev.style_value and defense_value count),
the style's defense only picks a play of that family by weight (playbook_flow.computer_defense); the Classic offense is the original's
mix of families (CLASSIC_MIX). Ties go to the style first in the order of the styles.
"""
import os
import sys

CLONE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # the game folder (game\tools\this file)
HERE = os.path.join(os.path.dirname(CLONE), "work", "soaks")           # the two reports go into the gitignored work folder
os.makedirs(HERE, exist_ok=True)
for path in (os.path.join(CLONE, "src"), os.path.join(CLONE, "tests")):
    if path not in sys.path:
        sys.path.insert(0, path)
sys.modules["numpy"] = None

import playbook_ev as EV  # noqa: E402
from cfb.extras import playbook_data as D  # noqa: E402
from cfb.extras import playbooks as PB  # noqa: E402

TABLE = PB.DEFAULT_TABLE
STYLES = [s.key for s in D.STYLES]                  # the order of the styles: pro, west, air, power, zone, option, pressure
CLASSIC = D.CLASSIC_KEY


def defense_choices(def_key: str, call: int) -> list:
    """The plays of the defense style that answer the call (the original's rule chooses the call family, the computer's style only
    picks a play of that family by weight: playbook_flow.computer_defense), as (play, share of the family's weight)."""
    plays = [(p, w) for p, w in TABLE.usable(def_key, "D") if p.family == call]
    total = sum(w for _p, w in plays)
    return [(p, w / total) for p, w in plays]


def offense_value(off_key: str, def_key: str) -> float:
    """Expected yards a play of the style `off_key` gains against the defense style `def_key` (or Classic): the offense plays by
    weight (the five families), the six calls with equal chances, the defense's play of the call's family by weight."""
    offense = [(p, w) for p, w in TABLE.usable(off_key, "O") if p.family <= 5]
    total_o = sum(w for _p, w in offense)
    value = 0.0
    for play, wo in offense:
        for call in range(1, 7):
            if def_key == CLASSIC:
                value += (wo / total_o) / 6 * EV.row_value(play.family, call, PB.side_mod(TABLE.styles[off_key], play, call))
                continue
            for dplay, share in defense_choices(def_key, call):
                mod = PB.combined(TABLE, off_key, play, def_key, dplay, play.family, call)
                value += (wo / total_o) / 6 * share * EV.row_value(play.family, call, mod)
    return value


def classic_offense_value(def_key: str) -> float:
    """What the original's offense mix gains against the defense style (the opponent's offense is Classic)."""
    if def_key == CLASSIC:
        return EV.classic_value()
    return EV.defense_value(TABLE, def_key)


def defense_allowed(def_key: str, off_key: str) -> float:
    """Expected yards the opponent's offense (a style, or Classic) gains against OUR defense style `def_key`."""
    if off_key == CLASSIC:
        return classic_offense_value(def_key)
    return offense_value(off_key, def_key)


def best(values: dict, higher: bool) -> str:
    keys = list(values)
    top = max(values.values()) if higher else min(values.values())
    return next(k for k in keys if abs(values[k] - top) < 1e-12)


def main() -> None:
    report = ["Game plan of the staff (NFL_FRANCHISE_DESIGN 8.1 T2, SX.8e): expected yards a play, the yardstick of tests/playbook_ev.py", ""]
    offense_plan, defense_plan = {}, {}
    report.append("Our OFFENSE style against the opponent's defense style (higher is better; the staff takes the highest)")
    for d in [CLASSIC] + STYLES:
        values = {s: offense_value(s, d) for s in STYLES}
        offense_plan[d] = best(values, True)
        report.append("  vs %-8s " % d + "  ".join("%s %.3f" % (s, v) for s, v in values.items()) + "   -> " + offense_plan[d])
    report.append("")
    report.append("Our DEFENSE style against the opponent's offense style (yards allowed, lower is better; the staff takes the lowest)")
    for o in [CLASSIC] + STYLES:
        values = {s: defense_allowed(s, o) for s in STYLES}
        defense_plan[o] = best(values, False)
        report.append("  vs %-8s " % o + "  ".join("%s %.3f" % (s, v) for s, v in values.items()) + "   -> " + defense_plan[o])
    report.append("")
    chosen = sorted(set(offense_plan.values()))
    report.append("offense styles ever recommended: %s; defense styles ever recommended: %s" % (chosen, sorted(set(defense_plan.values()))))
    spread = max(max(v for v in [offense_value(s, d) for s in STYLES]) - min(offense_value(s, d) for s in STYLES)
                 for d in [CLASSIC] + STYLES)
    report.append("the widest gap between the best and the worst offense style against one defense: %.3f yards a play" % spread)
    text = "\n".join(report) + "\n"
    with open(os.path.join(HERE, "make_game_plan_sx8e.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    lines = ["FR_GAME_PLAN = {", "    \"offense\": {" + ", ".join("\"%s\": \"%s\"" % (k, v) for k, v in offense_plan.items()) + "},",
             "    \"defense\": {" + ", ".join("\"%s\": \"%s\"" % (k, v) for k, v in defense_plan.items()) + "},", "}"]
    with open(os.path.join(HERE, "game_plan_sx8e_data.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")
    print(text)


if __name__ == "__main__":
    main()
