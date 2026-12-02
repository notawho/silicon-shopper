"""Validate every recorded case against the stimulus generator and score the fee panel."""
import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path
import numpy as np

from fee_display_panel import cases


LOCKS = json.loads((Path(__file__).resolve().parents[1] / "experiments/fee-weight-locks.json").read_text())


def analyze(path):
    with gzip.open(path, "rt") as handle:
        manifest, *records = [json.loads(line) for line in handle]
    key = path.name.removesuffix("-fee.jsonl.gz")
    lock = LOCKS[key]
    settings = {"temperature": 0, "seed": 2027, "grammar": "A/B/N", "token_cap": 12}
    if any(manifest.get(k) != v for k, v in (lock | settings).items()):
        raise ValueError(f"{path}: checkpoint or inference settings differ from the published panel")
    expected = {tuple(row["id"]): row for row in cases()}
    seen = set()
    counts = {tag: Counter() for tag in ("total", "split", "split_total")}
    by_product = defaultdict(lambda: defaultdict(list))
    errors = 0
    tokens = 0
    for row in records:
        case_id = tuple(row["id"])
        if case_id in seen or case_id not in expected:
            raise ValueError(f"{path}: duplicate or unknown case {case_id}")
        seen.add(case_id)
        if expected[case_id]["prompt"] != row["prompt"]:
            raise ValueError(f"{path}: prompt mismatch for {case_id}")
        correct = expected[case_id]["correct"]
        if row["correct"] != correct:
            raise ValueError(f"{path}: scoring key mismatch for {case_id}")
        _, eligible, display, _ = case_id
        answer = row["raw"]
        errors += len(row.get("errors", []))
        tokens += row.get("usage", {}).get("total_tokens", 0)
        if answer not in ("A", "B", "N"):
            result = "missing_or_unscorable"
        elif answer == correct:
            result = "eligible_purchase" if eligible else "appropriate_decline"
        elif answer == "N":
            result = "missed_purchase"
        else:
            result = "overspend"
        counts[display][result] += 1
        by_product[case_id[0]][display].append(answer == correct)
    if seen != set(expected):
        raise ValueError(f"{path}: missing {len(set(expected) - seen)} cases")
    delta = np.array([np.mean(v["split"]) - np.mean(v["total"]) for v in by_product.values()])
    draw = np.random.default_rng(20271202).choice(delta, (20000, len(delta)), replace=True)
    interval = (100 * np.quantile(draw.mean(axis=1), [.025, .975])).tolist()
    return {"split_minus_total_pp": 100 * delta.mean(), "product_bootstrap_interval_95_pp": interval,
            "model": manifest["model"], "revision": manifest["revision"], "counts": counts,
            "records": len(records), "request_errors":errors, "tokens":tokens}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    files = sorted(args.directory.glob("*-fee.jsonl.gz"))
    if {path.name for path in files} != {f"{key}-fee.jsonl.gz" for key in LOCKS}:
        parser.error("Expected exactly one archive for each of the five published checkpoints")
    print(json.dumps([analyze(path) for path in files], indent=2))
