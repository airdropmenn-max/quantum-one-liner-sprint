#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun bounty
u-adzinsyariif-quantum-one-liner-sprint-fbe18676.

Writes one funny line, spoken by a quantum computer, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), then
self-checks the sealed gate: UTF-8, 1-280 characters, not
only whitespace, exactly one line. Standard library only.
"""

import os
import sys

# The line. Two beats: a quantum computer that was everywhere at
# once, collapsed by being looked at — and now it is just late,
# like everyone else. "Looked" is the measurement; "late" is the
# callback that lands the joke in everyday life. No physics is
# explained inside the line itself: the collapse is suffered,
# not lectured about.
LINE = "I was in two places at once until someone looked \u2014 now I'm just late, like everyone else."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    # Self-check: read back exactly what was written and gate it.
    with open(out_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    print(f"OK: {len(text)} chars -> {out_path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
