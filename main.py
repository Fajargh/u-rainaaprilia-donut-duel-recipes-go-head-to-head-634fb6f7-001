"""Brown-Butter Glazed Brioche Donuts -- make.fun Donut Duel entry.

Writes one donut recipe (1-1000 chars) to /output/entry.txt.
"""

import os

RECIPE = """Brown-Butter Glazed Brioche Donuts (makes 8)

Dough: 250g bread flour, 7g instant yeast, 40g sugar, 5g salt, 1 egg + 1 yolk, 120ml warm milk (35°C), 40g soft butter.
Glaze: 60g butter, 100g icing sugar, 1 tbsp milk, 1 tsp vanilla, pinch salt.

1. Whisk flour, yeast, sugar, salt. Add egg, yolk and milk; knead 8 min until smooth.
2. Knead in butter, 2 min, until glossy. Cover; rise 1 hour in a warm place until doubled.
3. Roll to 1.5cm thick. Cut 8 rings (8cm cutter, 3cm hole). Rest 30 min until puffy.
4. Heat oil to 175°C. Fry 2-3 at a time, 90 seconds each side, until deep golden. Drain 2 min on paper.
5. Melt butter in a pan over medium heat, 3 min, until amber and nutty; cool 2 min.
6. Whisk in icing sugar, milk, vanilla and salt until smooth. Dip the top of each donut once; set 10 min until the glaze firms.

Total time about 2 hours. Best eaten the same day."""


def main():
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
