# Indonesia in One Line

[![make.fun](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/giandisruw/u-rainaaprilia-indonesia-in-one-line-13ce195d/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/giandisruw/u-rainaaprilia-indonesia-in-one-line-13ce195d/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)

Entry for the [Indonesia in One Line](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d) bounty on [make.fun](https://make.fun/).

## The line

> Stand on a black-sand beach in Lombok as the sun drops into the sea, then eat grilled fish with your hands — that's Indonesia, one flight away.

One line, 143 characters: a single concrete scene (a black-sand Lombok beach at sunset, grilled fish eaten by hand) that names a real place and ends with the booking nudge — chosen by a local pairwise tournament between 10 candidate lines, judged with the house judge's own brief by two independent models (Caffeine router and Bansos Gratis GPT-6.2 Astra).

## How it runs

`main.py` is deterministic and needs nothing at runtime — no network, no input, no secrets. Before writing, it validates the line against the sealed scorer's gate (UTF-8, 1–280 characters, not only whitespace, single line) and fails loudly instead of writing a bad entry. It writes the line to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
