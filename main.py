#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes the excuse -- one line, 1-140 characters -- to /output/entry.txt.
Python 3.13 standard library only. No network at run time.
"""

import os
import sys

ENTRY = "All 412 of my tests pass. None of them pressed the button."


def main() -> int:
    # Gate assertions: exactly one line, 1-140 characters, non-empty.
    assert ENTRY, "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) > 2 and sys.argv[1] == "--out":
        out_dir = sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
