#!/usr/bin/env python3
"""The Office One-Liner Open — one sharp joke about office life.

Writes exactly one joke to /output/entry.txt. Deterministic: no
randomness, no network, no model calls. The line is a single sentence
with a concrete actor, object, and moment — Dave from accounting, the
office coffee machine, and a 9:04 budget meeting.
"""

import os

LINE = (
    "At 9:04, Dave from accounting opened the budget meeting by "
    "announcing the coffee machine had filed for early retirement."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-280 characters.
    assert 1 <= len(LINE) <= 280, "entry line outside the 1-280 char gate"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
