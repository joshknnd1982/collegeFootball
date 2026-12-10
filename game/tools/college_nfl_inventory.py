"""The inventory of every NFL-specific place in College Football (C0.3, college-07; rule 0.43).

It reads the program (game\\src), its tests (game\\tests), its tools (game\\tools) and its data files and writes
spec\\COLLEGE_NFL_INVENTORY.tsv: one row for each place, with the columns

    area  file  line  kind  where  match  text

* area: the part of the program the place belongs to, the unit in which a later session converts it and switches the
  test of tests\\test_college_no_nfl_words.py on (src/cfb/<folder>, "tests", "tools", "data").
* kind: "word" (the league's name in any form: NFL, N. F. L., Super Bowl, Madden, AFC, NFC, a team nickname, nfl_ in a
  name), "number" (a size of the NFL league in a line that speaks of teams, weeks, a roster or divisions), "rule" (a rule
  or an economy of the NFL that college football does not have: the two-minute warning, the salary cap, the draft, the
  practice squad, injured reserve ...), "data" (a data file that holds the NFL's own content: one row for the file).
* where: "string" (a text literal: this is what a player can hear), "comment" (a comment or a docstring: a history note),
  "code" (a name or number in the code), "file" (a data file).
* line: the line number, or 1-N for a data file. match: the words found. text: the line, cut to 140 characters.

The inventory is a measure, not a verdict: the number and rule patterns are heuristics and over-report on purpose. The
test reads the same scan for the kind "word" in "string" places only (a text the player hears).

Usage (from the game folder, any Python 3.10 or newer, no package needed):
    py -3.14 -I tools\\college_nfl_inventory.py            writes ..\\spec\\COLLEGE_NFL_INVENTORY.tsv and prints the counts
    py -3.14 -I tools\\college_nfl_inventory.py --check    prints the counts only, writes nothing
"""
import ast
import io
import re
import sys
import tokenize
from pathlib import Path

GAME = Path(__file__).resolve().parents[1]
ROOT = GAME.parent
SRC = GAME / "src" / "cfb"
OUT = ROOT / "spec" / "COLLEGE_NFL_INVENTORY.tsv"

# the league's name, in every form the code and the voices use
WORD = re.compile(
    r"\bN\.\s?F\.\s?L\b\.?|\bNFL\b|\bSuper\s?Bowl\b|\bMadden\b|\bAFC\b|\bNFC\b|\bnfl4\b|[Nn]fl[_A-Z0-9]|[a-z_]nfl\b|\bnfl\b|"
    r"\b(?:Bengals|Ravens|Browns|Steelers|Texans|Colts|Jaguars|Titans|Bills|Dolphins|Patriots|Jets|Broncos|Chiefs|"
    r"Raiders|Chargers|Cowboys|Giants|Eagles|Commanders|Bears|Lions|Packers|Vikings|Falcons|Panthers|Saints|"
    r"Buccaneers|Cardinals|Rams|49ers|Seahawks)\b")
# a size of the NFL's league, only on a line that speaks of what it counts
NUMBER = [
    re.compile(r"range\(\s*1\s*,\s*33\s*\)|\bT32\b|\b32\s+(?:teams?|clubs?)\b|\b(?:teams?|clubs?)\b[^#\n]{0,40}\b32\b|\b32\b[^#\n]{0,40}\b(?:teams?|clubs?)\b"),
    re.compile(r"\b53\b[^#\n]{0,40}\b(?:roster|men|man|players?|active|squad)\b|\b(?:roster|men|man|players?|active|squad)\b[^#\n]{0,40}\b53\b"),
    re.compile(r"\b(?:17|18)\b[^#\n]{0,30}\b(?:weeks?|games?|bye|regular)\b|\b(?:weeks?|games?|bye|regular)\b[^#\n]{0,30}\b(?:17|18)\b"),
    re.compile(r"\b(?:8|four|4|eight)\b[^#\n]{0,25}\bdivisions?\b|\bdivisions?\b[^#\n]{0,25}\b(?:8|four|4|eight)\b"),
    re.compile(r"\b(?:7|14|12)\b[^#\n]{0,25}\b(?:seeds?|play-?offs?|wild)\b|\b(?:seeds?|play-?offs?)\b[^#\n]{0,25}\b(?:7|14|12)\b"),
]
# a rule or an economy that is the NFL's own
RULE = re.compile(
    r"two[- ]minute warning|\bsalary cap\b|\bcap space\b|\bfranchise tag|\bcompensatory\b|\bpractice squad\b|\binjured reserve\b|"
    r"\bwaivers?\b|\bdraft(?:ed|s|ee)?\b|\bfree agen(?:t|ts|cy)\b|\btrade deadline\b|\bwild ?card\b|\bbye weeks?\b|\bPro Bowl\b|"
    r"\bcontracts?\b|\bPUP\b|\bNFI\b|\bundrafted\b|\brookie (?:scale|contract|wage)", re.I)

