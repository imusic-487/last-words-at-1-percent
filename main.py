#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to /output/entry.txt.
Python 3.13 standard library only; no network, no secrets, no files read.
"""

import os

ENTRY = "I've been at 1% for three hours. I wasn't dying \u2014 I was enjoying watching you panic."
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str:
    """Return the stripped entry, or raise if it fails the 1-200 char gate."""
    cleaned = text.strip()
    if not cleaned:
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(cleaned) <= 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(cleaned)}")
    return cleaned


def write_entry(text: str, path: str) -> int:
    """Write the entry as UTF-8 with a trailing-newline-free single line."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return len(text)


def main() -> None:
    text = validate_entry(ENTRY)
    chars = write_entry(text, OUTPUT_PATH)
    print(f"wrote {chars} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
