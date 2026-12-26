#!/usr/bin/env python3
"""One Percent, One Last Line - at 1%, a dying phone finally ends a meeting on time.

Writes the one-line entry to /output/entry.txt (UTF-8, under 160 chars).
Pure Python standard library, no third-party dependencies.
"""
import os

LINE = (
    "Your boss just texted \"quick call?\" and I'm at 1% "
    "\u2014 for once, the meeting really will be quick."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
