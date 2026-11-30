#!/usr/bin/env python3
"""Write the Donut Duel recipe to /output/entry.txt.

The program writes one fixed recipe and nothing else, so both runs
produce byte-identical output. The recipe is one complete donut recipe
for 1 kg of high-protein flour, within the 1000-character gate, with
exact amounts, timed steps, two toppings and three fail-proof tips.
Strong flour gets a full knead and a patient proof, which is what
keeps the crumb light instead of dense.
"""

import os

RECIPE = """Donuts - 1 kg High-Protein Flour

Dough: 1000 g high-protein flour, 10 g instant yeast, 90 g sugar, 14 g salt, 2 eggs (100 g), 430 ml milk at 35 C, 70 g butter.

1. Mix flour, yeast, sugar, salt. Add eggs and warm milk; mix until no dry flour shows.
2. Knead 12 min by machine (18 by hand) until smooth and stretchy. Beat in butter a little at a time; knead 5 min more.
3. Cover; rise 60 min at 28 C until doubled.
4. Roll 1.5 cm thick; cut 8 cm rings, 3 cm holes. Puff 30 min.
5. Fry at 170-175 C, 90 seconds a side, until deep gold. Drain on a wire rack.

Toppings: (1) Cinnamon sugar: roll warm donuts in 120 g sugar + 2 tsp cinnamon. (2) Vanilla glaze: whisk 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip tops, set 15 min.

Tips: hold oil at 170-175 C; cooler oil soaks in grease, hotter oil burns the crust raw inside. Never over-proof; collapsed rings fry flat. Fry a few at a time so the oil stays hot.
"""

# The gate from the competition rules: 1 to 1000 characters.
LOWER, UPPER = 1, 1000


def main() -> None:
    if not LOWER <= len(RECIPE) <= UPPER:
        raise ValueError("recipe outside the 1-1000 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
