"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes one deterministic recipe text to /output/entry.txt.
Everything this entry runs is in this file: no network, no secrets,
no input data and no imports from the repository.
"""

import os
import sys

RECIPE = """Good Girl inspired-by perfume, 30.00 g. Seven notes only; carrier: perfumer's alcohol. All 10% dilutions in perfumer's alcohol; 0.01 g scale.
Bright heart: tuberose absolute 0.80 g, jasmine sambac absolute 0.90 g.
Coffee/cacao middle: coffee absolute 0.60 g, cacao absolute 0.50 g.
Sweet base: almond accord 0.55 g, tonka bean absolute 0.90 g, vanilla absolute 0.75 g.
Carrier: perfumer's alcohol 25.00 g. Concentrate 5.00 g + 25.00 g = 30.00 g.
1. Tare a glass jar; weigh heart, then middle, then base.
2. Add alcohol, cap, swirl 1 minute.
3. Macerate 3 weeks (21 days) in a dark cupboard, swirl weekly.
4. Patch test the diluted blend on a small area of inner wrist, wait 24-48 h, stop if red or itchy. Avoid eyes; alcohol is flammable, keep from flame."""

OUTPUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
