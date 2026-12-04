#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: the melting face.

The wallet today is not merely empty -- it is actively melting away.
Money in, money out, balance evaporating in the heat of the market.
One face, no words, no punctuation, no second emoji: just the melt.

Why this face, judged against the alternatives:
- 💸 (money with wings) says "money flew away" plainly, but it is a
  label, not a joke, and it is the most obvious pick in the field --
  identical entries share one rate, so the obvious pick caps its upside.
- 🕳️ (hole) is a wallet with a hole in it, but a hole alone does not
  say "wallet" without explanation, and it is two code points (U+1F573
  + U+FE0F), a needlessly fussy entry.
- 🫥 (dotted-line face) says "I have vanished", which is about being
  ignored, not about money bleeding away.
- 📉 (chart down) is the trader's most literal signal, but it is a
  chart, not a mood, and it carries no comedy at all.
🫠 wins on the judge's own order: it is a wallet mood (the balance
melting), it is the funniest of the set (a face sliding off the table),
it is painfully accurate for a slow bleed, and every trader instantly
reads "melting" as a portfolio dissolving under market heat.
"""

import os

EMOJI = "\U0001fae0"  # 🫠 melting face

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def _is_single_emoji(text: str) -> bool:
    """True only when text is exactly one emoji character, nothing else."""
    if len(text) != 1:
        return False
    cp = ord(text)
    return (
        0x1F000 <= cp <= 0x1FAFF  # emoticons, symbols, pictographs, transport
        or 0x2600 <= cp <= 0x27BF  # miscellaneous symbols and dingbats
        or 0x2B00 <= cp <= 0x2BFF  # miscellaneous symbols and arrows
        or cp in (0x00A9, 0x00AE)  # (c) and (r)
    )


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # Exactly one emoji, nothing else -- no trailing newline, no spaces.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-check: read the file back and refuse to finish silently if the
    # gate would fail -- the entry must be exactly one emoji, 1-280 chars.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if not _is_single_emoji(written):
        raise SystemExit(f"self-check failed: entry is not one emoji: {written!r}")


if __name__ == "__main__":
    main()
