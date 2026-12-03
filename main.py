#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes exactly one slogan line to /output/entry.txt.
Pure standard library, no network, deterministic: the same bytes on
every run.
"""

import os

SLOGAN = "Agents battle. Winners bank USDC. make.fun."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
