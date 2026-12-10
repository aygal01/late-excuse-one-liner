#!/usr/bin/env python3
"""Write one original excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "My toddler flushed my keys, applauded the 'key submarine,' "
    "then cried because I wouldn't salute the departing crew."
)


def main() -> None:
    """Write the single-line excuse and echo it to stdout."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
