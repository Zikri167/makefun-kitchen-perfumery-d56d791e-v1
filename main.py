#!/usr/bin/env python3
"""Write a short Libre-inspired DIY perfume recipe to entry.txt."""
import os

TEXT = """Libre-inspired kitchen perfume: one 30 g bottle, an original blend.
Scent oils are 18%: 5.4 g oils + 24.6 g perfumer's alcohol = 30.0 g.
Top (1.9 g): lavender 0.8 g, mandarin 0.6 g, blackcurrant 0.2 g, petitgrain 0.3 g.
Heart (1.6 g): lavender 0.3 g, orange blossom 0.9 g, jasmine 0.4 g.
Base (1.9 g): musk 0.6 g, vanilla 0.7 g, cedar 0.4 g, ambergris 0.2 g.
Tare a glass bottle on a 0.1 g scale; weigh base, then heart, then top.
Swirl 1 minute, cap, and let the oils marry for 48 hours in darkness.
Pour in the alcohol in three additions, shaking each time; confirm 30.0 g.
Macerate 14 days cool and dark, shaking gently daily; rest 2 days, then decant off sediment.
Patch test: one diluted drop inside the elbow, wait 24 hours; do not use if red or itchy.
"""


def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
