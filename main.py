#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — rank-improve R3 entry.

Writes exactly one grandma text (no trailing newline) to entry.txt
inside the output directory. The grader mounts /output; local runs
can redirect with MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

# Final line, winner of the pairwise playoff in README.md: a
# text-report opening ("Cookie update:"), a 5-4-#5 countdown, and
# the last cookie filed in the sewing kit under 'buttons' — gentle
# mischief, named artifacts, and a second punch in the filing verb.
LINE = "Cookie update: hid 5 emergency cookies, Grandpa found 4. #5 is filed in my sewing kit under 'buttons.'"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
