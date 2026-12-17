# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/gemarizkyu/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/gemarizkyu/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A small deterministic Python program built for make.fun's
cold brew concentrate bounty. Running it writes one short
recipe to `entry.txt`: exact grams at a 1:8 ratio, a
sea-salt grind cue, a timed stir and 16-hour steep, paper
straining without squeezing the grounds (the bitterness
secret), and a 1:1 dilution over ice.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Determinism

The program writes the same fixed recipe on every run: no
randomness, no network access, no clock, no model calls.
Two runs produce byte-identical output within the
180-character gate.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6?ref=yyra59b6)</sub>
