#!/usr/bin/env python3
"""Write a one-line film-critic review of my own life in 2026."""

import os
from pathlib import Path

SENTENCE = (
    "★★☆☆☆ — In 2026 he delegated his job, his diet and his New Year's "
    "resolutions to AI agents, leaving the film's lead with one brave "
    "scene: approving their work from bed."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path.cwd() / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
