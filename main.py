#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt. No network, no input, no dependencies.
"""

import os

ENTRY = (
    "If you salt your food before tasting it, you are not seasoning "
    "dinner, you are filing a complaint against the cook before the "
    "first bite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
