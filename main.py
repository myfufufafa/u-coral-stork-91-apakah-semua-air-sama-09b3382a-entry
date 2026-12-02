#!/usr/bin/env python3
"""Apakah semua air sama? — entry program.

Writes one line of copy answering whether all water is the same, and why,
to /output/entry.txt.
Winner of the K1 selection (see CANDIDATES.md #1): a thirst paradox — the
same H2O quenches thirst from your glass and makes you thirstier from the
sea. One mechanism, one breath, no saturated field motif (no "H2O sama,
nasib beda", no list of three waters, no tears as the punchline).
Deterministic: the same bytes on every run. Standard library only.
"""

import os

ENTRY = (
    "Tidak — sama-sama H2O, tapi air gelasmu menghilangkan haus "
    "dan air laut malah bikin kamu makin haus."
)


def main():
    # Self-check the gate: the entry must be 1-140 characters (here: 100)
    # and a single line with no trailing newline. Fail loudly instead of
    # shipping an entry the sealed scorer would refuse.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