DATA_FILES = [  # (path under the repository, what it is)
    "rosters", "calendars", "game/assets/data", "game/tools/roster_settlements.txt", "game/tools/free_agent_settlements.txt",
]
SKIP_DIRS = {"__pycache__", "data_unused"}
SKIP_FILES = {"college_nfl_inventory.py", "test_college_no_nfl_words.py"}


def area_of(path: Path) -> str:
    """The unit a later session converts: src/cfb/<folder> (the franchise and the plays are their own areas), tests, tools."""
    try:
        rel = path.relative_to(SRC)
        parts = rel.parts[:-1]
        if not parts:
            return "src/cfb"
        if parts[0] == "extras" and len(parts) > 1:
            return "src/cfb/extras/" + parts[1]
        return "src/cfb/" + parts[0]
    except ValueError:
        pass
    for name in ("tests", "tools"):
        try:
            path.relative_to(GAME / name)
            return ("tools/soaks" if "soaks" in path.parts else name)
        except ValueError:
            pass
    return "data"


def classify_lines(text: str) -> dict:
    """Line number -> "string", "comment" or "code" for every line that has a word: a docstring or a comment is a comment,
    a text literal is a string, the rest is code. A line with a text literal AND a comment is a string (the literal wins)."""
    where: dict = {}
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return where
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = getattr(node, "body", [])
            if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
                    and isinstance(body[0].value.value, str):
                docstrings.add(id(body[0].value))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            kind = "comment" if id(node) in docstrings else "string"
            for line in range(node.lineno, (node.end_lineno or node.lineno) + 1):
                if where.get(line) != "string":
                    where[line] = kind
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT and tok.start[0] not in where:
                where[tok.start[0]] = "comment"
    except (tokenize.TokenError, IndentationError):
        pass
    return where


def string_literals(text: str):
    """(line, literal) for each text literal that is not a docstring. A line that ends in "# nfl-ok" is left out."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return
    lines = text.split("\n")
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = getattr(node, "body", [])
            if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) \
                    and isinstance(body[0].value.value, str):
                docstrings.add(id(body[0].value))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docstrings:
            if "nfl-ok" in lines[node.lineno - 1]:
                continue
            yield node.lineno, node.value


def python_rows(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    where = classify_lines(text)
    area = area_of(path)
    rel = path.relative_to(ROOT).as_posix()
    for number, line in enumerate(text.split("\n"), 1):
        if not line.strip():
            continue
        place = where.get(number, "code")
        hits = []
        words = WORD.findall(line)
        if words:
            hits.append(("word", place, "|".join(sorted(set(w.strip() for w in words if isinstance(w, str))))[:60]))
        for pattern in NUMBER:
            found = pattern.search(line)
            if found:
                hits.append(("number", place, found.group(0)[:60]))
                break
        found = RULE.search(line)
        if found:
            hits.append(("rule", place, found.group(0)))
        for kind, place_, match in hits:
            yield area, rel, number, kind, place_, match, line.strip()[:140]


def data_rows():
    for entry in DATA_FILES:
        base = ROOT / entry
        files = [base] if base.is_file() else sorted(p for p in base.rglob("*.txt") if p.is_file()) if base.exists() else []
        for path in files:
            try:
                n = sum(1 for _ in path.open("rb"))
            except OSError:
                continue
            yield "data", path.relative_to(ROOT).as_posix(), "1-%d" % n, "data", "file", path.suffix or "file", "%d lines of the NFL's own content" % n


def all_rows():
    for folder in (SRC, GAME / "tests", GAME / "tools"):
        for path in sorted(folder.rglob("*.py")):
            if SKIP_DIRS & set(path.parts) or path.name in SKIP_FILES:
                continue
            yield from python_rows(path)
    yield from data_rows()


def main(argv) -> int:
    rows = list(all_rows())
    counts: dict = {}
    for area, _, _, kind, place, _, _ in rows:
        key = (area, kind)
        counts[key] = counts.get(key, 0) + 1
    if "--check" not in argv:
        with open(OUT, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("area\tfile\tline\tkind\twhere\tmatch\ttext\n")
            for row in rows:
                handle.write("\t".join(str(c).replace("\t", " ") for c in row) + "\n")
    areas = sorted({a for a, _ in counts})
    print("%-26s %6s %6s %6s %6s %7s" % ("area", "word", "number", "rule", "data", "strings"))
    spoken = {}
    for area, _, _, kind, place, _, _ in rows:
        if kind == "word" and place == "string":
            spoken[area] = spoken.get(area, 0) + 1
    for area in areas:
        print("%-26s %6d %6d %6d %6d %7d" % (area, counts.get((area, "word"), 0), counts.get((area, "number"), 0),
                                              counts.get((area, "rule"), 0), counts.get((area, "data"), 0), spoken.get(area, 0)))
    total = len(rows)
    print("total rows: %d; word places in a text literal: %d" % (total, sum(spoken.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
