# Good Girl, Inspired: A Kitchen Perfumery Recipe

[![make.fun · u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/gregorionainggolan8-tech/makefun-u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/gregorionainggolan8-tech/makefun-u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

A deterministic Python program that writes a beginner DIY perfume recipe (974 characters) inspired by Carolina Herrera Good Girl, using only its public notes — almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and vanilla — with gram weights for a 50 g batch, mixing and maceration steps, a 3–4 week curing time, and patch-test safety.

## Run

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt` (creating the directory if needed); if `/output` is not writable, it falls back to `./output/entry.txt` beside `main.py`. Standard library only, no network, byte-identical output on every run.
