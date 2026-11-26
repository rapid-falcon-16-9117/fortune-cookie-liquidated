#!/usr/bin/env python3
"""Fortune Cookie for the Liquidated Trader — a make.fun entry.

Writes a single fortune cookie line to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The line: a freshly liquidated crypto trader cracks open a fortune
cookie at 3am. The stars tell him to hold — but the exchange already
sold his 2.4 BTC while he slept, and kept the change.
"""

import os
from pathlib import Path

LINE = (
    "Your stars say to hold: the exchange sold your 2.4 BTC at 3am "
    "while you slept and kept the change."
)


MAX_CHARS = 160  # the gate accepts UTF-8 text of 1 to 160 characters
MAX_WORDS = 20  # the brief caps the fortune at 20 words of plain text


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} characters, over the {MAX_CHARS} cap")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry line is {len(words)} words, over the {MAX_WORDS} cap")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
