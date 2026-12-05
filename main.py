#!/usr/bin/env python3
"""Write the Planet Earth v2.0 patch note to /output/entry.txt."""

from pathlib import Path

PATCH_NOTE = (
    "Fixed an issue where umbrellas inverted in wind and collected "
    "the rain they were hired to block."
)


def main() -> None:
    # Keep the output boringly predictable: one line, every run.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(PATCH_NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
