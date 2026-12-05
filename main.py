#!/usr/bin/env python3
"""Indonesia in One Line — entry 1.

Writes one promotional line for Indonesia to /output/entry.txt.
The line is written exactly as-is, with no trailing newline and no
extra text, so the file contains only the line itself.
"""

import os

LINE = (
    "I drifted over a reef in Raja Ampat, Indonesia, and stopped counting "
    "fish at forty\u2014then a manta ray passed under me like a slow black "
    "kite and I forgot to breathe."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate requires 1 to 280 characters of UTF-8 text, not only
    # whitespace; fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
