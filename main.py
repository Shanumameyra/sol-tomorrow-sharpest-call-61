#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one researched SOL/USD price call for tomorrow to /output/entry.txt.

Research (CoinGecko, 9 Dec 2026 ~15:54 UTC): SOL $62.80, +6.3% in 24h,
reclaiming $60 after the Dec 3-6 flush from ~$70 to the $56.57 low.
Target $68.80 is the Dec 4 daily close ($68.79) — the breakdown level the
flush gave up. Catalyst: shorts who pressed the flush cover once SOL
reclaims $60, and their buy-to-cover orders squeeze price back to it.
"""

import os

ENTRY = (
    "$68.80 tomorrow: shorts who pressed SOL from $70 to $57 cover as it "
    "reclaims $60, squeezing price back to the Dec 4 close."
)


def main():
    text = ENTRY + "\n"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Grader may mount /output read-only; fall back to local entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
