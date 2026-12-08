#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

ENTRY = (
    "Bloom the seasoning sachet in smoking-hot oil until the kitchen smells "
    "of a midnight street stall, then pour in the water and watch the broth "
    "turn amber, fierce and alive."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
