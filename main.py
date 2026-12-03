#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence late excuse (138 characters) to entry.txt
in the output directory, for the make.fun judge to compare.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 a goose stole my car keys, flew them to a pond, "
    "and I had to trade a sandwich for their return before I could drive here."
)


def main() -> None:
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        output_path = target if target.suffix == ".txt" else target / "entry.txt"
    else:
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        output_path = output_dir / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write the excuse exactly, with no trailing newline, so the file
    # stays within the 199-character gate (138 characters).
    output_path.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
