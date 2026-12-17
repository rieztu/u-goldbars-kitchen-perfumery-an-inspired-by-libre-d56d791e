#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Libre recipe.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt when the variable is unset.
"""

import os
from pathlib import Path

ENTRY = """Lavender Freedom — a Libre-inspired kitchen perfume (one 30 g bottle)
An original take on Libre's public notes, not the proprietary formula. You need a 0.01 g scale, a small glass beaker, pipettes, and a clean 30 ml spray bottle.

Ingredients (grams)
Top: lavender oil 0.80, mandarin oil 0.60, blackcurrant bud absolute 0.15, petitgrain oil 0.45.
Heart: lavender oil 0.70, orange blossom absolute 0.90, jasmine absolute 0.60.
Base: cosmetic musk oil 0.80, vanilla absolute 0.45, cedarwood oil 0.35, ambergris-style ambroxan oil 0.20.
Perfumer's alcohol (96% cosmetic ethanol): 24.00. Total 30.00 g, a 20% fragrance load — eau de parfum strength.

Method
1. Weigh the base oils into the beaker and swirl; add the heart oils and swirl again, so the heavy notes anchor the blend.
2. Add the top oils last to keep the mandarin and petitgrain bright; stir gently 30 seconds.
3. Pour in the alcohol slowly, stirring, until one clear liquid forms. Funnel into the bottle, cap, and shake 10 seconds.
4. Macerate 14 days in a cool, dark cupboard, shaking daily for the first week; rest 2 more days. Test on a blotter: sparkling citrus-lavender, then orange blossom and jasmine, then warm vanilla-musk. Still sharp? Give it another week.

Safety: patch-test one spray on your inner elbow and wait 24 hours before wearing; stop if redness or itching appears, and keep away from eyes and flame.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
