#!/usr/bin/env python3
"""The Houseplant's Long Memory — writes the plant's one-line note."""

import os

NOTE = "Take your time \u2014 the soil has only cracked since Tuesday, and my leaves have learned to droop politely."

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(NOTE) <= MAX_CHARS, f"note must be 1-{MAX_CHARS} chars, got {len(NOTE)}"
    assert "\n" not in NOTE and "\r" not in NOTE, "note must be a single line"
    assert NOTE.strip(), "note must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
