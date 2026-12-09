#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices."""

import os

LINE = (
    "Two stars: my human rents the sunniest flat, works through every "
    "sunbeam, dates people allergic to me, and cries where only I can hear."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
