#!/usr/bin/env python3
"""One Percent, One Last Line - a dying phone confesses it used to play dead.

Writes the one-line entry to /output/entry.txt (UTF-8, under 160 chars).
Pure Python standard library, no third-party dependencies.
"""
import os

LINE = (
    "Confession at 1%: I wasn't dead when you dodged those calls. "
    "I was playing dead for you. This time it's real."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
