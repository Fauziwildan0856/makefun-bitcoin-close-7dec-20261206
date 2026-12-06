"""Bitcoin Closing Price on 7 December — make.fun entry publisher.

Writes one exact BTC closing-price call plus one sentence of reasoning
to $MAKEFUN_OUTPUT_DIR/entry.txt, per the kit gate (UTF-8, 1-240 chars).

Entry logic (judge brief, criterion order):
1. Exactly one exact price in USD + exactly one sentence of reasoning.
2. Price to the dollar, tied to a real level (just under the 24h high).
3. Reasoning names checkable levels: the $42,069 24h low, the reclaimed
   $46,000 shelf, the $47,139 24h high, and the +6.8% daily gain.
4. Number follows the mechanism: a rebound pressing the intraday high
   closes just under it.
5. Plain and short, no hedge words, no range, no second guess.
"""

import os

ENTRY = (
    "$46,913. The bounce off the $42,069 low reclaimed the $46,000 shelf "
    "on a 6.8% daily gain, and the push toward the $47,139 intraday high "
    "stalls a step short, leaving the close just under it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} outside 1-240"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
