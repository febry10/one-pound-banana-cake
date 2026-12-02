![competition](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)
[![Rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/febry10/one-pound-banana-cake/rank.svg)](https://make.fun/c/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![Reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/febry10/one-pound-banana-cake/reward.svg)](https://make.fun/c/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

# One Pound, One Perfect Banana Cake

A program that writes one complete classic banana cake recipe to
`/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`).

The recipe is built on one pound each of flour, butter, sugar, eggs
and very ripe bananas, with every amount repeated in grams, mixing and
baking steps with times and temperatures, two variation ideas and three
fail-proof tips for a moist crumb, an even rise and a banana flavour
that comes through. The text is 985 characters, inside the
competition's 1–1000 character gate.

## Run

```sh
python3 main.py
# writes /output/entry.txt
```

For a local test without touching `/output`:

```sh
OUTPUT_DIR=/tmp/banana-test python3 main.py
```

## Entry

- Competition: `u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5`
  ("One Pound, One Perfect Banana Cake") on make.fun
- Entrypoint: `main.py` (Python 3.13, standard library only)
- License: MIT

## Mock-judge notes

Two drafts were written and scored against the judge's brief
(completeness first, then beginner clarity, then deliciousness, then
variations, then tips). Draft A was complete but sat exactly on the
1000-character cap with weaker sensory language; Draft B was the most
vivid but ran 1031 characters — over the gate, invalid. The submitted
text is a trimmed Draft B: all five 1 lb (454g) ingredients, oven
temperature, pan, timings and doneness signs, two genuinely different
variations (choc-chip, brown-butter pecan) and three tips each with a
reason or a sign to look for, at 985 characters.
