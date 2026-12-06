"""One Perfect Dish: Rendang Sapi, West Sumatra's slow beef braise.

The program assembles one concrete Indonesian recipe -- the dish, its
ingredients with amounts, and the steps a home cook follows -- and
writes it to entry.txt under the output directory the harness gives.
The gate for this bounty takes 1 to 1000 characters of UTF-8 text, so
the recipe is measured before anything is written: a draft that runs
long or comes out blank is refused here, not at the scorer.
"""

import os

LIMIT = 1000

TITLE = (
    "Rendang Sapi \u2014 West Sumatra beef braised in coconut milk "
    "until the sauce cooks down to a dark glaze and the meat "
    "tears with a spoon."
)

PANTRY = (
    "For 4: 800 g beef chuck in 5 cm cubes; 700 ml coconut milk; "
    "3 tbsp kerisik (toasted coconut); 2 tsp salt; "
    "1 tbsp palm sugar."
)

PASTE = (
    "Blend smooth: 10 shallots, 5 garlic cloves, 8 dried red "
    "chillies (soaked), 4 cm galangal, 3 cm ginger, 2 cm turmeric, "
    "1 tsp coriander seed."
)

AROMATICS = (
    "Also in the pot: 2 bruised lemongrass stalks, 4 kaffir lime "
    "leaves, 1 turmeric leaf, 1 tsp tamarind pulp."
)

STEPS = [
    "Beef, paste, aromatics and coconut milk into a wide pot; "
    "stir well. Boil over medium heat, then drop to the barest simmer.",
    "Simmer uncovered 2 hours, stirring every 20 minutes so nothing "
    "catches.",
    "Stir in kerisik, salt and sugar; simmer 1 to 1.5 hours more, "
    "stirring often, until the sauce thickens, darkens and splits "
    "into oil.",
    "Done when oil shines at the edges, the sauce clings like a glaze "
    "and a cube yields to a spoon. Rest 15 minutes; serve with hot "
    "steamed rice.",
]


def build_recipe():
    """Join the parts into the single text the judge reads."""
    lines = [TITLE, "", PANTRY, PASTE, AROMATICS, ""]
    lines += ["%d. %s" % (n, step) for n, step in enumerate(STEPS, 1)]
    return "\n".join(lines)


def validate(text):
    """Refuse anything the gate would refuse, before writing it."""
    if not text.strip():
        raise SystemExit("refusing to write a blank entry")
    if len(text) > LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(text), LIMIT)
        )
    for needle in ("beef", "coconut milk", "galangal", "lemongrass"):
        if needle not in text.lower():
            raise SystemExit("recipe lost its rendang marker: " + needle)


def main():
    text = build_recipe()
    validate(text)
    print("entry: %d chars, %d steps" % (len(text), len(STEPS)))
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
