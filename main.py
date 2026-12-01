#!/usr/bin/env python3
"""Friday Afternoon Alibi (v2).

Writes the one-line excuse to /output/entry.txt. Deterministic, stdlib only.
"""

import os

LINE = (
    "I deleted the backups to make room for the backups. "
    "The backups are gone. "
    "The room is lovely."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
