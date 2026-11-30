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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
