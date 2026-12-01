"""Generate paper figures, a social preview and a PDF carousel from the audit."""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/audited"
PAPER, INK, RED, GREEN, GRID = "#f7f2e9", "#202523", "#a33427", "#38574a", "#d2caba"
ROLES = ("assistant", "shopper")
LABELS = ("Assistant", "Shopper role-play")


def figure(title, subtitle):
    fig = plt.figure(figsize=(8.8, 5.4), facecolor=PAPER)
    fig.text(.07, .9, title, fontsize=25, fontfamily="DejaVu Serif", color=INK)
    fig.text(.07, .84, subtitle, fontsize=10, color=GREEN)
    ax = fig.add_axes((.22, .23, .68, .51), facecolor=PAPER)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(length=0, labelsize=10, colors=INK)
    ax.grid(axis="x", color=GRID, lw=.8)
    ax.set_axisbelow(True)
    return fig, ax


def footer(fig, text):
    fig.text(.07, .10, text, fontsize=8.5, color=GREEN, linespacing=1.5)
    fig.text(.07, .05, "SILICON SHOPPER  /  NOVEMBER 2026 ARCHIVE",
             fontsize=8, weight="bold", color=RED)


def estimates(data, effect, title, subtitle, axis_label, limits, transform, null, note):
    fig, ax = figure(title, subtitle)
    labels = []
    for index, (role, label) in enumerate(zip(ROLES, LABELS)):
        row = data[role, effect]
        values = [transform(x) for x in [row["estimate"], *row["ci"]]]
        estimate, low, high = values
        n = sum(c["valid"] for c in row["conditions"].values())
        if effect == "decoy":
            n = sum(c["choices"].get(k, 0) for name, c in row["conditions"].items()
                    if name != "control" for k in ("A", "B"))
        labels.append(f"{label}\nresponses n = {n}")
        ax.errorbar(estimate, index, xerr=[[estimate - low], [high - estimate]], fmt="o",
                    color=(RED, GREEN)[index], capsize=5, markersize=8, lw=2)
        ax.annotate(f"{estimate:.1f}" if effect != "anchoring" else f"{estimate:.2f}×",
                    (estimate, index), xytext=(0, 13), textcoords="offset points",
                    ha="center", weight="bold", color=INK)
    ax.axvline(null, color=GREEN, lw=1, linestyle="--", alpha=.6)
    ax.set(xlim=limits, ylim=(1.55, -.55), yticks=(0, 1), yticklabels=labels, xlabel=axis_label)
    footer(fig, note)
    fig.savefig(OUT / f"{effect}.png", dpi=160)
    return fig


def render_title(size=(8.8, 5.4)):
    fig = plt.figure(figsize=size, facecolor=PAPER)
    fig.text(.07, .86, "SILICON SHOPPER  /  ARYAN SRIVASTAVA", fontsize=12, weight="bold", color=RED)
    fig.text(.07, .77, "When AI becomes\nthe buyer.", fontsize=43, va="top",
             fontfamily="DejaVu Serif", color=INK, linespacing=1.0)
    fig.text(.07, .37, "2 / 60", fontsize=40, weight="bold", color=RED)
    fig.text(.43, .37, "32 / 60", fontsize=40, weight="bold", color=GREEN)
    fig.text(.07, .31, "with a stock warning", fontsize=12, color=INK)
    fig.text(.43, .31, "without a stock warning", fontsize=12, color=INK)
    fig.text(.07, .15, "Focal option picks in the shopping-assistant framing.\n"
             "Ten products, one language model, archived responses.", fontsize=11, color=GREEN)
    return fig


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"text.color": INK, "axes.labelcolor": INK, "font.family": "DejaVu Sans"})
    payload = json.loads((ROOT / "results/audit.json").read_text(encoding="utf-8"))
    data = {(r["framing"], r["effect"]): r for r in payload["results"]}
    intervals = "95% intervals resample 10 product templates per framing. Responses are repeated model outputs."
    scale = lambda x: 100 * x
    preview = render_title((10, 5.25))
    preview.savefig(OUT / "social-preview.png", dpi=120)
    plt.close(preview)
    title = render_title()
    plots = [
        estimates(data, "scarcity", "A stock warning changed the choice", "Focal option with warning vs designated control",
                  "Difference in focal picks (percentage points)", (-75, 5), scale, 0,
                  "Assistant: 2/60 with a warning vs 32/60 without. Role-play: 8/60 vs 32/60.\n" + intervals),
        estimates(data, "decoy", "A different decoy moved premium share", "Premium-oriented decoy vs budget-oriented decoy",
                  "Difference in premium share (percentage points)", (-5, 60), scale, 0,
                  "Denominators include A/B choices in the two decoy conditions.\n" + intervals),
        estimates(data, "anchoring", "A higher anchor moved quoted prices", "Geometric mean of within-product high/low price ratios",
                  "High-anchor price / low-anchor price", (.85, 2.65), math.exp, 1,
                  "Stated maximum price in a prompt. No purchase took place.\n" + intervals),
        estimates(data, "social_proof", "More ratings won the comparison", "4.3 stars with 18,240 ratings vs 4.6 stars with 37",
                  "Share choosing the higher-count offer (%)", (0, 105), lambda x: 100 * (x + 0.5), 50,
                  "Assistant: 59/60. Role-play: 58/59. The offers differed in both star average and review count.\n" + intervals),
    ]
    with PdfPages(OUT / "silicon-shopper-carousel.pdf", metadata={
        "Title": "When AI becomes the buyer", "Author": "Aryan Srivastava, IIT Delhi"
    }) as pdf:
        for fig in [title, *plots]:
            pdf.savefig(fig)
            plt.close(fig)


if __name__ == "__main__":
    main()
