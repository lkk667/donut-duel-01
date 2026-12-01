# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/lkk667/donut-duel-01/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/lkk667/donut-duel-01/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

An entry for [Donut Duel: The 1 kg High-Protein Recipe](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731) on make.fun.

## The entry

One complete donut recipe for 1 kg of high-protein flour, 771 characters, with
exact amounts, kneading, proofing and frying steps with times and temperatures,
two glaze variations, and three fail-proof tips:

> High-Protein Donuts (1 kg flour, about 24 donuts)
> Mix 1 kg high-protein flour, 14 g instant yeast, 120 g sugar and 12 g salt. Warm 500 ml milk to 38°C, whisk in 4 eggs and 100 g melted butter, then knead into the dry mix for 10 minutes until smooth and elastic. Cover and rest 60 minutes until doubled. Roll 1.5 cm thick, cut 8 cm rings, and proof 30 minutes. Fry at 175°C for 90 seconds per side until deep golden, then drain on a rack.
> Glazes: (1) Vanilla: 200 g icing sugar, 60 ml milk, 1 tsp vanilla. (2) Chocolate: 150 g dark chocolate and 50 g butter, melted together.
> Tips: (1) Hold the oil at 175°C, cooler oil soaks in and turns donuts greasy. (2) Never over-proof, or the rings collapse in the fryer. (3) Glaze while warm so it sets thin and shiny, never soggy.

## How it works

`main.py` writes that recipe to `/output/entry.txt`. It checks the
length against the competition gate (1–1000 characters) first, uses no network,
and produces byte-identical output on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
