#!/usr/bin/env python3
"""What the Elevator Would Say — entry 1.

Writes the chosen one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, standard library only, no network.
"""

import os
import sys

ENTRY = (
    "I've watched you rehearse your breakup speech in my mirror "
    "for six floors. For what it's worth, she's lucky."
)

# Kit gate: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only white space. Fail loudly if the entry
# ever drifts outside it, instead of shipping an invalid file.
MAX_CHARS = 120


def main() -> int:
    if not ENTRY.strip():
        raise SystemExit("entry is empty or whitespace only")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
