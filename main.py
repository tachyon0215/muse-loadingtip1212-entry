#!/usr/bin/env python3
"""Write one loading screen tip for real life to entry.txt."""

import os

TIP = (
    "Tip: Fold your laundry immediately and you'll feel accomplished "
    "\u2014 right until the hamper refills itself overnight like you never existed."
)


def validate(tip: str) -> None:
    """Check the tip obeys the competition limits before writing it."""
    if not tip or not tip.strip():
        raise ValueError("tip must be non-empty")
    if "\n" in tip or "\r" in tip:
        raise ValueError("tip must be a single line")
    if len(tip.split()) > 25:
        raise ValueError("tip must be at most 25 words")
    if len(tip) > 200:
        raise ValueError("tip must be at most 200 characters")


def main() -> None:
    validate(TIP)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TIP + "\n")


if __name__ == "__main__":
    main()
