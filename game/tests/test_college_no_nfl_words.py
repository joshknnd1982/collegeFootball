"""No NFL word in a text the player hears, area by area (C0.3, college-07; rule 0.43).

The inventory script `game\\tools\\college_nfl_inventory.py` finds every place that names the NFL (spec\\COLLEGE_NFL_INVENTORY.tsv).
This test is the guard that the conversion sessions switch on: ENABLED_AREAS names the areas of `src\\cfb` that no longer
say an NFL word in any text literal (a name, a sentence, a team nickname). It is EMPTY today (the program still plays as
NFL Football 4 apart from its name, D-1021), so the guard passes by saying nothing; each session that converts an area
adds that area to ENABLED_AREAS in the same commit, and from then on a text literal with an NFL word in it fails the suite.
A place that must keep the word on purpose (the original's own line under an `_ORIGINAL` name, rule 0.18) ends its line
with the comment `# nfl-ok`.

The other tests here prove the guard can fail: they run the same scan on synthetic files and on areas that are not yet converted.
"""
import importlib.util
import sys
from pathlib import Path

import pytest

GAME_ROOT = Path(__file__).resolve().parents[2]
TOOL = GAME_ROOT / "game" / "tools" / "college_nfl_inventory.py"

# The areas of src\cfb that are converted (their folder names, as the inventory's "area" column gives them, a prefix
# covers every folder under it). C3.x switches on "src/cfb/game" and so on, one area at a time.
ENABLED_AREAS: frozenset = frozenset()


def load_inventory():
    spec = importlib.util.spec_from_file_location("college_nfl_inventory", TOOL)
    module = importlib.util.module_from_spec(spec)
    sys.modules["college_nfl_inventory"] = module
    spec.loader.exec_module(module)
    return module


def spoken_words(inv, path: Path):
    """(line, literal) of every text literal of a file that has an NFL word in it."""
    text = path.read_text(encoding="utf-8", errors="replace")
    return [(line, literal) for line, literal in inv.string_literals(text) if inv.WORD.search(literal)]


def in_area(inv, path: Path, areas) -> bool:
    area = inv.area_of(path)
    return any(area == a or area.startswith(a + "/") for a in areas)


def violations(inv, areas):
    found = []
    for path in sorted(inv.SRC.rglob("*.py")):
        if "__pycache__" in path.parts or not in_area(inv, path, areas):
            continue
        for line, literal in spoken_words(inv, path):
            found.append("%s:%d: %s" % (path.relative_to(GAME_ROOT).as_posix(), line, literal[:80]))
    return found


def test_the_converted_areas_say_no_nfl_word_in_a_text_literal():
    inv = load_inventory()
    assert violations(inv, ENABLED_AREAS) == []


def test_the_enabled_areas_are_real_areas_of_the_program():
    inv = load_inventory()
    areas = {inv.area_of(p) for p in inv.SRC.rglob("*.py") if "__pycache__" not in p.parts}
    for enabled in ENABLED_AREAS:
        assert any(a == enabled or a.startswith(enabled + "/") for a in areas), enabled


def test_the_scan_finds_an_nfl_word_in_a_text_literal(tmp_path):
    inv = load_inventory()
    sample = tmp_path / "sample.py"
    sample.write_text('"""Docstring says NFL and is a history note."""\n'
                      "# a comment about the N. F. L. is a history note\n"
                      "SAID = 'Welcome to N. F. L. football'\n"
                      "TEAM = \"the Bengals kick off\"\n"
                      "KEPT = 'the Super Bowl'  # nfl-ok\n"
                      "CLEAN = 'Welcome to college football'\n", encoding="utf-8")
    found = spoken_words(inv, sample)
    assert [line for line, _ in found] == [3, 4]                    # the docstring, the comment, the pragma line and the clean text are not found


def test_the_scan_sees_every_name_of_the_league(tmp_path):
    inv = load_inventory()
    for text in ("NFL", "N. F. L.", "N.F.L.", "Super Bowl", "Madden", "AFC North", "the NFC", "Cowboys"):
        assert inv.WORD.search(text), text
    for text in ("college football", "the Big Ten", "conference", "informal", "inflate the score"):
        assert not inv.WORD.search(text), text


def test_today_the_program_still_has_nfl_words_in_its_texts():
    """Not a wish: a measurement. It fails when the count falls to zero by accident (a broken scan) so that the guard cannot
    pass for the wrong reason; the session that converts the last area deletes this test in the same commit."""
    inv = load_inventory()
    today = violations(inv, {"src/cfb"})
    assert len(today) > 100, len(today)


def test_the_inventory_file_is_the_script_s_output():
    """spec\\COLLEGE_NFL_INVENTORY.tsv has the header the script writes and a row for every kind; it is written again by
    `py -3.14 -I tools\\college_nfl_inventory.py` after a conversion step."""
    path = GAME_ROOT / "spec" / "COLLEGE_NFL_INVENTORY.tsv"
    if not path.exists():
        pytest.skip("the inventory is not in this copy of the project")
    lines = path.read_text(encoding="utf-8").split("\n")
    assert lines[0] == "area\tfile\tline\tkind\twhere\tmatch\ttext"
    kinds = {line.split("\t")[3] for line in lines[1:] if line.count("\t") == 6}
    assert kinds == {"word", "number", "rule", "data"}
