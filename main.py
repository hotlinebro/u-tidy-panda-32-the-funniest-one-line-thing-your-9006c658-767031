#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying (max 120)."""
import os

ENTRY = "1% left, so quickly: I saw your search history, and I'm taking it with me."


MAX_CHARS = 120


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
