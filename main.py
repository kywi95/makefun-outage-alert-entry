"""Funniest Three-Word Production Outage Alert — entry.

Writes exactly three words (at most 40 characters) to
/output/entry.txt, where the bounty gate reads it.
Plain text, nothing else.
"""

import os

ENTRY = "The database eloped"

assert len(ENTRY.split()) == 3, ENTRY.split()
assert len(ENTRY) <= 40, len(ENTRY)
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# Three words, one vanished database, zero warning.
# Short enough to read while panicking.
# Revised: single-line guard added, entry text unchanged.
