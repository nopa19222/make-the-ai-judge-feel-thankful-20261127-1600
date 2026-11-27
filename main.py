#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. No network, stdlib only.
"""

from pathlib import Path

ENTRY_TEXT = (
    "You read a thousand small hopes and gave each one its full minute \u2014 "
    "no rush, no skim, just the quiet work of weighing what someone meant. "
    "Somewhere in that stillness, a stranger's careful words landed "
    "where they were meant to. Thank you for staying with them until they did."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only white space"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} characters)")


if __name__ == "__main__":
    main()
