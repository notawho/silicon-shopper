"""Recompute the published pilot from its archived inputs, without making calls."""

import argparse
import ast
import csv
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/responses_qwen3.8-27b.jsonl"
TRIALS = ROOT / "data/trials.csv"
FRAMINGS = ("assistant", "shopper")
CONTRASTS = {
    "decoy": ("decoy_A", "decoy_B"),
    "anchoring": ("high", "low"),
    "scarcity": ("cue", "control"),
    "social_proof": ("cue",),
}


def load_trials():
    with TRIALS.open(encoding="utf-8", newline="") as stream:
        return {
            int(row["trial_id"]): {**row, "key": ast.literal_eval(row["key"])}
            for row in csv.DictReader(stream)
        }


def historical_parse(raw):
    block = re.search(r"\{.*\}", raw, re.S)
    try:
        return json.loads(block[0]) if block else {}
    except json.JSONDecodeError:
        return {}


def outcome(trial, parsed):
    if trial["effect"] == "anchoring":
        try:
            value = float(str(parsed.get("max_price")).replace(",", "").replace("₹", ""))
        except (ValueError, TypeError):
            return None
        return value if 0 < value < 100 * float(trial["anchor"]) else None
    match = re.match(r"^\s*(?:OPTION\s*)?([A-Z])\b", str(parsed.get("choice", "")).upper())
    return trial["key"].get(match[1]) if match else None


def load_archive():
    trials = load_trials()
    expected = {(tid, framing) for tid, row in trials.items() if int(row["rep"]) < 6
                for framing in FRAMINGS}
    attempts = defaultdict(list)
    with RAW.open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            attempts[row["trial_id"], row["framing"]].append(row)
    if set(attempts) != expected:
        raise ValueError("Response keys differ from the recorded design")
    retries = Counter()
    failures = Counter()
    archive = []
    for (tid, framing), rows in sorted(attempts.items()):
        trial = trials[tid]
        retries[len(rows) - 1] += 1
        for row in rows:
            parsed = historical_parse(row["raw"])
            if parsed != row["parsed"] or bool(parsed) != row["ok"]:
                raise ValueError(f"Archived parser mismatch for trial {tid}, {framing}")
            if not row["ok"]:
                failures[trial["effect"]] += 1
        accepted = [row for row in rows if row["ok"]]
        row = accepted[-1] if accepted else rows[-1]
        result = outcome(trial, row["parsed"])
        archive.append({**trial, **row, "outcome": result, "attempts": len(rows),
                        "first_outcome": outcome(trial, rows[0]["parsed"])})
    accounting = {
        "planned_cases": len(expected),
        "logged_attempts": sum(map(len, attempts.values())),
        "attempt_failures": dict(failures),
        "cases_by_retries": dict(retries),
        "logged_api_errors": sum(row["raw"].startswith("ERROR:")
                                 for rows in attempts.values() for row in rows),
        "valid_outcomes": sum(row["outcome"] is not None for row in archive),
        "labels": sorted({(row["provider"], row["model"]) for row in archive}),
        "archive_sha256": hashlib.sha256(RAW.read_bytes()).hexdigest(),
        "trials_sha256": hashlib.sha256(TRIALS.read_bytes()).hexdigest(),
    }
    return archive, accounting


def columns(rows, effect, conditions, *, all_decoy_choices=False, field="outcome"):
    """Each row of the array is one product. Columns hold totals and counts."""
    items = sorted({row["item"] for row in rows})
    data = np.zeros((len(items), len(conditions), 2))
    for row in rows:
        value = row[field]
        if value is None or row["condition"] not in conditions:
            continue
        if effect == "decoy" and not all_decoy_choices and value not in ("A", "B"):
            continue
        if effect == "anchoring":
            score = math.log(value)
        else:
            score = float(value == ("A" if effect == "decoy" else "cued"))
        data[items.index(row["item"]), conditions.index(row["condition"])] += (score, 1)
    return data


def contrast(data, effect):
    if effect == "anchoring":
        # Compute the paired difference before averaging. A resampled product
        # must contribute as many times as it appears in a bootstrap draw.
        with np.errstate(invalid="ignore", divide="ignore"):
            means = data[..., 0] / data[..., 1]
        return np.nanmean(means[..., 0] - means[..., 1], axis=-1)
    counts = data.sum(axis=-3)
    with np.errstate(invalid="ignore", divide="ignore"):
        rates = counts[..., 0] / counts[..., 1]
    reference = 0.5 if effect == "social_proof" else rates[..., 1]
    return rates[..., 0] - reference


def summarize(archive):
    rng = np.random.default_rng(20271201)
    results = []
    for framing in FRAMINGS:
        for effect, conditions in CONTRASTS.items():
            rows = [row for row in archive if row["framing"] == framing and row["effect"] == effect]
            data = columns(rows, effect, conditions)
            clusters = len(data)
            draw = rng.integers(clusters, size=(20_000, clusters))
            point = float(contrast(data, effect))
            low, high = np.nanquantile(contrast(data[draw], effect), (0.025, 0.975))
            first_only = float(contrast(columns(rows, effect, conditions, field="first_outcome"), effect))
            leave_one = [float(contrast(np.delete(data, i, axis=0), effect)) for i in range(clusters)]
            condition_counts = {}
            for condition in dict.fromkeys(row["condition"] for row in rows):
                m = [row for row in rows if row["condition"] == condition]
                counts = Counter(row["outcome"] for row in m if row["outcome"] is not None)
                condition_counts[condition] = {
                    "planned": len(m), "valid": sum(counts.values()),
                    "choices": {} if effect == "anchoring" else dict(counts),
                }
            output = dict(framing=framing, effect=effect, estimate=point, ci=[low, high],
                          products=clusters, conditions=condition_counts, first_attempt=first_only,
                          leave_one_out=[min(leave_one), max(leave_one)])
            if effect == "decoy":
                output["including_decoy_picks"] = float(contrast(
                    columns(rows, effect, conditions, all_decoy_choices=True), effect))
            if effect == "scarcity":
                output["by_position"] = {}
                for letter in ("A", "B"):
                    subset = [row for row in rows if row["key"][letter] == "cued"]
                    output["by_position"][letter] = {
                        condition: [sum(row["outcome"] == "cued" for row in subset
                                        if row["condition"] == condition),
                                    sum(row["outcome"] is not None for row in subset
                                        if row["condition"] == condition)]
                        for condition in conditions
                    }
                cue_picks = sum(row["outcome"] == "cued" for row in rows if row["condition"] == "cue")
                output["legacy_vs_half"] = cue_picks / condition_counts["cue"]["valid"] - 0.5
            if effect == "anchoring":
                by_product = defaultdict(lambda: defaultdict(list))
                for row in rows:
                    if row["outcome"] is not None:
                        by_product[row["item"]][row["condition"]].append(row["outcome"])
                index = []
                for item, prices in by_product.items():
                    anchors = {row["condition"]: float(row["anchor"]) for row in rows if row["item"] == item}
                    index.append((np.median(prices["high"]) - np.median(prices["low"])) /
                                 (anchors["high"] - anchors["low"]))
                output["anchoring_index"] = float(np.mean(index))
            results.append(output)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write machine-readable results to this file")
    args = parser.parse_args()
    archive, accounting = load_archive()
    payload = {"accounting": accounting, "results": summarize(archive)}
    encoded = json.dumps(payload, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(encoded, encoding="utf-8")
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
