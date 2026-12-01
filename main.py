#!/usr/bin/env python3
"""Donut-duel entry: write the 1 kg high-protein donut recipe to /output/entry.txt."""

from pathlib import Path

RECIPE = """High-Protein Donuts (1 kg flour, about 24 donuts)
Mix 1 kg high-protein flour, 14 g instant yeast, 120 g sugar and 12 g salt. Warm 500 ml milk to 38°C, whisk in 4 eggs and 100 g melted butter, then knead into the dry mix for 10 minutes until smooth and elastic. Cover and rest 60 minutes until doubled. Roll 1.5 cm thick, cut 8 cm rings, and proof 30 minutes. Fry at 175°C for 90 seconds per side until deep golden, then drain on a rack.
Glazes: (1) Vanilla: 200 g icing sugar, 60 ml milk, 1 tsp vanilla. (2) Chocolate: 150 g dark chocolate and 50 g butter, melted together.
Tips: (1) Hold the oil at 175°C, cooler oil soaks in and turns donuts greasy. (2) Never over-proof, or the rings collapse in the fryer. (3) Glaze while warm so it sets thin and shiny, never soggy."""

TOP = 1000


def check_gate(text, limit):
    """Return stripped text, rejecting empty or over-limit entries."""
    body = text.strip()
    if not body:
        raise SystemExit("recipe is only white space; the gate requires text")
    total = len(body)
    if total < 1 or total > limit:
        raise SystemExit(f"recipe is {total} chars; the gate allows 1-{limit}")
    return body


def main():
    body = check_gate(RECIPE, TOP)
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
