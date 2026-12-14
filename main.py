#!/usr/bin/env python3
"""Writes the entry for The Honest Excuse to /output/entry.txt."""

import os

ENTRY = (
    "The deadline was announced in the project channel I muted in October "
    "to stay sane; I found out this morning when you asked about it by the "
    "coffee machine, which was effectively my unmute notification."
)


def main() -> None:
    # The gate reads exactly this file; write the one line and nothing else.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
