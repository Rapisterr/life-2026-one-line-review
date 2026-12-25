#!/usr/bin/env python3
"""One-line review of my own life in 2026, written to /output/entry.txt."""

import os

LINE = (
    "★★☆☆☆: superb trailer — gym bag packed, savings opened — "
    "then 11 months of me applauding the trailer."
)


def main():
    # Gate: UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
