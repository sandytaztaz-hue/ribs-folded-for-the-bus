#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to the entry file."""

import os

LINE = (
    "I folded all eight ribs, ducked dripping into that taxi at the "
    "bus stop like I had a reservation, and never returned — I wasn't "
    "lost, I was taking my first rainy day off as your roof."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")

    print(f"{len(LINE)} chars -> {path}")


if __name__ == "__main__":
    main()
