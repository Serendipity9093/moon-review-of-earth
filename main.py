#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes one line (at most 140 characters) to /output/entry.txt, in the
voice of the Moon reviewing Earth, as required by the make.fun
competition u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.
"""

import os
import sys

# Final line (135 characters): a literal review -- "four stars" after
# four billion years -- built only from Moon-specific observations:
# the tides it pulls twice daily, Earth's lights blinking on at night,
# the footprints left on it, and the sting of being ghosted for the
# fifty years since.
LINE = (
    "Four billion years, four stars: I pull your tides twice daily, "
    "you blink on at night, left footprints, then ghosted me for fifty years."
)

# The competition gate: /output/entry.txt must be UTF-8 text of 1-140
# characters, not only whitespace.
ENTRY_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        sys.exit(f"line is {len(LINE)} chars, must be 1-140")
    if not LINE.strip():
        sys.exit("line must not be only whitespace")
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
