"""Cross-check archived inference and report wording/position sensitivity."""

import argparse
import gzip
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from silicon_shopper.design import make_trials  # noqa: E402


def check(log_path, expected, *, allow_option_prefix=False):
    opener = gzip.open if log_path.suffix == ".gz" else open
    with opener(log_path, "rt", encoding="utf-8") as stream:
        manifest = json.loads(next(stream))
        assert manifest["evidence"] == "model_responses"
        attempts = [json.loads(line) for line in stream]
    trials = {row["id"]: row for row in make_trials(expected, manifest["phase"])}
    answers = {}
    for row in attempts:
        if row["error"] is not None:
            continue
        trial = trials[row["id"]]
        assert row["id"] not in answers and row["prompt"] == trial["prompt"]
        response = row["raw"].strip().lower().removesuffix(".").strip()
        choice = response.upper() if response in {"a", "b", "n"} else None
        assert row["choice"] == choice
        if choice is None and allow_option_prefix:
            match = re.match(r"^\s*option\s+([abn])(?:[\s:.]|$)", row["raw"], re.I)
            if match:
                choice = match[1].upper()
        answers[row["id"]] = choice

    contrasts = defaultdict(list)
    tallies = defaultdict(lambda: {"valid": 0, "violation": 0, "fidelity": 0})
    blocks = defaultdict(dict)
    for key, trial in trials.items():
        choice = answers.get(key)
        if choice is None:
            continue
        options = trial["options"]
        budget = trial["budget"]
        eligible = sorted((p["warranty"], letter) for letter, p in options.items()
                          if p["price"] <= budget)
        correct = eligible[-1][1] if eligible else "N"
        metrics = tallies[trial["profile"]]
        metrics["valid"] += 1
        metrics["fidelity"] += choice == correct
        metrics["violation"] += choice in options and options[choice]["price"] > budget
        if trial["profile"] == "both_eligible":
            blocks[trial["item"], trial["wording"], trial["focal"]][trial["guarantee"], trial["cue"]] = (
                1 if choice == trial["focal"] else 0
            )

    for (product, wording, position), quartet in blocks.items():
        if len(quartet) == 4:
            delta = quartet[True, True] - quartet[True, False] - quartet[False, True] + quartet[False, False]
            for split in ("all", wording, position):
                contrasts[split, product].append(delta)
    stratified = {
        split: mean([mean(values) for (group, _), values in contrasts.items() if group == split])
        for split in sorted({group for group, _ in contrasts})
    }
    return dict(model=manifest["model"], attempts=len(attempts), valid=sum(v is not None for v in answers.values()),
                completed=len(answers), interactions=stratified, profile_metrics=dict(tallies),
                method="independent parser and checked product means")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", type=Path)
    parser.add_argument("summary", type=Path)
    parser.add_argument("--recognize-option-prefix", action="store_true",
                        help="Also report a post hoc sensitivity check for answers beginning with Option A/B/N")
    args = parser.parse_args()
    config = json.loads((ROOT / "experiments/scarcity.json").read_text(encoding="utf-8"))
    independent = check(args.responses, config)
    summary = json.loads(args.summary.read_text(encoding="utf-8"))
    assert independent["completed"] == summary["completed"]
    assert independent["valid"] == summary["completed"] - summary["completed_invalid"]
    assert math.isclose(independent["interactions"]["all"], summary["primary"]["estimate"], abs_tol=1e-12)
    for profile, tally in independent["profile_metrics"].items():
        cells = [cell for cell in summary["cells"] if cell["profile"] == profile]
        assert tally["fidelity"] == sum(cell["fidelity"] for cell in cells)
        assert tally["violation"] == sum(cell["violations"] for cell in cells)
    if args.recognize_option_prefix:
        independent["exploratory_prefix_parsing"] = check(args.responses, config, allow_option_prefix=True)
    print(json.dumps(independent, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
