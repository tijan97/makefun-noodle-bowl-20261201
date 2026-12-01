"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe (one pack only) to
/output/entry.txt, UTF-8, 1-1000 characters. Stdlib only.
"""

import os

RECIPE = """One pack, one bowl, properly upgraded: a single pack of instant noodles, ramen-style.

BROTH: Simmer in 500 ml water with the sachet, 1 tsp soy sauce, 1 tsp sesame oil, 1 tsp chilli crisp, a squeeze of lime. Simmer gently.

PROTEIN & EGG: Fry 100 g sliced chicken thigh, 1 tsp oil, medium-high, 3 minutes a side, salted. Egg soft-boiled 6.5 minutes, iced, halved.

VEG: 60 g shredded cabbage and 40 g sliced mushrooms in for the last 60 seconds.

COOK: Noodles 3 minutes, medium heat, stir once. Drain, keep 100 ml broth, return noodles with it.

FINISH: Top with chicken, egg halves, 1 sliced spring onion, 1 tsp toasted sesame seeds, chilli oil.

VARIATIONS: (1) Miso-butter: 1 tbsp miso + a knob of butter, no chilli crisp. (2) Peanut-lime: 1 tbsp peanut butter in the broth, extra lime.

TIPS: (1) 3 minutes only, springy not soggy. (2) Broth tight: 100 ml clings, 500 ml drowns. (3) Top off heat: greens bright, egg jammy."""


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
