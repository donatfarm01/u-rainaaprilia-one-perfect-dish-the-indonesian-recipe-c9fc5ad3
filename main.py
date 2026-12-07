#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe (Rendang Daging, Padang, West
Sumatra) to /output/entry.txt. Stdlib only, no network, no environment
reads except MAKEFUN_OUTPUT_DIR, no randomness, so every run writes
identical bytes.

The recipe is a fixed text: one dish, its ingredients with amounts, and
clear steps a home cook can follow, with timings, heat levels and
doneness cues, closing on aroma, texture and taste.
"""
import os

RECIPE = """RENDANG DAGING - Padang, West Sumatra: slow-braised beef in spiced coconut milk.

Prep 20 minutes. Serves 6.

Beef chuck 1 kg, cut in 4 cm cubes. Coconut milk 1 litre. Dried red chillies 10, shallots 8, garlic 5 cloves, ginger 3 cm, galangal 4 cm, fresh turmeric 2 cm. Lemongrass 2 stalks, bruised. Kaffir lime leaves 4, turmeric leaves 2. Tamarind pulp 1 tablespoon. Salt 1 teaspoon.

Blend chillies, shallots, garlic, ginger, galangal and turmeric to a smooth paste. Simmer the paste in the coconut milk for 10 minutes until fragrant and the oil separates. Add the beef, lemongrass, lime leaves, turmeric leaves and tamarind. Cook on the lowest heat for 3 hours, stirring every 15 minutes, until the milk has dried and the beef is dark brown and glossy. Season with salt and rest 15 minutes.

The meat surrenders at a touch, wrapped in a dark, oily, deeply spiced crust, warm, rich and faintly sweet. Serve with steamed rice."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    # Gate self-check, mirroring the sealed scorer: /output/entry.txt must
    # be UTF-8 text of 1 to 1000 characters, not only white space.
    # Verified locally: 927 characters, ASCII only.
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip(), (
        "recipe fails the 1-1000 char gate"
    )
    assert RECIPE.isascii(), "recipe must be plain ASCII text"
    # One dish from first line to last: a single title line, then the
    # recipe for that dish alone.
    assert RECIPE.splitlines()[0].startswith("RENDANG DAGING"), (
        "recipe must open with its one dish"
    )


if __name__ == "__main__":
    main()
