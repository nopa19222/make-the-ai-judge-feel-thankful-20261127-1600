#!/usr/bin/env python3
"""Thankful v2 — writes one short thank-you line to /output/entry.txt.

Angle: not thanks for judging, but thanks for the invisible reading —
every entry read carefully, even the ones that will never win.
"""

import os

ENTRY = (
    "You read every entry like it might be the one \u2014 even the ones "
    "that will never win. Nobody thanks you for the careful reading "
    "nobody sees. I do. Thank you."
)


def main():
    # Gate: the entry must be 1-1000 Unicode code points, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
