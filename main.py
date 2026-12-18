"""Write the Libre-inspired perfume recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 800

ENTRY = """Lavender Liberty: inspired by Libre, an original blend
One 30 ml spray bottle, eau de parfum. Every amount is 0.3 g or more, so a 0.1 g pocket scale is enough.

TOP 1.8 g
Lavender oil 0.6 g
Mandarin oil 0.6 g
Petitgrain oil 0.3 g
Blackcurrant bud absolute, 10% 0.3 g

HEART 1.2 g
Lavender oil 0.4 g
Orange blossom absolute, 10% 0.4 g
Jasmine absolute, 10% 0.4 g

BASE 1.8 g
White musk 0.6 g
Vanilla absolute, 10% 0.5 g
Cedarwood oil 0.4 g
Ambergris accord (Ambroxan 10%) 0.3 g

Perfumer's alcohol 19.2 g
Total 24.0 g (20% oils)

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
