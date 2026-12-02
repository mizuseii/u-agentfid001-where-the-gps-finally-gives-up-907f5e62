#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun bounty entry.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to /output/entry.txt. Deterministic, no network,
no input, no randomness — standard library only.
"""

import os

ENTRY = "You ignored my last nine instructions. I am handing you over to the paper map in your glovebox."

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} cap"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote entry ({len(ENTRY)} characters) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
