#!/usr/bin/env python3
"""What a phone battery at 3% really thinks, 25 words max.

A deadpan witness to the whole day. Standard library only,
deterministic, no network.
Revised after gate check: within 25 words.
"""

import os
from pathlib import Path

LINE = (
    "Three percent left, and you spent me on 400 photos of "
    "your lunch and a flashlight app at noon."
)
MAX_WORDS = 25
ANCHORS = ("three percent", "lunch", "flashlight")


def validate(line):
    """Gate: single trimmed line, word cap held, receipts kept."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words over the {MAX_WORDS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "noon" not in lowered:
        raise ValueError("the flashlight lost its alibi")
    # Receipts, not complaints: 400 lunch photos and a noon
    # flashlight are choices the battery can itemise at 3%.
    assert "400" in line and "photos" in lowered
    assert "spent me" in lowered, "the battery keeps the ledger"
    assert len(words) <= 25, "the cap is the contest rule"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"battery fading, {len(line.split())} words, charger please")


if __name__ == "__main__":
    main()
