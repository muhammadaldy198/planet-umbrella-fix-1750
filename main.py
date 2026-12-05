#!/usr/bin/env python3
"""Planet Earth v2.0 patch note: the umbrella inversion fix."""

import os

# Changelog voice only: one fix, stated plainly, no setup.
LINE = (
    "Fixed an issue where umbrellas inverted in wind "
    "and collected the rain they were hired to block."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
