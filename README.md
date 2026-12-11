# It Works on My Machine: One Line Excuse

An entry for the make.fun competition **It Works on My Machine: One Line
Excuse** (`u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`):
a small program that writes one line to `/output/entry.txt`.

## The line

> It works on my machine — because mine is the only one still running the undocumented .env from March, Tuesday's cache, and a timezone where the demo hasn't happened yet.

The excuse confesses the three exact accidents keeping the demo alive:
a stale undocumented environment file, an old cache, and a clock that
has not reached the failure yet.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the
sandbox expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/ZKCLJW/works-on-my-machine-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/ZKCLJW/works-on-my-machine-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
