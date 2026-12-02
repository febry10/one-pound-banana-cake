"""One Pound, One Perfect Banana Cake.

Writes a complete classic banana cake recipe to /output/entry.txt
(or $OUTPUT_DIR/entry.txt). The recipe is built on one pound each of
flour, butter, sugar, eggs and very ripe bananas, with every amount
repeated in grams, mixing and baking steps with times and
temperatures, two variation ideas and three fail-proof tips.

Deterministic: the same text is written on every run.
"""

import os

RECIPE = (
    "ONE-POUND BANANA CAKE — a tender, golden crumb that smells of caramelised banana.\n"
    "Heat oven to 180°C (350°F). Butter and line a 9in (23cm) round tin.\n"
    "Mash 1 lb (454g) very ripe, black-spotted bananas until smooth.\n"
    "Cream 1 lb (454g) soft butter with 1 lb (454g) sugar for 4 min until pale and fluffy.\n"
    "Beat in 1 lb (454g) eggs (about 8), one at a time, plus 1 tsp vanilla.\n"
    "Fold in 1 lb (454g) self-raising flour and 1 tsp baking powder, then the bananas — stir just until combined.\n"
    "Bake 55–65 min until golden, a skewer comes out clean and the top springs back. Cool 10 min in the tin, then on a rack.\n"
    "VARIATIONS: (1) Choc-chip: fold in 100g dark chocolate chips. (2) Brown-butter pecan: brown the butter first, fold in 80g toasted pecans.\n"
    "TIPS: (1) Moist crumb — ripest bananas, no overmixing; stop the moment the flour disappears. (2) Even rise — room-temperature ingredients; tap the tin once to pop big air bubbles. (3) Banana flavour — a pinch of salt makes the banana taste louder.\n"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Gate self-check (competition gate: UTF-8, 1-1000 chars, not blank):
    # fail loudly instead of silently submitting an invalid entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= 1000 or not written.strip():
        raise SystemExit(f"gate failed: entry is {len(written)} chars")
    print(f"Wrote {path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
