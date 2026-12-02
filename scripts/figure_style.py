"""The project's one figure style and one palette. Every later figure script loads it:

    from figure_style import COLORS, DIVERGING, SEQUENTIAL, new_figure, finish, save

Run by itself, it writes the colors for the HTML report (docs/figure_colors.json), the
color-vision check (output/tables/palette_check.csv) and the sample figure
(output/figures/style_sample.png and .pdf). It uses and changes no data.

Run: python3 scripts/figure_style.py
"""
import json
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "output" / "figures"

# ---- one color per category, the same in every figure -----------------------
# The three variables were approved by the analyst on 2026-12-02.
COLORS = {
    "period": {"2019": "#2a78d6", "June 2021-July 2022": "#eb6834"},
    "bad_day": {"Bad day (30% or more late)": "#b3261e", "Not a bad day": "#8a8a85"},
    "traffic": {"Fewest flights": "#c68bd3", "Middle": "#7c4f86", "Most flights": "#361e3b"},  # ordered: light to dark
}
NAMES = {"period": "Period", "bad_day": "Bad day", "traffic": "Third of the airport's own days, by scheduled departures"}
ONE = "#3f5f7f"                                                      # a figure with a single group
DIVERGING = ["#b3261e", "#e58a84", "#f0efec", "#7fb0e8", "#1c5cab"]  # numeric with a middle: negative, 0, positive
SEQUENTIAL = ["#eef1f4", "#b9c9d8", "#7f9cb8", "#3f5f7f", "#1d3550"]  # numeric from low to high
INK, MUTED, GRID, PAPER = "#1a1a19", "#52514e", "#e4e3df", "#ffffff"
FONTS = ["Arial", "Helvetica", "DejaVu Sans"]
SIZE = {"title": 18, "label": 14, "tick": 13, "caption": 11}
cmap = lambda name: LinearSegmentedColormap.from_list(name, {"diverging": DIVERGING, "sequential": SEQUENTIAL}[name])

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": FONTS, "font.size": SIZE["tick"], "text.color": INK,
    "figure.facecolor": PAPER, "axes.facecolor": PAPER, "savefig.facecolor": PAPER, "figure.figsize": (10, 5.8),
    "axes.titlesize": SIZE["title"], "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlepad": 14,
    "axes.labelsize": SIZE["label"], "axes.labelcolor": INK, "axes.edgecolor": MUTED, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.axisbelow": True, "grid.color": GRID, "grid.linewidth": 1.0, "xtick.labelsize": SIZE["tick"], "ytick.labelsize": SIZE["tick"],
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelcolor": INK, "ytick.labelcolor": INK, "legend.frameon": False, "legend.fontsize": SIZE["tick"],
    "lines.linewidth": 2.2, "lines.markersize": 8, "pdf.fonttype": 42,
})


REPORT_WIDTH = 6.5  # inches: the text width of the LaTeX report


def report_size():
    """Text sizes for a figure saved 6.5 inches wide: readable in the report and when a slide shows it full width."""
    SIZE.update({"title": 11.5, "label": 9.5, "tick": 8.5, "caption": 7.5})
    plt.rcParams.update({"font.size": SIZE["tick"], "axes.titlesize": SIZE["title"], "axes.labelsize": SIZE["label"], "xtick.labelsize": SIZE["tick"],
                         "ytick.labelsize": SIZE["tick"], "legend.fontsize": SIZE["tick"], "axes.titlepad": 8, "lines.linewidth": 1.8, "lines.markersize": 5.5,
                         "grid.linewidth": 0.7, "axes.linewidth": 0.8, "xtick.major.width": 0.8, "ytick.major.width": 0.8})


def new_figure(*args, **kw):
    return plt.subplots(*args, layout="constrained", **kw)


def finish(fig, caption):
    """The caption gives the data source and the number of rows shown."""
    fig.supxlabel(caption, x=0.01, ha="left", fontsize=SIZE["caption"], color=MUTED)


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(FIGURES / f"{name}.{ext}", dpi=200, metadata={"CreationDate": None} if ext == "pdf" else None)
    plt.close(fig)


# ---- color-vision check: Machado, Oliveira and Fernandes (2009) full-severity simulation, distance in OKLab x 100
SIM = {"normal": np.eye(3),
       "protanopia": np.array([[.152286, 1.052583, -.204868], [.114503, .786281, .099216], [-.003882, -.048116, 1.051998]]),
       "deuteranopia": np.array([[.367322, .860646, -.227968], [.280085, .672501, .047413], [-.011820, .042940, .968881]]),
       "tritanopia": np.array([[1.255528, -.076749, -.178779], [-.078411, .930809, .147602], [.004733, .691367, .303900]])}


