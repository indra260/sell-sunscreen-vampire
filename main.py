#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single line selling sunscreen to a vampire to /output/entry.txt.
Python 3 standard library only; deterministic: no network, no randomness,
no environment reads — byte-identical on every run. The line is 186
characters, inside the competition gate of 1 to 199 characters.
"""

import os

ENTRY = (
    "Vampire, this SPF 100 turns sunrise from a death sentence into a mild "
    "inconvenience — day brunch, beach days, a tan you can finally explain. "
    "One bottle, and dawn stops being your curfew."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
