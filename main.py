#!/usr/bin/env python3
"""Write the one-line robots-moved-in joke to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "My robot vacuum now pauses outside my bedroom door every morning, sighs "
    "through its dustbin, and leaves a performance review: "
    "'Crumb output up 40%. Do better.'"
)


MAX_CHARS = 240  # gate limit from RULES.txt


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is {MAX_CHARS}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        target = Path("/output")
    else:
        target = Path("./output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
