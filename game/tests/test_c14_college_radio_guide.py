"""The college radio style guide of session C1.4 (spec/RADIO_COLLEGE_FOOTBALL_STYLE.md, AGENTS.md 0.33, playbook 7.24).

This is inspired by Jim Kitchen.

The guide is the authority for the college broadcast (D-1051): its headings follow the shared template, it says where the
transcripts are, and every example line of its section 5 already obeys the game's text rules (ASCII, at most 150
characters, no digit, no bracket outside the <placeholders>, no line twice). When the gitignored transcripts are on this
PC (work/radio), no run of eight words of the guide outside its Sources section may be in any of them (rule 0.33: a real
broadcast is never quoted); on another PC that check is skipped.
"""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
GUIDE = ROOT / "spec" / "RADIO_COLLEGE_FOOTBALL_STYLE.md"
RADIO = ROOT / "work" / "radio"
HEADINGS = ("## 1. Sources studied", "## 2. Numbers", "## 3. The shape of a broadcast", "## 4. The voice",
            "## 5. Recurring moves", "## 6. Filler and atmosphere", "## 7. What the game takes",
            "## 8. Checks the lines pass")
WORD = re.compile(r"[a-z']+|\d+")
STOP = re.compile(r"\b(damn|hell|crap|bet|betting|odds|spread|wager|beer|casino|lottery)\b", re.I)


def guide_text():
    return GUIDE.read_text(encoding="utf-8")


def examples():
    return re.findall(r'Example: "([^"]+)"', guide_text())


def test_guide_has_every_heading_and_names_the_method():
    text = guide_text()
    for heading in HEADINGS:
        assert heading in text, heading
    positions = [text.index(h) for h in HEADINGS]
    assert positions == sorted(positions)
    assert "Whisper" in text and "work\\radio" in text
    assert "\r" not in text


def test_example_lines_obey_the_text_rules():
    lines = examples()
    assert len(lines) >= 15
    assert len(lines) == len(set(lines))
    for line in lines:
        bare = re.sub(r"<[a-z_]+>", "x", line)
        assert 2 <= len(line) <= 150, line
        assert line.isascii(), line
        assert not re.search(r"\d|[\[\]{}()]", bare), line
        assert not STOP.search(line), line


def test_example_sentences_stay_in_the_measured_band():
    sentences = [s for line in examples() for s in re.split(r"(?<=[.!?])\s+", line) if s.strip()]
    lengths = sorted(len(s.split()) for s in sentences)
    median = lengths[len(lengths) // 2]
    ninetieth = lengths[min(len(lengths) - 1, int(len(lengths) * 0.9))]
    assert median <= 13 and ninetieth <= 22, (median, ninetieth)


def transcript_paths():
    if not RADIO.is_dir():
        return []
    return sorted(list(RADIO.glob("c[0-9]_*.md")) + list(RADIO.glob("sb_*.md")))


def test_no_eight_words_of_a_transcript():
    paths = transcript_paths()
    if not paths:
        pytest.skip("the gitignored transcripts are not on this PC")
    grams = set()
    for path in paths:
        text = re.sub(r"(?m)^\[[\d:]+\]\s*", "", path.read_text(encoding="utf-8"))
        words = WORD.findall(text.lower())
        grams.update(" ".join(words[i:i + 8]) for i in range(len(words) - 7))
    body = re.sub(r"(?s)## 1\. Sources studied.*?(?=\n## 2\.)", "", guide_text())
    words = WORD.findall(body.lower())
    found = [" ".join(words[i:i + 8]) for i in range(len(words) - 7) if " ".join(words[i:i + 8]) in grams]
    assert not found, found[:5]
