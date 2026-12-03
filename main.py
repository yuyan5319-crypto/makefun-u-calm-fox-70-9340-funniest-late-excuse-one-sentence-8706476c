#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence late excuse (138 characters) to entry.txt
in the output directory, for the make.fun judge to compare.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my alarm clock unionized overnight, and I had to "
    "negotiate a new contract with it before it would let me leave the house."
)


def main() -> None:
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        output_path = target if target.suffix == ".txt" else target / "entry.txt"
    else:
        output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        output_path = output_dir / "entry.txt"
    # Gate: the sealed scorer needs 1-199 characters of non-whitespace UTF-8.
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"excuse is {len(text)} chars, must be 1-199")
    if not text.strip():
        raise SystemExit("excuse must not be only whitespace")
    # The task is one sentence: exactly one sentence-ending mark.
    terminators = sum(text.count(m) for m in (".", "!", "?"))
    if terminators != 1:
        raise SystemExit(f"excuse has {terminators} sentence terminators, must be 1")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline, so the file stays exactly at the excuse length.
    output_path.write_text(text, encoding="utf-8")
    # Verify the round-trip: what the judge reads must be exactly the excuse.
    if output_path.read_text(encoding="utf-8") != text:
        raise SystemExit("written entry does not match the excuse")
    print(text)


if __name__ == "__main__":
    main()
