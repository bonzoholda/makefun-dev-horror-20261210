"""The One-Sentence Dev Horror Story — make.fun bounty entry.

Writes one line of text to /output/entry.txt (200 characters max, UTF-8).
"""

import os

ENTRY = (
    "I pushed to prod on Friday night, the database had no backup, and the only error log was a single line: good luck."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
