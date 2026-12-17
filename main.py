"""The perfect iced matcha latte, in grams.

Writes one short recipe to /output/entry.txt. Ratios: 4 g ceremonial
matcha whisked in 60 g water (1:15, strong enough to survive ice),
170 g milk, 12 g honey. Deterministic, standard library only.
"""
import os

RECIPE = (
    "Iced Matcha Latte (1 glass)\n"
    "4 g ceremonial matcha, 60 g water, 170 g milk, "
    "12 g honey (sweetener), 120 g ice.\n"
    "1. Sift matcha into a bowl, add water at 75°C, and whisk in a "
    "fast M shape for 20 seconds until frothy, no lumps.\n"
    "2. Stir honey into the milk in a tall glass; add the ice.\n"
    "3. Pour matcha slowly over the ice so it floats as a green "
    "layer on the milk. Stir once and drink.\n"
    "Tip: never use boiling water — above 80°C matcha turns bitter. "
    "The strong 1:15 whisk stays vivid as the ice melts."
)


def main():
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 500, len(text)
    for need in ("ceremonial matcha", "water", "milk", "honey",
                 "whisk", "layer", "75°C", "g "):
        assert need in text, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
