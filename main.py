#!/usr/bin/env python3
"""Write the 3 A.M. refactor commit message to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only, no arguments, no network, no reads outside this repository.
The output is exactly one line plus a trailing newline, 1-160 chars.
"""

import os
import sys

LINE = (
    "Rewrote the scheduler at 3 a.m. because its nested loops looked "
    "lonely; it now runs in one pass, and the calendar has never been quieter."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    # Self-guard on the sealed scorer's gate: entry.txt must be UTF-8 text
    # of 1 to 160 characters, not only white space, exactly one line.
    try:
        encoded = LINE.encode("utf-8")
    except UnicodeEncodeError:
        print("commit message is not UTF-8", file=sys.stderr)
        return 2
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        print("commit message outside the 1-160 character gate", file=sys.stderr)
        return 2
    if LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        print("commit message is not exactly one line", file=sys.stderr)
        return 2
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded + b"\n")
    # Read back what was written: the file must be exactly the line + "\n".
    with open(path, "rb") as f:
        if f.read() != encoded + b"\n":
            print("entry.txt failed read-back verification", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
