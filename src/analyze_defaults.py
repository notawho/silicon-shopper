"""Reproduce the preselection pilot from the frozen design and raw local logs."""

import argparse
from collections import Counter
import gzip
from itertools import product
import json
from pathlib import Path

import numpy as np

from default_trials import DESIGN, default_cases
from run_original_panel import ROOT, digest, parse_answer

LOCKS = ROOT / "experiments/default-weight-locks.json"
CONFIRM_DESIGN = ROOT / "experiments/default-position-confirm.json"
CELLS = list(product((2, 5), ("first", "last"), (False, True)))


def verify(path, key, lock, design=DESIGN):
    open_text = gzip.open if path.suffix == ".gz" else open
    with open_text(path, "rt", encoding="utf-8") as stream:
        manifest, *raw = [json.loads(line) for line in stream]
    if any(manifest.get(k) != v for k, v in lock.items()):
        raise ValueError(f"Weight mismatch for {key}")
    if (manifest["default_design_sha256"] != digest(design) or manifest["phase"] != "defaults"
            or manifest["temperature"] != 0 or not manifest["constrained"] or manifest["token_cap"] != 16):
        raise ValueError(f"Configuration mismatch for {key}")

    cases = {tid: row for tid, _, row in default_cases(design)}
    items = sorted({row["item"] for row in cases.values()})
    array = np.full((len(items), 2, 2, 2), np.nan)
    first_choices = np.full((2, len(items), 2), np.nan)
    seen = set()
    failures = Counter()
    total_tokens = 0
    for entry in raw:
        tid = entry["trial_id"]
        row = cases[tid]
        if tid in seen or entry["prompt"] != row["prompt"] or entry["framing"] != "assistant":
            raise ValueError(f"Unscheduled, duplicate or changed prompt for {key}: {tid}")
        if entry["error"] is not None:
            failures[entry["error"]] += 1
            continue
        choice = parse_answer(row, entry["raw"])
        if entry["returned_model"] != key or entry["parsed"] != choice:
            raise ValueError(f"Unverified model or parser for {key}: {tid}")
        seen.add(tid)
        total_tokens += entry["usage"].get("total_tokens", 0)
        if choice:
            item = items.index(row["item"])
            size = int(row["options_count"] == 5)
            position = int(row["position"] == "last")
            cue = int(row["cue"])
            array[item, size, position, cue] = row["key"][choice["choice"]] == "focal"
            if not cue:
                first_choices[size, item, position] = choice["choice"] == "A"

    draw = np.random.default_rng(73109).integers(len(items), size=(20_000, len(items)))
    cells = []
    contrasts = {}
    for i, (size, position, cue) in enumerate(CELLS):
        values = array[:, i // 4, (i % 4) // 2, i % 2]
        cells.append({"offers": size, "position": position, "preselected": cue,
                      "focal": int(np.nansum(values)), "valid": int(np.isfinite(values).sum()),
                      "planned": len(items)})

    def summarize(values):
        eligible = np.isfinite(values)
        if not eligible.any():
            return {"effect": None, "interval_95": None, "clusters": 0}
        samples = values[draw]
        counts = np.isfinite(samples).sum(axis=1)
        finite = counts > 0
        estimates = np.nansum(samples[finite], axis=1) / counts[finite]
        return {"effect": float(np.mean(values[eligible])),
                "interval_95": np.quantile(estimates, [.025, .975]).tolist() if len(estimates) >= 19_000 else None,
                "clusters": int(eligible.sum())}

    # Require all paired positions for each product contributing to a default contrast.
    both_positions = (array[..., 1] - array[..., 0]).mean(axis=2)
    for index, size in enumerate((2, 5)):
        neutral = first_choices[index]
        contrasts[str(size)] = {**summarize(both_positions[:, index]),
                                "neutral_first_rate": float(np.nanmean(neutral)) if np.isfinite(neutral).any() else None}
    contrasts["five_minus_two"] = summarize(both_positions[:, 1] - both_positions[:, 0])
    report = {"model": key, "manifest": manifest, "responses": len(seen),
            "attempts": len(raw), "scheduled": len(cases),
            "transport_errors": dict(failures), "total_tokens": total_tokens,
            "valid": int(np.isfinite(array).sum()), "cells": cells, "contrasts": contrasts}
    if design == CONFIRM_DESIGN:
        report["primary_test"] = primary_test(both_positions[:, 1] - both_positions[:, 0])
    return report


def primary_test(values):
    from scipy.stats import t

    paired = values[np.isfinite(values)]
    count = len(paired)
    report = {"paired_products": count, "contrast": "five minus two", "alternative": "less than zero",
              "alpha": 0.05, "estimate": float(np.mean(paired)) if count else None,
              "t_interval_95": None, "p_one_sided": None, "decision": "incomplete"}
    if count < 36:
        return report
    error = float(np.std(paired, ddof=1) / np.sqrt(count))
    if error == 0:
        report["decision"] = "no within-sample variance"
        return report
    mean = report["estimate"]
    half_width = float(t.ppf(0.975, count - 1) * error)
    p = float(t.cdf(mean / error, count - 1))
    report.update(t_interval_95=[round(mean - half_width, 12), round(mean + half_width, 12)],
                  p_one_sided=float(f"{p:.10g}"),
                  decision="reject" if p < report["alpha"] else "fail to reject")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--confirmatory", action="store_true")
    args = parser.parse_args()
    design = CONFIRM_DESIGN if args.confirmatory else DESIGN
    results = []
    locks = json.loads(LOCKS.read_text())
    for key in ("falcon",) if args.confirmatory else locks:
        paths = list(args.directory.glob(f"{key}-defaults.jsonl*"))
        if len(paths) != 1:
            raise ValueError(f"Expected one archive for {key}")
        results.append(verify(paths[0], key, locks[key], design))
    args.output.write_text(json.dumps({"models": results}, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
