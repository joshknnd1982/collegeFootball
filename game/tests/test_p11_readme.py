"""The repository's README.md and its companions (P11, S11.1; CLAUDE.md 0.24 (3), section 10; nfl4 only). This is inspired by Jim Kitchen.

The README at the root of the game folder is the maintainer's own words, except the block between `<!-- keys:start -->` and `<!-- keys:end -->`,
which `game/tools/make_docs.py` writes from the master list of keys (game/key_list.py), like README_keys.md. These tests fail when the block
differs from the list, when a key of the list is missing, when a link of the README points at a file that is not there, when a text of the
repository's front still speaks for another game (the changelog and the notice were once Brain's), or when the README claims a release that
does not exist.
"""
import re
from pathlib import Path

from cfb.game import key_list as K

CODE = Path(__file__).resolve().parent.parent
GAME = CODE.parent
README = GAME / "README.md"


def readme_text() -> str:
    return README.read_bytes().decode("utf-8")


def test_the_readme_exists_with_lf_line_ends_and_the_attribution_and_the_notes():
    """College Football, session C0.1b (2026-12-10): the README speaks for the college game in development, which today still plays as
    NFL Football 4; the trademark notes name the NCAA, EA's college game, Madden NFL and the NFL."""
    text = readme_text()
    assert "\r" not in text and text.endswith("\n") and text.startswith("# College Football\n")
    for needed in ("This is inspired by Jim Kitchen", "blind from birth", "died in 2015", "MIT License", "If something goes wrong",
                   "Madden NFL is a trademark of Electronic Arts", "If a rights holder asks for them to be removed, they will be removed",
                   "NCAA is a trademark of the National Collegiate Athletic Association",
                   "EA Sports College Football is a trademark of Electronic Arts", "High school recruits in the Dynasty will always be made-up",
                   "https://github.com/joshknnd1982", "Status: in development", "still plays as NFL Football 4",
                   "](college-00-master-plan.md)", "](PLAYTEST_LIST.md)", "](nfl-baseline/)",
                   "Welcome to Josh Kennedy's college football", "python -m cfb",
                   "Kitchensinc Revival\\College Football", "never reads or writes that folder"):
        assert needed.lower() in text.lower(), needed
    assert "Status: released" not in text and "nfl-football-4-audio-game" not in text
    assert "nfl4" not in text, "C0.2 (D-1002): the package is cfb; the README names no nfl4 command or path"


def test_the_keys_block_is_what_the_generator_writes_and_has_every_key():
    text = readme_text()
    assert text == K.splice_readme(text)
    block = text[text.index(K.README_START):text.index(K.README_END)]
    assert block.startswith(K.README_START + "\n## Keys\n")
    for row in K.ROWS:
        assert "- **%s**" % row.keys in block and row.where in block and row.what[0].upper() + row.what[1:] in block, row.id
    assert block.count("\n- **") == len(K.ROWS)


def test_every_link_of_the_readme_points_at_a_file_that_is_in_the_repository():
    links = re.findall(r"\]\(([^)#]+)\)", readme_text())
    assert len(links) >= 10
    for link in links:
        if link.startswith("http"):
            continue
        assert (GAME / link).exists(), link


def test_the_front_of_the_repository_speaks_for_this_game_only():
    for path in (README, GAME / "CHANGELOG.md", GAME / "PLAYTEST_LIST.md", GAME / "SOUNDS_NOTICE.txt",
                 GAME / ".github" / "ISSUE_TEMPLATE" / "bug_report.md"):
        text = path.read_bytes().decode("utf-8")
        assert "My Brain" not in text and "Brain" not in text, path.name
    assert (GAME / "SOUNDS_NOTICE.txt").read_text(encoding="utf-8").startswith("College Football by Josh Kennedy, inspired by Jim Kitchen\n")  # C0.2
    bug = (GAME / ".github" / "ISSUE_TEMPLATE" / "bug_report.md").read_text(encoding="utf-8")
    assert "Something went wrong in College Football" in bug and "`cfb.exe --problem-report`" in bug and "nfl4" not in bug
    assert (GAME / "LICENSE").read_text(encoding="utf-8").startswith("MIT License\n\nCopyright (c) 2026 Josh Kennedy")


