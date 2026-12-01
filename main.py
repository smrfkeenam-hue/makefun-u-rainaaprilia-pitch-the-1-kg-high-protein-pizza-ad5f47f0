"""Pitch the 1 kg High-Protein Pizza.

Writes the entry pitch to $MAKEFUN_OUTPUT_DIR/entry.txt with no
trailing newline. Python standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "This is a whole kilo of pizza with 130g of protein \u2014 and it still "
    "tastes like pizza. The base is just 220g self-raising flour and 220g "
    "Greek yoghurt, kneaded in five minutes, no yeast, no proving. On top: "
    "100g tomato passata, 150g mozzarella, 20g parmesan, 150g chicken "
    "breast, peppers and spinach. The maths: 44g of protein from the base, "
    "40g from the cheeses, 46g from the chicken. A quarter gives 32g of "
    "protein, more than a shake; the whole kilo is about 1,600 calories. "
    "Twelve minutes in a 220\u00b0C home oven, it comes out blistered, "
    "golden and crisp. Pizza night, with the numbers on your side."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
