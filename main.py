#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete recipe to /output/entry.txt (UTF-8, 1-1000 chars).
Python 3.13 standard library only, no network.
"""

import os

ENTRY = """Sunrise Fridge-Raid Scramble
10 min, one pan, ~$1.60, ~22g protein per serving

Ingredients:
- 2 eggs
- 1 slice of bread, torn into chunks
- 1/2 cup frozen veg
- 2 tbsp plain yogurt (or a splash of milk)
- 1 small handful grated cheese
- Salt, pepper, a pinch of paprika, a dash of hot sauce

Cost: eggs $0.60, bread $0.15, veg $0.30, yogurt $0.25, cheese $0.30 = $1.60 total

Steps:
1. Heat a little oil in a pan over medium heat and fry the frozen veg for 2 minutes until soft and dry.
2. Whisk the eggs with the yogurt, salt, pepper, paprika and hot sauce.
3. Pour the eggs into the pan and stir gently; toss in the bread chunks so they soak up the egg.
4. Cook 2-3 minutes until just set and golden at the edges, then scatter the cheese on top, lid on for 30 seconds to melt it.
5. Eat from the pan. One fork to wash.

Why it works: crispy-edged egg, bread that eats like savoury French toast, and 22g of protein for less than a coffee. The veg makes it a real meal, and it all keeps for days."""

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
