#!/usr/bin/env python3
"""Rename the Planet — one funny new name for Mars, plus the why, in one line.

The program writes exactly one line to /output/entry.txt: under 200
characters, no trailing newline, so the gate scorer sees a valid entry.
"""

import os

LINE = (
    "Renaming Mars 'The Landlord' \u2014 red, dusty, charges rent in oxygen, "
    "and still hasn't fixed the heating after four billion years."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip() == LINE, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify exactly what was written: one line, 1-200 chars.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