def test_no_text_a_reader_meets_calls_the_game_a_clone_or_a_new_version_of_jim_kitchens():
    """The owner, 2026-10-22: 'These games are my games now. They are loosely based on Jim Kitchen's games. They are not clones of Jim's games.'
    The files a player or a visitor reads, and the About of the game, say loosely inspired / loosely based; a code span
    is not a word of the text."""
    from cfb.game import extra_texts
    files = [README, GAME / "CHANGELOG.md", GAME / "PLAYTEST_LIST.md", GAME / "SOUNDS_NOTICE.txt", GAME / "release" / "installer_info.txt",
             GAME / ".github" / "ISSUE_TEMPLATE" / "bug_report.md", CODE / "CUSTOMIZE.md", CODE / "README_if_something_goes_wrong.md",
             CODE / "README_nfl_rules_and_franchise.md", CODE / "THIRD_PARTY_NOTICES.txt", CODE / "PLAYS_GUIDE.md"]
    texts = {path.name: path.read_bytes().decode("utf-8") for path in files}
    texts["About (in the game)"] = " ".join(extra_texts.ABOUT_LINES)
    for name, text in texts.items():
        text = re.sub(r"`[^`]*`|\]\([^)]*\)", "", text)                  # code spans, link targets and paths
        text = text.replace("it is not a clone or a copy of them", "")             # the README says so on purpose
        assert not re.search(r"\bclones?\b", text, re.IGNORECASE), name
        assert not re.search(r"new version of|remake|re-creation|recreation", text, re.IGNORECASE), name


def test_the_nfl_changelog_record_calls_the_versions_before_1_0_0_test_builds():
    """D-228 (2026-11-12): 1.0.0 was the NFL game's first full release; every version before it is a test build, never a release.
    College Football, C0.1b (2026-12-10): the NFL game's changelog is kept whole in nfl-baseline\\ as a record of the base."""
    text = (GAME / "nfl-baseline" / "CHANGELOG.md").read_text(encoding="utf-8")
    assert text.startswith("# Changelog") and "## 1.1.0 (2026-12-08, release)" in text
    headings = re.findall(r"^## (\d+)\.(\d+)\.(\d+) \(\d{4}-\d{2}-\d{2}, (test build|release)\)$", text, re.MULTILINE)
    assert headings
    for major, _minor, _patch, kind in headings:                       # after 1.0.0 a version may be a test build or a release
        assert int(major) >= 1 or kind == "test build", (major, _minor, _patch, kind)
    assert "## 1.0.0 (2026-11-12, release)" in text


def test_the_college_changelog_has_no_build_yet_and_says_test_builds_are_pre_releases():
    """C0.1b: no college build exists; the top section is Unreleased until the first test build (0.1.0, CD-13) renames it."""
    text = (GAME / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "published on GitHub as pre-releases" in text
    assert "\n## Unreleased (since NFL Football 4, released 2026-12-08)\n" in text
    assert not re.search(r"^## \d+\.\d+\.\d+ \(", text, re.MULTILINE)
    assert "](nfl-baseline/CHANGELOG.md)" in text and (GAME / "nfl-baseline" / "CHANGELOG.md").is_file()


def test_the_playtest_list_names_the_four_listening_gates():
    text = (GAME / "PLAYTEST_LIST.md").read_bytes().decode("utf-8")
    assert "\r" not in text and text.startswith("# Playtest list")
    for gate in ("## G3: test build 0.1.0", "## G4: test build 0.2.0", "## G5: test build 0.3.0", "## G6: test build 0.5.0"):
        assert gate in text, gate


def test_no_installer_or_archive_or_checksum_of_a_test_build_is_tracked_by_the_ignore_file():
    ignore = (GAME / ".gitignore").read_text(encoding="utf-8")
    for pattern in ("/release/*.exe", "/release/*.zip", "/release/checksums_test_*.txt", "/release/checksums_*.txt", "/original/"):
        assert pattern in ignore, pattern
