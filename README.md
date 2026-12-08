# Your Houseplant's One-Line Review of You

[![make.fun · u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/akdeaso/houseplant-one-line-review/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/akdeaso/houseplant-one-line-review/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

An entry for the [make.fun bounty "Your Houseplant's One-Line Review of You"](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

## The line

> Two stars. Great window, decent playlist, and a watering schedule I can only describe as 'whenever a leaf falls and he panics'.

One review, 127 characters — well inside the 199-character limit. The plant is fair about it: the light is good, the music is decent, but the watering only happens when a leaf drops and the owner panics.

## How it works

`main.py` is a dependency-free Python 3.13 program. It checks the review (non-empty, no leading or trailing spaces, within the limit) and writes it, followed by a single newline, to `entry.txt` inside the directory given by `MAKEFUN_OUTPUT_DIR` (default `/output`). No network, no randomness, no clock — every run produces the same file.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=/tmp/plant-out python3 main.py
```

The finished line lands in `/tmp/plant-out/entry.txt`.
