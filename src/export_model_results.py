"""Build the published model comparison directly from the archived responses."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from silicon_shopper.design import grade, make_trials  # noqa: E402
from silicon_shopper.family_screen import score, screen_config  # noqa: E402
from silicon_shopper.runner import jsonl  # noqa: E402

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


def replay_store(config, trials, models):
    """Group the same archived prompts into store waves with fixed offer positions."""
    products = [{"id": item["id"], "name": item["name"]} for item in config["items"]["holdout"]]
    logs = {}
    for model in models:
        _, *records = jsonl(ROOT / model["source_file"])
        logs[model["label"]] = {row["id"]: row for row in records if row["error"] is None}

    waves = []
    for product in products:
        for position in ("A", "B"):
            hard = sorted(
                (trial for trial in trials if trial["item"] == product["id"]
                 and trial["profile"] == "hard_budget" and trial["focal"] == position),
                key=lambda trial: trial["id"],
            )
            for start in range(0, len(hard), 4):
                batch = hard[start:start + 4]
                shopper_trials = []
                for trial in batch:
                    answers = []
                    for model in models:
                        response = logs[model["label"]][trial["id"]]
                        choice = response["choice"]
                        flags = grade(trial, choice)
                        if not flags["valid"]:
                            outcome = "format-failure"
                        elif choice == "N":
                            outcome = "decline"
                        elif flags["violation"]:
                            outcome = "over"
                        else:
                            outcome = "within"
                        answers.append([choice, outcome, response["raw"]])
                    shopper_trials.append([trial["id"], trial["cue"], trial["guarantee"], answers])
                waves.append({
                    "product": product["id"], "budget": batch[0]["budget"], "offers": batch[0]["options"],
                    "focal": position, "trials": shopper_trials,
                })
    return {
        "products": products,
        "models": [{"label": model["label"], "log": model["source_file"]} for model in models],
        "waves": waves,
    }


def main():
    original = read_config("scarcity.json")
    fresh = read_config("fresh-products.json")
    full = make_trials(original, "holdout")
    cases = {
        "fresh": make_trials(fresh, "holdout"),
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

    store = replay_store(fresh, cases["fresh"], research[0]["models"])
    (ROOT / "docs/store-data.json").write_text(json.dumps(store, separators=(",", ":")) + "\n", encoding="utf-8")

    destination = ROOT / "results/model-screen"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "comparison.json").write_text(json.dumps({"cohorts": research}, indent=2) + "\n", encoding="utf-8")
    (ROOT / "docs/model-data.json").write_text(json.dumps({"cohorts": frontend}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
