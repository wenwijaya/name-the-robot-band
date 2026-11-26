#!/usr/bin/env python3
"""Name the Robot Band — make.fun program/v1 entry.

Writes one funny robot band name plus a few words on its hit song to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``). The entry must be
UTF-8 text of 1 to 200 characters, not only whitespace. The program is fully
deterministic: no randomness, no clock, no network, no input files.
"""

import os
import sys

ENTRY = "The Kernel Panics \u2014 hit single 'My Heart Has Stopped Responding'"

# The sealed scorer accepts 1 to 200 characters.
MAX_CHARS = 200

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not text or text.isspace():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS}-char cap", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
