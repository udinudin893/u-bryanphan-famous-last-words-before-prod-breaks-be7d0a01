#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun one-liner entry.

Writes the winning line verbatim to /output/entry.txt (UTF-8, no trailing
newline). Pure standard library; no dependencies.
"""

import os

LINE = "I replaced the auth check with a TODO, but the TODO is very confident."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
