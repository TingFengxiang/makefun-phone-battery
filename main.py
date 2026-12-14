#!/usr/bin/env python3
"""Write the phone battery's verdict to /output/entry.txt.

Three percent, four hundred lunch photos, one epitaph.
"""
import os
from pathlib import Path

REMAINING = "Three percent left,"
SPENT = "and you spent me on 400 photos of your lunch;"
EPITAPH = "I die as I lived: documenting snacks."

ENTRY_LINE = f"{REMAINING} {SPENT} {EPITAPH}"


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
