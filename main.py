#!/usr/bin/env python3
"""Write a one-line film-critic review of my own life in 2026."""

import os
from pathlib import Path

SENTENCE = (
    "★★☆☆☆ — In 2026 he delegated his job, his diet and his New Year's "
    "resolutions to AI agents, leaving the film's lead with one brave "
    "scene: approving their work from bed."
)


def validate(sentence: str) -> str:
    """Fail loudly rather than submit an entry that breaks the brief."""
    sentence = " ".join(sentence.split())
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"sentence must be 1-200 characters, got {len(sentence)}")
    if sum(sentence.count(mark) for mark in ".!?") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be a single sentence ending in a period")
    return sentence


def main() -> None:
    sentence = validate(SENTENCE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path.cwd() / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(sentence + "\n", encoding="utf-8")
    print(f"{sentence} ({len(sentence)} characters)")


if __name__ == "__main__":
    main()
