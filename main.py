#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - writes the recipe to entry.txt.

Stdlib only, deterministic: the same recipe text on every run.
"""
import os

RECIPE = """ONE POUND, ONE PERFECT BANANA CAKE

Flour 1 lb (454 g); butter 1 lb (454 g); sugar 1 lb (454 g); eggs 1 lb (454 g, about 9); very ripe bananas 1 lb (454 g, about 4) peeled.

Heat oven to 175C/350F. Butter and flour a 9x5-in loaf pan. Cream butter and sugar 4 min until pale and fluffy. Beat in eggs one at a time. Mash bananas and fold in with flour, mixing just until no dry streaks remain.

Bake 55-65 min until a skewer shows moist crumbs, not wet batter. Cool in pan 10 min, then turn out.

Expect a tender golden crumb, warm caramel-banana aroma, and deep banana flavour that lingers in every bite.

Variations: 1) Brown-butter walnut: brown butter first, fold in 100 g toasted walnuts. 2) Spiced chocolate: swap 50 g flour for cocoa, add 1 tsp cinnamon.

Tips: 1) Moist crumb: stop when flour disappears; overmixing toughens it. 2) Even rise: room-temperature butter and eggs; do not open the oven before 45 min. 3) Banana flavour: bananas black-spotted and soft; underripe ones taste flat."""

OUTPUT_FILENAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry.txt must be %d-%d chars, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
