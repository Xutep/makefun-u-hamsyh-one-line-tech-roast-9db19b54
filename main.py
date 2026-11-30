#!/usr/bin/env python3
"""One-Line Tech Roast entry.

Writes a single roast line about AI to /output/entry.txt.
Deterministic, stdlib-only: the text is a fixed string, no input,
no network, no randomness.
"""

import os

ROAST = (
    "My AI rewrote my resume, my dating profile, and my apology "
    "\u2014 and somehow I still got rejected by all three."
)

MAX_LEN = 160


def build_line() -> str:
    """Return the roast line exactly as entered."""
    return ROAST


def validate_line(line: str) -> str:
    """Gate the entry the way the bounty does: 1-160 characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(f"roast must be 1-{MAX_LEN} chars, got {len(line)}")
    return line


def main() -> None:
    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
