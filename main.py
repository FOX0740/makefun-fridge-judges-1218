#!/usr/bin/env python3
"""Write one smart-fridge group-chat line for the fourth 2 AM opening."""

import os


# Group-chat voice, the 2 AM / fourth-opening premise up front, one
# recognisable detail (shredded cheese by the handful), punchline last.
LINE = (
    "Family update, 2 AM: fourth door opening, still no new snacks "
    "— someone is eating shredded cheese by the handful like it's "
    "a food group."
)
MAX_CHARS = 180


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
