"""The college requirements of session C1.5 (spec/COLLEGE_REQUIREMENTS.partNN.md, D-1053).

This is inspired by Jim Kitchen.

The plan files are the register of the IDs: every CR item of college-02, CF item of college-04 and DY item of
college-06 is one line "- <ID> ..." there. The requirements file has every one of them exactly once, each with a
verdict (IN 1.0, OPTIONAL, LATER, NOT BUILT), the sessions that build it and the test that will prove it, and no ID
that the plan lacks. It also names every standing rule 0.10 to 0.44 and every open question of the college game, and
its counts section agrees with its lines. Every part is ASCII, LF and under 55,000 bytes (AGENTS.md: no part past
55 KB).

C1.6 (D-1060) froze the file as version 1 after its audit (spec/COLLEGE_REQUIREMENTS_AUDIT.md): part 1 carries the
frozen status line, and from then on an item changes only through a decision that names it. The audit found 37
items with no design session and two whose design session could come after their build, so every IN 1.0 and
OPTIONAL item now has a design session, and one first built in CP3 or CP4 is designed in a session that college-07
runs before that phase (CP3 needs only C2.1 and C2.2; test build 0.1.0 comes after C2.5 too).
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / "spec"
PLANS = {"CR": ROOT / "college-02-rules-ncaa-vs-nfl.md",
         "CF": ROOT / "college-04-features-cfb27.md",
         "DY": ROOT / "college-06-dynasty-mode.md"}
PLAN_ITEM = re.compile(r"^- (CR|CF|DY)-(\d+)\b", re.M)
ITEM = re.compile(r"^- ((?:CR|CF|DY)-\d+) (.*)$", re.M)
VERDICTS = ("IN 1.0", "OPTIONAL", "LATER", "NOT BUILT")
VERDICT = re.compile(r"Verdict: (IN 1\.0|OPTIONAL|LATER|NOT BUILT)( \(([^)]*(?:\([^)]*\)[^)]*)*)\))?\.")
SESSION = re.compile(r"^(C0\.1b?|C0\.[23]|C1\.[1-6]|C1\.3[ab]|C2\.[1-36]|C2\.4[a-e]|C2\.5|C3\.[1-9]|C4\.[1-6]"
                     r"|C5\.[1-6]|C6\.[124]|C6\.3[ab]|C7\.(?:[1-9]|1[0-3])|C8\.[1-3]|C9\.1|C10\.1|C11\.[12]"
                     r"|C12\.[1-7]|CP12|upkeep)$")
BUILDS = ("0.1.0", "0.2.0", "0.3.0", "0.5.0")
FROZEN = "Status: Version 1, frozen 2026-12-11 in session C1.6 (D-1060)."
# college-07: CP3 needs only C2.1 and C2.2; CP4 (test build 0.1.0) also comes after C2.5.
DESIGNED_BEFORE = {"C3.": {"C2.1", "C2.2"}, "C4.": {"C2.1", "C2.2", "C2.5"}}


def parts():
    found = sorted(SPEC.glob("COLLEGE_REQUIREMENTS.part*.md"))
    assert found, "spec/COLLEGE_REQUIREMENTS.part01.md is missing"
    return found


def whole_text():
    return "\n".join(p.read_text(encoding="ascii") for p in parts())


def items():
    return ITEM.findall(whole_text())


def plan_ids():
    ids = []
    for prefix, path in PLANS.items():
        found = [f"{p}-{n}" for p, n in PLAN_ITEM.findall(path.read_text(encoding="utf-8"))]
        assert found and all(i.startswith(prefix + "-") for i in found), path.name
        ids += found
    return ids


def field(body, name):
    match = re.search(rf"\b{name}: (.*?)\.(?= [A-Z][a-z]+(?: [a-z]+)?: |$)", body)
    return match.group(1) if match else None


def test_parts_are_ascii_lf_and_small():
    for path in parts():
        data = path.read_bytes()
        assert len(data) < 55_000, path.name
        assert b"\r" not in data, path.name
        data.decode("ascii")


def test_every_plan_id_is_there_once_and_no_other():
    plan = plan_ids()
    assert len(plan) == len(set(plan)), "an ID is twice in the plan files"
    got = [i for i, _ in items()]
    twice = sorted({i for i in got if got.count(i) > 1})
    assert not twice, f"twice in the requirements: {twice}"
    missing = sorted(set(plan) - set(got))
    assert not missing, f"missing from the requirements: {missing}"
    extra = sorted(set(got) - set(plan))
    assert not extra, f"not in the plan files: {extra}"


def test_every_item_has_a_verdict_sessions_and_a_test():
    for item_id, body in items():
        verdict = VERDICT.search(body)
        assert verdict, f"{item_id}: no verdict"
        word, reason = verdict.group(1), verdict.group(3)
        if word != "IN 1.0":
            assert reason, f"{item_id}: {word} without its reason"
        build = field(body, "Build")
        assert build, f"{item_id}: no Build field"
        test = field(body, "Test")
        assert test, f"{item_id}: no Test field"
        heard = field(body, "First heard")
        if word == "NOT BUILT":
            assert build == "none" and heard == "never", item_id
            continue
        if word in ("IN 1.0", "OPTIONAL"):
            assert heard in BUILDS, f"{item_id}: first heard {heard!r}"
            assert not test.startswith("in its phase"), f"{item_id}: no real test"
        for name in [s.strip() for s in build.split(",")]:
            assert SESSION.match(name), f"{item_id}: unknown build session {name!r}"
        design = field(body, "Design")
        if design:
            for name in [s.strip() for s in design.split(",")]:
                assert SESSION.match(name), f"{item_id}: unknown design session {name!r}"


def test_the_file_is_frozen_as_version_1():
    lines = parts()[0].read_text(encoding="ascii").splitlines()
    status = [line for line in lines if line.startswith("Status: ")]
    assert len(status) == 1 and status[0].startswith(FROZEN), status
    assert "DRAFT" not in whole_text()
    decisions = "\n".join(p.read_text(encoding="utf-8") for p in SPEC.glob("DECISIONS.part*.md"))
    assert re.search(r"^- \*\*D-1060 .*frozen", decisions, re.M), "D-1060, the freeze, is not recorded"
    assert (SPEC / "COLLEGE_REQUIREMENTS_AUDIT.md").is_file()


def test_every_built_item_is_designed_before_its_build():
    for item_id, body in items():
        word = VERDICT.search(body).group(1)
        if word not in ("IN 1.0", "OPTIONAL"):
            continue
        design = field(body, "Design")
        assert design, f"{item_id}: no design session"
        designs = {s.strip() for s in design.split(",")}
        first = field(body, "Build").split(",")[0].strip()
        for phase, allowed in DESIGNED_BEFORE.items():
            if first.startswith(phase):
                assert designs & allowed, f"{item_id}: built in {first}, designed only in {sorted(designs)}"


def test_no_note_is_left_for_the_writer():
    text = whole_text()
    for mark in ("SESSION?", "MISSING", "TODO", "best guess", "Lead may", "lead may", "lead must"):
        assert mark not in text, mark


def test_every_standing_rule_has_its_college_form():
    text = parts()[0].read_text(encoding="ascii")
    section = text[text.index("## 5. "):]
    named = set()
    for head in re.findall(r"^- (0\.\d+(?:(?:, | and )0\.\d+(?:\.\d+)?)*)", section, re.M):
        named |= set(re.findall(r"0\.\d+", head))
    for number in range(10, 45):
        assert f"0.{number}" in named, f"rule 0.{number}"


def test_every_open_question_is_named():
    asked = set()
    for path in SPEC.glob("OPEN_QUESTIONS.part*.md"):
        asked |= set(re.findall(r"^- \*\*(Q-1\d{3})\b", path.read_text(encoding="utf-8"), re.M))
    assert "Q-1000" in asked and "Q-1046" in asked
    text = whole_text()
    section = text[text.index("## 11. "):text.index("## 12. ")]
    for question in sorted(asked):
        assert question in section, question


def test_the_counts_agree_with_the_lines():
    text = whole_text()
    by_kind = {}
    for item_id, body in items():
        kind = item_id.split("-")[0]
        word = VERDICT.search(body).group(1)
        by_kind.setdefault(kind, dict.fromkeys(VERDICTS, 0))[word] += 1
    for kind, counts in by_kind.items():
        total = sum(counts.values())
        line = (f"- {kind}: {total} items: IN 1.0 {counts['IN 1.0']}, OPTIONAL {counts['OPTIONAL']}, "
                f"LATER {counts['LATER']}, NOT BUILT {counts['NOT BUILT']}.")
        assert line in text, line
    assert f"- All: {sum(sum(c.values()) for c in by_kind.values())} items." in text
