"""Draw the numbers 0 to 63 as the cover image for an article about MA-001.

Run from this folder:
    python figure.py
Uses the enumeration in check.py and writes research/article-images/ma-001-results.png. The text is
in Swedish, because articles on Debatt-AI are written in Swedish.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch

import check

plt.rcParams["font.family"] = "DejaVu Sans"  # ships with matplotlib, so the image is the same everywhere
OUTPUT = Path(__file__).resolve().parents[2] / "research" / "article-images" / "ma-001-results.png"
LARGEST = 63
COLUMNS = 8  # one column per remainder modulo 8
IMPOSSIBLE, POSSIBLE, INK, MUTED = "#6a4ce2", "#efefef", "#191919", "#5c5c5c"


def draw():
    figure = plt.figure(figsize=(12.6, 8.4), dpi=150, facecolor="white")
    figure.text(0.04, 0.945, "MA-001  |  OPEN MATHEMATICS LAB", color=MUTED, fontsize=14, weight="bold")
    figure.text(0.04, 0.875, "Tal som inte är summan av tre kvadrater", color=INK, fontsize=25, weight="bold")
    figure.legend(handles=[Patch(color=IMPOSSIBLE, label="Går inte"),
                           Patch(color=POSSIBLE, label="Går, till exempel 14 = 1 + 4 + 9")],
                  loc="upper left", bbox_to_anchor=(0.03, 0.86), ncols=2, frameon=False, fontsize=17,
                  labelcolor=INK, handlelength=1, handleheight=1)
    axes = figure.add_axes((0.04, 0.09, 0.92, 0.695))
    impossible = set(check.not_sums(LARGEST))
    for n in range(LARGEST + 1):
        row, column = divmod(n, COLUMNS)
        marked = n in impossible
        axes.add_patch(FancyBboxPatch((column + 0.06, row + 0.08), 0.88, 0.84, linewidth=0,
                                      boxstyle="round,pad=0,rounding_size=0.06",
                                      facecolor=IMPOSSIBLE if marked else POSSIBLE))
        axes.text(column + 0.5, row + 0.52, str(n), ha="center", va="center", fontsize=23,
                  color="white" if marked else MUTED, weight="bold" if marked else "normal")
    axes.set_xlim(0, COLUMNS)
    axes.set_ylim((LARGEST + 1) // COLUMNS, 0)
    axes.axis("off")
    figure.text(0.04, 0.035, "Hela högra kolumnen ger resten 7 vid division med 8.  28 = 4 · 7 och 60 = 4 · 15.",
                color=INK, fontsize=16)
    return figure


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    draw().savefig(OUTPUT)
