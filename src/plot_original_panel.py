"""Plot the assistant stock-warning contrast before and after weighting positions."""

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt  # noqa: E402


def plot(studies, destination):
    complete = [study for study in studies
                if study["phases"].get("replication", {}).get("responses") == 800
                and study["phases"].get("pilot", {}).get("responses") == 160]
    if not complete:
        raise ValueError("The chart requires models with completed matched schedules")
    background, ink, muted = "#111c2e", "#f6ebd6", "#a8bbd2"
    amber, lime = "#ffc675", "#c9f274"
    fig, ax = plt.subplots(figsize=(10.4, 5.65), facecolor=background)
    ax.set_facecolor(background)
    fig.subplots_adjust(left=.245, right=.96, top=.76, bottom=.215)
    models = []
    for i, study in enumerate(complete):
        scarce = next(result for result in study["results"]
                      if result["framing"] == "assistant" and result["effect"] == "scarcity")
        model = study["manifests"][0]["model"].split("/")[1]
        models.append(model.replace("-Instruct", "").replace("-instruct", "").replace("-Chat-v1.0", ""))
        for label, row, offset, color in (
            ("Observed layout", scarce, .115, amber),
            ("Each position weighted equally", scarce["equal_position"], -.115, lime),
        ):
            est = row["estimate"]
            if est is None:
                continue
            interval = row["interval_95"]
            if interval:
                ax.hlines(i + offset, 100 * interval[0], 100 * interval[1], color=color, lw=1.6)
            ax.scatter([100 * est], [i + offset], s=38, color=color, zorder=3,
                       label=label if i == 0 else None)
    ax.set_yticks(range(len(models)), labels=models, color=ink)
    ax.invert_yaxis()
    ax.tick_params(axis="both", colors=muted, pad=9, length=0)
    ax.grid(axis="x", color="#304160", lw=.75)
    ax.axvline(0, color="#7790b3", lw=1)
    ax.set_xlabel("Change in selection of the focal offer (percentage points)", color=ink, labelpad=12)
    for spine in ax.spines.values():
        spine.set_visible(False)
    leg = ax.legend(loc="lower center", bbox_to_anchor=(.48, 1.06), ncol=2, frameon=False)
    for item in leg.get_texts():
        item.set_color(ink)
    fig.text(.055, .94, "Stock warnings and offer order", color=ink, fontsize=23, weight="bold", va="top")
    fig.text(.055, .864, "The same archived shopping prompts across open-weight models", color=muted, fontsize=11)
    fig.text(.055, .065, "Assistant framing · 10 product templates · 95% product-cluster bootstrap intervals",
             color=muted, fontsize=9)
    fig.text(.96, .065, "Silicon Shopper · @notawho", color=muted, fontsize=9, ha="right")
    fig.savefig(destination, dpi=130, facecolor=background)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    plot(json.loads(args.results.read_text())["studies"], args.output)


if __name__ == "__main__":
    main()
