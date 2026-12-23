#!/usr/bin/env python3
"""Write a one-line elevator excuse to /output/entry.txt."""

import os

LINE = (
    "I stopped between 7 and 8 for a breather because the man from 7B "
    "jabs my close-door button like it owes him money, and I was "
    "deciding not to drop him."
)


def validate(line: str) -> str:
    """Return the stripped line if it satisfies the bounty rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    stripped = line.strip()
    if not 1 <= len(stripped) <= 160:
        raise ValueError(f"entry must be 1..160 characters, got {len(stripped)}")
    if stripped != line:
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(stripped) >= 2 and stripped[0] == stripped[-1] == '"':
        raise ValueError("entry must not be wrapped in quotation marks")
    return stripped


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
