"""Toasted Rice Under Vanilla Coffee - room scent recipe entry.

Writes the recipe text to entry.txt in MAKEFUN_OUTPUT_DIR,
falling back to OUT_DIR when MAKEFUN_OUTPUT_DIR is not set.
Stdlib only.
"""

import os

ENTRY = "\n".join(
    [
        "Toasted Rice Under Vanilla Coffee (room only, 94g)",
        "Weigh 60g jasmine rice, 18g coarse dark coffee, 8g vanilla sugar, 4g cocoa nibs, 3g orange peel, 1g cracked cardamom: 60+18+8+4+3+1=94g. Coffee:vanilla sugar 18:8, neither note leads.",
        "1. Toast rice, dry pan, medium heat, 6 minutes, stirring every 30 seconds, until pale gold and nutty, never brown.",
        "2. Tip into a ceramic bowl; fold in coffee, cocoa, peel, cardamom, then vanilla sugar last so it melts on warm grains, not the pan.",
        "3. Set in the room; stir at 0, 20, 40 minutes. By minute 10: a first spoonful of affogato - dark roast softened by vanilla, orange on top.",
        "Too bitter? Spoon out 6g coffee. Too faint? Crush 6 beans from the bowl. Lasts ~90 minutes; re-toast 3 minutes to revive once. Room only: never on skin, no oils/solvents.",
    ]
)


def check_length(text):
    """Gate: entry must be 1-800 characters and not only whitespace."""
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip(), "entry is only whitespace"
    return len(text)


def check_grams():
    """Recipe masses must add up: rice+coffee+sugar+cocoa+peel+cardamom."""
    grams = [60, 18, 8, 4, 3, 1]
    assert 60 + 18 + 8 + 4 + 3 + 1 == 94
    assert sum(grams) == 94
    assert "60+18+8+4+3+1=94g" in ENTRY
    return sum(grams)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    check_length(ENTRY)
    check_grams()
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
