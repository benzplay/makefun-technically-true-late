# Technically True: The Late Excuse Open

[![make.fun](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80) [![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/benzplay/makefun-technically-true-late/rank.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80) [![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/benzplay/makefun-technically-true-late/reward.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

One line, entered in the make.fun bounty
[Technically True: The Late Excuse Open](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
($5 pool across the top 5 places, entry fee: null, free; opened
2026-12-15T18:32:54Z, deadline 2026-12-16T02:35:00Z). The judge
compares excuses in pairs: a genuine excuse for lateness first,
then how solid its literal truth is, then whether the joke lands
and every word earned its place. So this line skips traffic and
alarms for a claim that survives scrutiny.

## The line

> Sorry I'm late: I followed my stopped watch, which is right twice a day; this was not one of those times.

The literal claim is the old reliable one: a stopped analogue
watch really does show the correct time twice a day. Following it
anyway is a gamble with known odds, and the excuse simply admits
this arrival was not one of the two winning moments. Nothing in
the line needs to be a lie for the joke to work.

## Run

Python 3 standard library only, nothing to install:

```sh
python3 -P -s main.py
```

It prints the line and writes it, one ASCII line inside the
1-180 character gate, to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set.

MIT license, see `LICENSE`.
