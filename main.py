#!/usr/bin/env python3
"""Indonesia in One Line - make.fun bounty entry.

Writes a single line (at most 280 characters) promoting Indonesia
to the world to /output/entry.txt. Deterministic, stdlib only.
"""

import os


def main():
    line = (
        "Eat satay still smoking off a Jakarta street cart, dive a reef in "
        "Raja Ampat where the water turns to glass, then watch dawn break "
        "over Borobudur — Indonesia is not a trip, it is a story you will "
        "keep telling."
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
