#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single original one-liner about being lazy to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Only the Python standard library is used.
"""

import os
import sys

JOKE = (
    "My to-do list and I have an agreement: it stays on the fridge, "
    "I stay on the couch, and neither of us brings it up again."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # A one-liner must stay on one line: collapse any whitespace (including
    # newlines) so the entry is a single line even if JOKE is edited later.
    text = " ".join(JOKE.split())
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
