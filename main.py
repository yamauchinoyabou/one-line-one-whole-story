#!/usr/bin/env python3
"""Entry for make.fun's "One Line, One Whole Story" bounty.

Writes a single line to /output/entry.txt: a complete tiny story with a
character, a turn, and an ending that lands.
"""

import os

LINE = (
    "For forty years the lighthouse keeper lit the lamp for the wife who "
    "never came home; on the night he retired, a light blinked back from "
    "the dark — hers, still burning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
