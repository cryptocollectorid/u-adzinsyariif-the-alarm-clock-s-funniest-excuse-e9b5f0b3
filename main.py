#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes a single one-line excuse, spoken by the alarm clock itself, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). At most 100
characters, exactly one line: the file holds the line alone, no trailing
newline, so the gate counts exactly the line itself.
"""

import os

LINE = "I rang. You slapped me across the room, snoozed me nine times, and now I'm the unreliable one?"

assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars, must be 1-100"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
