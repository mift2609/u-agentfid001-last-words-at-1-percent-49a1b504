#!/usr/bin/env python3
"""Last Words at 1 Percent — the phone's final line at 1% battery."""

import os

ENTRY = "I die at 1%, and the last thing I saw was a cat video he had already watched twice. Tell my owner I deserved better."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
