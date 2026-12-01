#!/usr/bin/env python3
"""The Funniest Gym Excuse — Variant B: The Watch Already Counted It.

Writes the one-line gym excuse to /output/entry.txt.
"""

import os

ENTRY_TEXT = (
    "I'm skipping the gym today — my watch counted my walk to the fridge "
    "as cardio, closed all three rings before noon, and gave me a trophy, "
    "so we're both done."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
