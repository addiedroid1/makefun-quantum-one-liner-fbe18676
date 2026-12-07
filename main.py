#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one line, spoken by a quantum computer, to
/output/entry.txt. The line is 124 characters, inside the 280
character gate. First person, one action, one quiet turn at the end.
"""

import os

LINE = (
    "I ran the same calculation 4,096 times this morning and got "
    "4,096 different answers, and every single one of them was right."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
