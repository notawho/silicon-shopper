"""Plot pre-specified holdout interaction estimates for both checkpoints."""

import json
from pathlib import Path

from plot_audit import GREEN, INK, PAPER, RED, figure, footer
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]


def main():
    folder = ROOT / "results/stock-cue"
    fig, ax = figure("Does the guarantee change the effect?",
                     "Stock-warning × dispatch-guarantee interaction, held-out prompts")
    labels = []
    for index, name in enumerate(("qwen", "smollm")):
        data = json.loads((folder / f"holdout-{name}.json").read_text(encoding="utf-8"))
        result = data["primary"]
        model = data["manifest"]["model"].rsplit("/", 1)[-1].removesuffix("-Instruct")
        labels.append(f"{model}\n{result['complete_blocks']} / {result['blocks']} quartets")
        point, low, high = [100 * x for x in [result["estimate"], *result["ci_95"]]]
        ax.errorbar(point, index, xerr=[[point - low], [high - point]], fmt="o",
                    color=(RED, GREEN)[index], capsize=5, markersize=8, lw=2)
        ax.annotate(f"{point:+.1f} pp", (point, index), xytext=(0, 13),
                    textcoords="offset points", ha="center", weight="bold", color=INK)
    ax.axvline(0, color=GREEN, lw=1, linestyle="--", alpha=.75)
    ax.set(ylim=(1.55, -.55), yticks=(0, 1), yticklabels=labels,
           xlabel="Difference between the two stock-warning effects (percentage points)")
    ax.tick_params(axis="x", colors=INK)
    fig.set_facecolor(PAPER)
    footer(fig, "95% product-cluster intervals across 32 holdout templates.\n"
           "Each quartet compares the same product, wording and position across all four treatments.")
    # Use the holdout label on this chart rather than the archival figure date.
    fig.texts[-1].set_text("SILICON SHOPPER  /  STOCK-CUE HOLDOUT")
    fig.savefig(folder / "holdout-interaction.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
