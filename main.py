"""Vanilla-coffee room scent from ordinary kitchen ingredients."""
import os

RECIPE = (
    "Velvet Cafe Room Scent\n"
    "You need: 500 g water, 30 g coarsely ground coffee (or 2 tbsp), "
    "1 vanilla pod split lengthwise (or 5 g vanilla extract), 20 g "
    "brown sugar, 2 g ground cinnamon, 1 strip of orange peel, and a "
    "pinch (1 g) of salt.\n"
    "1. Add everything to a small saucepan and bring just to a gentle "
    "simmer — never a rolling boil.\n"
    "2. Lower the heat to the minimum and let it steam for 20-30 "
    "minutes, topping up with 100 g hot water if it reduces too far.\n"
    "3. Switch off, leave uncovered, and let the scent drift; re-warm "
    "10 minutes for a fresh wave. Refrigerate leftovers up to 3 days.\n"
    "The scent: warm espresso softened by creamy vanilla, a whisper of "
    "cinnamon and bright orange — like the doorway of an expensive "
    "hotel cafe. Room scent only; do not apply to skin."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
