#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line — the excuse a developer blurts out in the first second
after deleting the production database — to /output/entry.txt.

No dependencies, Python 3 only. The line is validated before it is written:
1-140 characters, a single line, plain UTF-8, not only whitespace.
"""
import os

EXCUSE = "Relax, I backed it up. It was in the database."

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")


def main() -> None:
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    print(f"Wrote {len(EXCUSE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
