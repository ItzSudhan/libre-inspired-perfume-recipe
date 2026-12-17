"""Write the Libre-inspired perfume recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 800

ENTRY = """Lavender Liberty: inspired by Libre (not the original formula)
One 10 ml spray bottle. Weigh on a 0.01 g scale.

TOP
Lavender oil (carries into the heart) 0.30 g
Mandarin oil 0.20 g
Petitgrain oil 0.10 g
Blackcurrant bud absolute, 10% dilution 0.10 g

HEART
Orange blossom absolute 0.10 g
Jasmine absolute, 10% dilution 0.15 g

BASE
White musk 0.25 g
Vanilla absolute 0.20 g
Atlas cedarwood oil 0.15 g
Ambergris accord (Ambroxan 10%) 0.25 g

Perfumer's alcohol 5.70 g
Total 7.50 g (24% oils, eau de parfum strength)

1. Tare the bottle. Weigh in base, then heart, then top.
2. Add the alcohol, cap and swirl 30 seconds.
3. Rest in a dark cupboard 2 weeks, shaking every few days.

Patch test: dab on your inner forearm and wait 48 hours. Any redness or itch, don't wear it.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    if len(text) > LIMIT:
        raise SystemExit("entry is %d characters, over the %d limit" % (len(text), LIMIT))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
