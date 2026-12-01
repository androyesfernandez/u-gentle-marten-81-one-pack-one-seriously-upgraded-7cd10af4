"""One Pack, One Seriously Upgraded Bowl.

Writes the winning recipe text to /output/entry.txt as UTF-8.
The text is a complete upgrade of a single pack of instant noodles:
exact amounts, timed steps with heat levels, two variations and
three tips. Gate: 1-1000 characters, not only whitespace.
"""

import os

ENTRY = """MISO-BUTTER JAMMY-EGG RAMEN
Boil 1 egg in boiling water 6.5 min, ice bath 2 min, peel, halve. Melt 15g butter in a pan, medium, 1 min; fry 60g sliced mushrooms 3 min. Stir in 1 tbsp white miso, 1 tsp soy sauce, 1 tsp chilli oil, 1 tsp rice vinegar, zest of 1/2 lime; take off heat. Cook 1 pack instant noodles in 500ml boiling water, high, 2.5 min; drain, reserve 100ml. Dissolve seasoning sachet in reserved water. Return noodles to pot, add miso butter, seasoned water, 1/2 tsp sugar, 40g shredded cabbage; toss 1 min low. Top with egg, 1 sliced spring onion, 1 tbsp crispy garlic, lime wedge.
Variations: (1) Swap mushrooms for 60g prawns; fry 2 min in butter before miso. (2) Swap cabbage for 60g frozen peas; add with noodles for last 1 min.
Tips: (1) Noodles 30 sec under pack time; they finish in hot sauce. (2) Toss only 1 min on low — longer turns noodles soggy. (3) Squeeze lime just before eating to lift richness."""


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry differs from the recipe text")
    if len(written.encode("utf-8")) != len(text.encode("utf-8")):
        raise ValueError("written entry byte length differs")
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
