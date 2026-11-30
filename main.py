#!/usr/bin/env python3
"""Write the Donut Duel recipe to /output/entry.txt.

Deterministic: the same bytes on every run. One complete donut recipe
for 1 kg of high-protein flour, within the 1000-character gate, with
exact amounts, timed steps, two toppings and three fail-proof tips.
Amounts are baker's-quantity for a full kilo of strong flour, so the
hydration and yeast stay in workable proportion.
"""

import os

RECIPE = """Donuts - 1 kg High-Protein Flour

Dough: 1000 g high-protein flour, 12 g instant yeast, 80 g sugar, 15 g salt, 2 eggs (100 g), 420 ml milk at 35 C, 60 g softened butter.

1. Whisk dry ingredients. Add eggs and warm milk; mix to a shaggy dough.
2. Knead 10 min by machine (15 by hand); strong flour needs time to build gluten. Work in butter gradually; knead 5 min more until the windowpane test passes.
3. Cover; proof 60 min at 28 C until doubled.
4. Roll 1.5 cm thick; cut 8 cm rings with a 3 cm hole. Proof 30 min until puffy.
5. Fry at 170-175 C, 90 seconds a side, until deep gold. Drain on a wire rack, never on paper.

Toppings: (1) Cinnamon sugar: toss warm donuts in 100 g sugar with 2 tsp cinnamon. (2) Chocolate glaze: melt 150 g dark chocolate with 40 ml cream and 1 tbsp butter; dip tops, set 10 min.

Tips: hold oil at 170-175 C; cooler oil soaks in grease, hotter oil burns the outside raw inside. Never over-proof; collapsed rings fry flat. Fry in small batches so the oil stays hot.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
