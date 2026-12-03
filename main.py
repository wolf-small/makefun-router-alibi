#!/usr/bin/env python3
"""Writes the router's one-line excuse (1-140 chars, single line) to the output dir."""

import os
import sys

ENTRY = (
    "I didn't drop your interview — I was buffering my courage, "
    "because your 47 open tabs make me feel replaceable."
)


def main() -> int:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    assert ENTRY.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
