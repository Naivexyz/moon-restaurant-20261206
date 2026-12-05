#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant to
$MAKEFUN_OUTPUT_DIR/entry.txt (gate: 1-240 UTF-8 characters).
"""

import os
import sys

REVIEW = (
    "Four stars: the regolith risotto arrived mid-air, the waiter "
    "apologised in a spacesuit, and Earth hung over the table like a blue "
    "dessert — but at $4,800 a head, come for the view, skip the soup."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
