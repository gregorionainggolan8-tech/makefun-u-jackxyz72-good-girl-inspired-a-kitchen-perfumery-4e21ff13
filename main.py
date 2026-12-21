#!/usr/bin/env python3
"""Write a Good Girl inspired-by kitchen perfumery recipe to /output/entry.txt."""

import os

ENTRY = """Good Girl, Inspired: Kitchen Perfume
Bright tuberose-jasmine heart, coffee-cacao middle, sweet almond-tonka-vanilla base. Cosmetic-grade fragrance oils/absolutes only, no food flavouring; follow each oil's skin-safe limit.

Weigh (0.1g kitchen scale):
Heart: tuberose 2.0g, jasmine sambac 1.5g.
Middle: coffee 1.5g, cacao 1.0g.
Base: almond 1.0g, tonka bean 1.0g, vanilla 1.0g.
Perfumer's alcohol 41.0g (solvent only, not a note).
Total 50.0g, 18% oils.

Mixing: 1) Tare a clean, dry glass bottle. Add base first, then coffee, florals last to keep them bright. 2) Add alcohol, cap, label/date, shake 1 minute. Gloves on; alcohol is flammable, keep from flames/children.

Curing: macerate capped, dark/cool, 3-4 weeks; shake daily week 1, then weekly. If cloudy, rest 2 days, paper-filter to a spray bottle.

Patch test: after curing, dab inside elbow, wait 24 hours. Use only with no itch, redness or burning; never on broken skin, eyes or face. Stop if irritation appears.
"""


NOTES = ("almond", "coffee", "tuberose", "jasmine sambac", "tonka bean", "cacao", "vanilla")
GRAMS = (2.0, 1.5, 1.5, 1.0, 1.0, 1.0, 1.0, 41.0)  # seven notes + solvent


def validate(entry: str) -> None:
    """Fail loudly rather than submit a recipe that breaks the gate."""
    assert 1 <= len(entry) <= 1000, len(entry)
    for note in NOTES:
        assert note in entry, note
    assert abs(sum(GRAMS) - 50.0) < 1e-9
    assert abs(sum(GRAMS[:-1]) / sum(GRAMS) - 0.18) < 1e-9


def main() -> None:
    validate(ENTRY)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local run fallback when /output is not writable.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
