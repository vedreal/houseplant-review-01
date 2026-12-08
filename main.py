#!/usr/bin/env python3
"""make.fun entry: Your Houseplant's One-Line Review of You.

Writes exactly one line to /output/entry.txt: the review this houseplant
gives its caretaker, in the plant's own voice. Python 3 stdlib only,
no network, deterministic.
"""

import os

LINE = (
    # Winner of the CANDIDATES.md shootout (25/25): the plant reviews its
    # human in its own voice, the "rumor" metaphor is fresh, and the punch
    # ("only when guests are coming") lands last, in 81 characters.
    "You water me like a rumor: rarely, dramatically, and only when guests are coming."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
