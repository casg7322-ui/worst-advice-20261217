#!/usr/bin/env python3
"""Write the one-line worst-advice confession to entry.txt."""

import os
from pathlib import Path

LINE = (
    "'Never look a gift horse in the mouth,' Dad said; "
    "mine needed $2,000 of dentistry and now sleeps in my garage."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-140 characters (newline included below).
    assert "\n" not in LINE and 1 <= len(LINE) + 1 <= 140
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
