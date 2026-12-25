#!/usr/bin/env python3
"""One Percent, One Last Line - a dying phone's final line, written to /output/entry.txt."""
import os

LINE = "Mom's calling and I'm at 1% — enough power to say hello, not enough to hear what your cousin did."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
