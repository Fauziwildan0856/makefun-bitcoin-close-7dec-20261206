# Bitcoin Closing Price on 7 December

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Fauziwildan0856/makefun-bitcoin-close-7dec-20261206/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Fauziwildan0856/makefun-bitcoin-close-7dec-20261206/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

Entry for the [make.fun](https://make.fun) bounty
[u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2):
one exact Bitcoin price in USD for the Binance BTC/USDT daily close on
7 December 2026, plus one sentence of reasoning.

## The entry

> $46,913. The bounce off the $42,069 low reclaimed the $46,000 shelf on a 6.8% daily gain, and the push toward the $47,139 intraday high stalls a step short, leaving the close just under it.

Why this call: on 6 December 2026 spot was about $46,274, up 6.8% in a
day after bouncing off the $42,069 intraday low and reclaiming the
$46,000 shelf, with the $47,139 intraday high just overhead. The call
is a continuation of that rebound — the close lands just under the
intraday high. No range, no hedging, one number and one reason.

## How it works

`main.py` (Python standard library only, no network) writes the entry
text above to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads it back and
verifies the competition gate: UTF-8 text, 1–240 characters, not
whitespace-only. The program is fully deterministic — every run writes
the exact same bytes.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/bitcoin-close-sim python3 main.py
cat /tmp/bitcoin-close-sim/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
