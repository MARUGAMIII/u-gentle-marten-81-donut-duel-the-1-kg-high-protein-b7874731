#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (UTF-8, 1-1000 characters). Python standard library only.
"""

import os

RECIPE = 'Pillowy High-Protein Donuts (1 kg flour)\n\nDough: 1000 g high-protein flour, 10 g instant yeast, 110 g sugar, 18 g salt, 2 eggs (100 g), 500 ml milk (35C), 100 g soft butter, 1 tsp vanilla.\n\n1. Mix flour, yeast, sugar and salt. Add eggs, milk and vanilla; mix into a dough. Rest 20 minutes.\n2. Knead 12 minutes until smooth (windowpane), then knead in butter until silky.\n3. Cover and proof 75 minutes until doubled; slow rise, deeper flavour.\n4. Roll 1.5 cm thick, cut 8 cm rings, proof 30-45 minutes until puffy.\n5. Fry 3-4 at a time at 170-175C, 60-90 seconds a side, until golden. Drain on a rack.\n\nToppings: (1) Brown-butter glaze: 200 g icing sugar, 3 tbsp milk, 2 tbsp brown butter. (2) Chocolate dip: 150 g dark chocolate, 50 ml cream, pinch of salt.\n\nTips: (1) Rest the dough; high-protein flour proofs unevenly without it. (2) Fry at 170-175C: below 165C donuts turn greasy, above 180C they burn outside, doughy inside. (3) Keep sealed at room temp; reheat 10 seconds to restore softness.\n'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
