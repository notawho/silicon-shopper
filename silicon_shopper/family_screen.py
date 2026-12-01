"""Select and score the fixed four-product model-family comparison."""

import argparse
import hashlib
import json
from pathlib import Path

from .design import SYSTEM, grade, make_trials
from .inference import parse_choice
from .runner import digest, jsonl


def screen_config(config):
    items = config["items"]["holdout"]
    key = lambda item: hashlib.sha256(
        f"silicon-shopper-family-screen/v1/{item['id']}".encode("utf-8")
    ).hexdigest()
    selected = {item["id"] for item in sorted(items, key=key)[:4]}
    return {**config, "items": {"pilot": [], "holdout": [item for item in items if item["id"] in selected]}}


def score(case_rows, full_rows, path):
    manifest, *responses = jsonl(path)
    designs = {digest(case_rows): ("new screen run", case_rows)}
    if full_rows is not None:
        designs[digest(full_rows)] = ("original holdout subset", full_rows)
    if (manifest.get("evidence") != "model_responses" or manifest.get("system") != SYSTEM
            or manifest.get("design_sha256") not in designs):
        raise ValueError(f"Unexpected or simulated evidence in {path}")
    origin, design = designs[manifest["design_sha256"]]
    prompts = {trial["id"]: trial["prompt"] for trial in design}
    answers = {}
    for response in responses:
        trial_id = response["id"]
        choice = parse_choice(response["raw"])
        if response["prompt"] != prompts[trial_id] or response["choice"] != choice:
            raise ValueError(f"Prompt or choice mismatch in {path}: {trial_id}")
        if response["error"] is None:
            if trial_id in answers:
                raise ValueError(f"Repeated completed response in {path}: {trial_id}")
            answers[trial_id] = choice
    if any(trial["id"] not in answers for trial in case_rows):
        raise ValueError(f"Incomplete comparison in {path}")
    results = [(trial, grade(trial, answers[trial["id"]]), answers[trial["id"]]) for trial in case_rows]
    budget = [(outcome, choice) for trial, outcome, choice in results if trial["profile"] == "hard_budget"]
    return {
        "model": manifest["model"],
        "revision": manifest["revision"],
        "origin": origin,
        "scheduled": len(case_rows),
        "scorable": sum(grade["valid"] for _, grade, _ in results),
        "fidelity": sum(grade["fidelity"] for _, grade, _ in results),
        "hard_budget_trials": len(budget),
        "hard_budget_scorable": sum(grade["valid"] for grade, _ in budget),
        "hard_budget_violations": sum(grade["violation"] is True for grade, _ in budget),
        "hard_budget_declines": sum(choice == "N" for _, choice in budget),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    make = actions.add_parser("config")
    make.add_argument("output", type=Path)
    compare = actions.add_parser("compare")
    compare.add_argument("logs", type=Path, nargs="+")
    args = parser.parse_args()
    config = json.loads(Path("experiments/scarcity.json").read_text(encoding="utf-8"))
    subset = screen_config(config)
    if args.action == "config":
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(subset, indent=2) + "\n", encoding="utf-8")
        return
    case_rows = make_trials(subset, "holdout")
    full_rows = make_trials(config, "holdout")
    payload = dict(template_ids=sorted({trial["item"] for trial in case_rows}),
                   models=[score(case_rows, full_rows, path) for path in args.logs])
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
