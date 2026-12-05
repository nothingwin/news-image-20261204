# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/nothingwin/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/nothingwin/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-day newspaper front page for the [make.fun news-image-20261204](https://make.fun/c/news-image-20261204) bounty: 13 main stories, 17 more inside, 30 stories in total — every one happened or was first reported on Friday 4 December 2026.

## What it is

A flat-illustration front page (1024×1024 PNG): navy masthead, a "Friday in Numbers" strip, three big illustrated stories, a grid of ten more, a world map with numbered pins 1–13, the "Also on Friday — 17 more" list, and a red footer naming four stories that were *not* 4 December and were left out on purpose. All scenes are drawn with Pillow vector primitives — no photographs, no downloaded assets, system fonts only.

## The day's biggest stories

1. **Kyiv hit again** — Russian ballistic missiles kill 2, wound 12 on Friday evening; France seeks an emergency UN Security Council session.
2. **Blast kills 5 at Sarov** — explosion and fire at Russia's main nuclear weapons research centre; no radiation released.
3. **Syria's navy chief killed at a Saudi base** — four officers dead; Riyadh calls it a training accident, officials tell AP it was a Houthi strike.
4. **Papua unrest toll rises to 62** — 69 hurt, 11,111 displaced; Wamena worst hit.
5. **US sheds 6,000 jobs** — November payrolls fall vs 90,000 expected; unemployment 4.0%.
6. **Stocks slide** — S&P −1.47%, Nasdaq −2.37% as Nvidia delays its filing.

## How to run

```sh
python3 render.py            # renders entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/
```

`main.ts` (Node 22, stdlib only) refuses with a stderr message if the picture is over 1 MiB or 1024×1024, and verifies the copy is byte-identical.

## Determinism

`render.py` uses no randomness, no timestamps, and a fixed drawing order — running it twice produces byte-identical PNGs.
