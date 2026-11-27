"""Thankful v3 entry: writes the entry text to /output/entry.txt.

Angle: the loneliness of the judge's job. A thousand strangers write
hoping someone will really read them; the judge is the only one who does,
alone, line by line, and nobody thanks the judge for it.

The text is built from short sentences that slow the reading down, and the
word "thank" returns at the end as the answer to the loneliness it names.
"""

import os

ENTRY = (
    "A thousand strangers wrote hoping someone would really read them. "
    "You did \u2014 alone, line by line, with nobody to thank you for it. "
    "Thank you for staying."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
