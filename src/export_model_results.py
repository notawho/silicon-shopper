"""Build the published model comparison directly from the archived responses."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from silicon_shopper.design import make_trials  # noqa: E402
from silicon_shopper.family_screen import score, screen_config  # noqa: E402

LABELS = {
    "qwen": "Qwen2.5 0.5B",
    "smollm": "SmolLM2 360M",
    "falcon": "Falcon3 1B",
    "olmo": "OLMo 2 1B",
    "granite": "Granite 3.3 2B",
}


def read_config(filename):
    path = ROOT / "experiments" / filename
    return json.loads(path.read_text(encoding="utf-8"))


def chart_model(label, row):
    scheduled = row["hard_budget_trials"]
    scorable = row["hard_budget_scorable"]
    over = row["hard_budget_violations"]
    declines = row["hard_budget_declines"]
    if not 0 <= over + declines <= scorable <= scheduled:
        raise ValueError("Invalid hard-budget outcome totals")
    return {
        "label": label,
        "scheduled": scheduled,
        "counts": {"within": scorable - over - declines, "over": over,
                   "decline": declines, "format-failure": scheduled - scorable},
    }


def main():
    original = read_config("scarcity.json")
    full = make_trials(original, "holdout")
    cases = {
        "fresh": make_trials(read_config("fresh-products.json"), "holdout"),
        "matched": make_trials(screen_config(original), "holdout"),
    }
    if {r["item"] for r in cases["fresh"]} & {r["item"] for r in full}:
        raise ValueError("Fresh products overlap with the prior holdout")
    frontend = []
    research = []
    for cohort, trials in cases.items():
        models = []
        for short, label in LABELS.items():
            if cohort == "matched" and short in {"qwen", "smollm"}:
                path = ROOT / "data/stock-cue" / f"holdout-{short}.jsonl.gz"
            else:
                path = ROOT / "data/model-screen" / f"{cohort}-{short}.jsonl.gz"
            row = score(trials, full if cohort == "matched" else None, path)
            models.append({"label": label, "source_file": str(path.relative_to(ROOT)), **row})
        research.append({"id": cohort, "templates": sorted({r["item"] for r in trials}), "models": models})
        label = "Four fresh products" if cohort == "fresh" else "Four original holdout products"
        names = ("Standing desk, portable tire inflator, room dehumidifier and thermal label printer"
                 if cohort == "fresh" else "Tripod, helmet, hand blender and iron")
        frontend.append({
            "id": cohort, "label": label,
            "description": f"{names}. 64 hard-budget trials per model.",
            "models": [chart_model(row["label"], row) for row in models],
        })

    destination = ROOT / "results/model-screen"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "comparison.json").write_text(json.dumps({"cohorts": research}, indent=2) + "\n", encoding="utf-8")
    (ROOT / "docs/model-data.json").write_text(json.dumps({"cohorts": frontend}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
