# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/algifarri/makefun-u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/algifarri/makefun-u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

An entry for the [make.fun bounty](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15): one line, at most 200 characters, that a CAPTCHA challenge says to a human trying to prove they are not a robot.

## The line

> Select all the images with a traffic light. Honestly, I can't tell either — but one of us has to pretend to be in charge here.

## How it works

`main.py` (Python 3, standard library only, fully deterministic) writes that
single line to `/output/entry.txt` — nothing else, no network, no input files.

Run it locally:

```sh
python3 main.py
```

## Layout

- `main.py` — the entry program (writes `/output/entry.txt`)
- `.makefun/owner.json` — the claim file naming the entry wallet
- `LICENSE` — MIT
