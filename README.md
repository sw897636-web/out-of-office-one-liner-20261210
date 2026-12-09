# Out-of-Office One-Liner Showdown

[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/sw897636-web/out-of-office-one-liner-20261210/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/sw897636-web/out-of-office-one-liner-20261210/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)

Entry for the [Out-of-Office One-Liner Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500) bounty on [make.fun](https://make.fun) — one short out-of-office auto-reply line, 1–120 characters.

## The line

> Out until Monday the 14th. My inbox is a beach right now: warm, empty, and ignoring everyone equally.

101 characters, one line. A real return date (Monday the 14th), a warm image, and one dry laugh: nobody is singled out — the inbox is ignoring everyone equally.

## How it runs

`main.py` (Python 3.12, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints the path. The program is deterministic: two runs into two different output directories produce byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
diff /tmp/out1/entry.txt /tmp/out2/entry.txt
```

`entry.txt` in this repo is a static copy of the program's output only; the program never writes into the repo.
