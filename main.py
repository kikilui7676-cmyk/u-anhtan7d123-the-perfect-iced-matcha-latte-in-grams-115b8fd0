import os

ENTRY = """Iced Matcha Latte (350 g glass)
4 g ceremonial matcha, sifted · 60 g water at 75°C · 180 g cold whole milk · 12 g honey or 1:1 syrup · 90 g ice
1. Whisk matcha with 20 g of the water into a smooth paste, no dry pockets.
2. Add the remaining 40 g water; whisk fast in an M shape for 20-30 seconds until pale-green foam covers the surface.
3. Stir honey into the cold milk, then pour it over the ice in the glass.
4. Pour the matcha slowly over the back of a spoon so it layers on top; serve unstirred, stir before drinking.
Checkpoint: vivid green, fine foam, first sip grassy-sweet, not bitter or watery.
Tip: never use water over 80°C — it scalds matcha bitter; 4 g to 60 g keeps it strong as the ice melts.
Rescue: clumps, strain it; too bitter, add 30 g milk + 3 g honey; too weak, use less ice next time, not less milk.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
