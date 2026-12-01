#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun).

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt. The pitch was picked from 7 candidates (5 drafted
here, 2 from DeepSeek brainstorming) by critique against the judge's
brief: stays on the 1 kg high-protein pizza, protein made concrete
with ingredients and amounts, crust/sauce/cheese/toppings that sound
worth craving, practical for an ordinary cook with a home oven, and
tight and vivid with no filler.
"""

import os

TEXT = (
    "One kilo of pizza, 115 grams of protein, and not a single sad diet "
    "compromise in sight. The dough is 250g strong flour kneaded with 200g "
    "thick Greek yoghurt, so it bakes up chewy with a proper crisp base. "
    "On top: rich, garlicky tomato sauce, 150g low-fat mozzarella that still bubbles "
    "and stretches, and 180g of paprika-rubbed chicken breast. One tray, one home "
    "oven, 25 minutes. Pizza night stays pizza night — it just finally "
    "pulls its weight."
)


def main():
    # Gate guard: the entry must be 1-600 chars of non-whitespace UTF-8 text.
    # Fail loudly here rather than shipping an invalid entry.
    if not TEXT.strip() or len(TEXT) > 600:
        raise SystemExit(f"entry invalid: {len(TEXT)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