def linear(h):
    v = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    return np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4)


def oklab(lin):
    lms = np.cbrt(np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]]) @ np.clip(lin, 0, 1))
    return 100 * np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]]) @ lms


def contrast(h):
    """Contrast of a color with the white background (WCAG ratio)."""
    return 1.05 / (float(linear(h) @ [.2126, .7152, .0722]) + .05)


def check():
    import pandas as pd
    flat = [(v, k, h) for v, d in COLORS.items() for k, h in d.items()]
    rows = []
    for (v1, k1, h1), (v2, k2, h2) in combinations(flat, 2):
        d = {n: float(np.linalg.norm(oklab(m @ linear(h1)) - oklab(m @ linear(h2)))) for n, m in SIM.items()}
        worst = min(d[n] for n in SIM if n != "normal")
        rows.append((v1, k1, v2, k2, "same variable" if v1 == v2 else "different variables", *d.values(), worst, "pass" if worst >= TARGET else "BELOW TARGET"))
    return pd.DataFrame(rows, columns=["Variable 1", "Category 1", "Variable 2", "Category 2", "Pair", *SIM, "Smallest color-vision distance", f"At least {TARGET}"])


TARGET = 8  # smallest allowed distance under any simulated deficiency


def sample():
    """Every category in its color, then the same colors as each color-vision deficiency sees them."""
    views = list(SIM)
    flat = [(v, k, h) for v, d in COLORS.items() for k, h in d.items()]
    fig, axes = new_figure(1, 4, figsize=(13, 6.6), sharey=True, width_ratios=[1.25, 1, 1, 1])
    y, ys, gap = 0, [], None
    for v, k, h in flat:
        y += 1.6 if gap not in (None, v) else 1
        ys.append(y)
        gap = v
    tops = {v: ys[[f[0] for f in flat].index(v)] for v in COLORS}
    for ax, n in zip(axes, views):
        for yy, (v, k, h) in zip(ys, flat):
            shown = np.clip(SIM[n] @ linear(h), 0, 1)
            rgb = np.where(shown <= .0031308, 12.92 * shown, 1.055 * shown ** (1 / 2.4) - .055)
            ax.barh(yy, 1, color=rgb, height=.72)
            ax.plot([1.2, 1.75], [yy, yy], color=rgb)
            ax.plot([1.48], [yy], "o", color=rgb)
        ax.set_title({"normal": "As drawn"}.get(n, n.capitalize()), fontsize=SIZE["label"])
        ax.set_xlim(0, 1.85)
        ax.set_xticks([0, .5, 1, 1.5], [""] * 4)
        ax.grid(axis="y", visible=False)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0)
    axes[0].set_yticks(ys, [k for _, k, _ in flat])
    axes[0].invert_yaxis()
    for v, t in tops.items():
        axes[0].text(0, t - .52, {"period": "Period", "bad_day": "Bad day", "traffic": "Scheduled departures (thirds)"}[v], fontsize=SIZE["caption"], color=MUTED, va="bottom")
    fig.suptitle("Every category keeps one color, shown as bars and lines", x=.01, ha="left", fontsize=SIZE["title"], fontweight="bold")
    finish(fig, "Style sample: no data shown. Simulation: Machado, Oliveira and Fernandes (2009), full severity.")
    save(fig, "style_sample")


if __name__ == "__main__":
    out = {"categories": COLORS, "names": NAMES, "single_group": ONE, "diverging": DIVERGING, "sequential": SEQUENTIAL,
           "ink": INK, "muted": MUTED, "grid": GRID, "background": PAPER, "font": ", ".join(FONTS[:2]) + ", sans-serif", "written_by": "scripts/figure_style.py"}
    (ROOT / "docs" / "figure_colors.json").write_text(json.dumps(out, indent=2) + "\n")
    t = check()
    t.to_csv(ROOT / "output" / "tables" / "palette_check.csv", index=False, float_format="%.2f")
    sample()
    print(t.round(1).iloc[:, [1, 3, 4, 5, 6, 7, 8, 9, 10]].to_string(index=False))
    print({k: round(contrast(h), 2) for d in COLORS.values() for k, h in d.items()})
    print("text contrast:", round(contrast(INK), 1), round(contrast(MUTED), 1))
