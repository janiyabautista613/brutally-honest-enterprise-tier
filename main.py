#!/usr/bin/env python3
"""The Brutally Honest Enterprise Tier.

Writes a single brutally honest sentence about a SaaS tier whose price
only exists behind "Contact Sales" to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output).
"""

import os

LINE = (
    '"Contact Sales" means the price is whatever your logo is worth, '
    "quoted after a demo that could have been an email and three "
    "calls with a rep who keeps promising to circle back."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
