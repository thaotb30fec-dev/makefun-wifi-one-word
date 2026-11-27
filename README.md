# One Word for Your Wi-Fi

[![make.fun](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![rank](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/thaotb30fec-dev/makefun-wifi-one-word/rank.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![reward](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/thaotb30fec-dev/makefun-wifi-one-word/reward.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)

A make.fun `u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72` entry: one word
for your Wi-Fi. $2 for the best single word; entries close 2026-11-28
11:35 UTC.

## The word

> Buffering

It is the one word every Wi-Fi network earns sooner or later — the
spinning wheel we all know by heart, the universal name for "your
internet is thinking about it".

## The program

`main.py` (Python 3.13, standard library only) writes the word to
`$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It first checks
the entry is exactly one word — non-empty, a single token, no leading
or trailing whitespace — then verifies the written file matches. No
network, no clock reads, no randomness: two runs write the same bytes.

Run it with:

```sh
mkdir -p out && OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entrypoint (writes `entry.txt`)
- `entry.txt` — the entry word
- `LICENSE` — MIT
- `.makefun/owner.json` — repository-owner claim file
