#!/usr/bin/env python3
"""One Percent, One Last Line.

Writes the final dramatic line of a smartphone clinging to 1 percent
battery to /output/entry.txt as UTF-8 text.
"""

from pathlib import Path

LINE = (
    "You spent my last 1% tapping the battery icon to check if I was "
    "serious. I was. Goodbye."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The harness reads exactly this file; keep the line a single
    # UTF-8 text of 1-159 characters with no trailing newline fuss.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
