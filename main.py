"""Write a beginner yeasted-donut recipe to /output/entry.txt."""

import os

RECIPE = """Vanilla-Glazed Donuts (makes 8)
Dough: 250g plain/bread flour, 5g instant yeast, 30g sugar, 3g salt, 100ml warm milk (35-40C), 1 egg, 30g soft butter; extra flour, ~1.2L neutral oil.
1) Mix dry ingredients; add milk+egg, stir to shaggy dough, rest 10min.
2) Knead 5min, then knead in butter bit by bit 5-8min, till smooth, elastic, slightly tacky (flour 1tsp at a time if sticky).
3) Cover, proof 60-75min at ~25C till doubled.
4) Roll on floured surface to 1.2cm. Cut 7cm rounds, punch 2.5cm holes; rest scraps 10min, reroll once (8 total). On floured parchment, cover; proof 30-40min till puffy (dent springs back slowly, slight mark stays).
5) Heat oil 5cm deep in pot to 175C (scrap browns in ~60s). Slide in on parchment, tug paper out; fry 2-3 at a time, 60-75s/side, till deep golden, pale ring round middle. Drain on rack 2min. Holes: ~30s.
Glaze: whisk 120g icing sugar, 2tbsp milk, 1tsp vanilla, pinch salt till thick but pourable. Dip warm tops, twist, lift; set 10min."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(RECIPE)
            break
        except OSError:
            continue
    print(RECIPE)
    print(len(RECIPE))


if __name__ == "__main__":
    main()
