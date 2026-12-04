#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the melting face.

The wallet today is not merely empty -- it is actively melting away.
Money in, money out, balance evaporating in the heat of the market.
One face, no words, no punctuation, no second emoji: just the melt.
"""

import os

EMOJI = "\U0001fae0"  # 🫠 melting face

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Exactly one emoji, nothing else -- no trailing newline, no spaces.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
