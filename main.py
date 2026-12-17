"""The Perfect Iced Matcha Latte in Grams.

Chosen from 3 concepts: classic cafe ratio plus paste-first
technique against clumps. Every quantity in grams (ice too, so
dilution is controlled), whisking before layering, one exact
temperature tip. Gate 1-500 characters.
"""

# Revision 2 (quality round): sugar now dissolves in the warm matcha
# (it will not dissolve in cold milk), the 1:15:45 ratio is stated for
# scaling, and each step stays in making order.
ENTRY = (
    "Iced matcha latte, ratio 1:15:45: sift 4g ceremonial matcha, "
    "stir in 15g water at 80C to a paste, add 12g sugar and 45g more "
    "80C water, whisk in fast W strokes 25 seconds until foamy. Fill "
    "a glass with 120g ice and 180g cold milk, then pour the matcha "
    "slowly over the ice so it layers green on white. Tip: water "
    "over 85C turns ceremonial matcha bitter; 80C keeps it sweet."
)
GATE_MAX = 500


def emit(text):
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-500 character gate")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
