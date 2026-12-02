"""Validate every recorded case against the stimulus generator and score the fee panel."""
import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
from fee_display_panel import cases


def analyze(path):
    with gzip.open(path, "rt") as handle:
        manifest, *records = [json.loads(line) for line in handle]
    assert len(manifest["revision"]) == 40 and len(manifest["weight_sha256"]) == 64
    expected = {tuple(row["id"]): row for row in cases()}
    seen = set()
    counts = {tag: Counter() for tag in ("total", "split", "split_total")}
    errors = 0
    tokens = 0
    for row in records:
        case_id = tuple(row["id"])
        assert case_id not in seen
        seen.add(case_id)
        assert expected[case_id]["prompt"] == row["prompt"]
        correct = expected[case_id]["correct"]
        assert row["correct"] == correct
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
    assert seen == set(expected)
    return {"model": manifest["model"], "revision": manifest["revision"], "counts": counts,
            "records": len(records), "request_errors":errors, "tokens":tokens}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    files = sorted(args.directory.glob("*-fee.jsonl.gz"))
    if not files:
        parser.error("No raw fee-panel archives found")
    print(json.dumps([analyze(path) for path in files], indent=2))
