"""Verify and summarize the cross-model original-effect replay archives."""

import argparse
from collections import Counter
import gzip
import json
import math
from pathlib import Path
import re
import warnings

import numpy as np

from audit import CONTRASTS, FRAMINGS, columns, contrast, outcome
from run_original_panel import CONFIG, ROOT, digest, parse_answer, prompt_for, schedule

PHASES = ("diagnostic", "pilot", "replication")
TRIAL_CHECKSUM = digest(ROOT / "data/trials.csv")


def archive(path, panel, key, phase):
    expected = {(tid, role): row for tid, role, row in schedule(phase)}
    model, repo, _ = panel["checkpoints"][key]
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as stream:
        manifest, *logs = [json.loads(line) for line in stream]
    if (manifest["model"] != model or manifest["weight_repository"] != repo
            or manifest["key"] != key or manifest["phase"] != phase
            or manifest["runtime"] != panel["runtime"] or manifest["trials_sha256"] != TRIAL_CHECKSUM
            or not re.fullmatch(r"[0-9a-f]{40}", manifest["revision"])
            or not re.fullmatch(r"[0-9a-f]{64}", manifest["weight_sha256"])
            or manifest["constrained"] != (phase != "diagnostic")
            or manifest["temperature"] != 0 or manifest["seed"] != 2027 or manifest["token_cap"] != 16):
        raise ValueError(f"Unknown provenance: {path}")

    errors = Counter()
    exclusions = Counter()
    tokens = Counter()
    resolved = {}
    for log in logs:
        case = log["trial_id"], log["framing"]
        trial = expected[case]
        if case in resolved or log["prompt"] != prompt_for(trial, case[1]):
            raise ValueError(f"Invalid or duplicate prompt in {path}: {case}")
        if log["error"] is not None:
            errors[log["error"]] += 1
            continue
        if log["returned_model"] != key or log["parsed"] != parse_answer(trial, log["raw"]):
            raise ValueError(f"Inference result failed identity or parser check: {path}: {case}")
        parsed = log["parsed"]
        result = outcome(trial, parsed) if parsed is not None else None
        exclusion = None
        if parsed is None:
            exclusion = "length_or_format" if log.get("finish_reason") == "length" else "format"
        elif result is None:
            exclusion = "outside_historical_anchor_range" if trial["effect"] == "anchoring" else "unrecognized_choice"
        if exclusion:
            exclusions[exclusion] += 1
        tokens.update({key: value for key, value in log["usage"].items()
                       if isinstance(value, int) and not isinstance(value, bool)})
        tokens["cached_prompt_tokens"] += log["usage"].get("prompt_tokens_details", {}).get("cached_tokens", 0)
        resolved[case] = {"outcome": result, "parsed": parsed is not None}

    rows = [{**trial, "framing": case[1], **resolved.get(case, {"outcome": None, "parsed": False})}
            for case, trial in expected.items()]
    report = {"planned": len(expected), "attempts": len(logs), "responses": len(resolved),
              "unresolved": len(expected) - len(resolved), "transport_failures": dict(errors),
              "format_accepted": sum(row["parsed"] for row in rows), "exclusions": dict(exclusions),
              "valid_outcomes": sum(row["outcome"] is not None for row in rows), "token_usage": dict(tokens),
              "per_effect": {effect: {"planned": sum(row["effect"] == effect for row in rows),
                                      "format_accepted": sum(row["effect"] == effect and row["parsed"] for row in rows)}
                             for effect in CONTRASTS}}
    return manifest, rows, report


def estimate(array, effect, draw):
    with np.errstate(invalid="ignore", divide="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        point = float(contrast(array, effect))
        samples = contrast(array[draw], effect)
    samples = samples[np.isfinite(samples)]
    if not math.isfinite(point) or len(samples) < 0.95 * len(draw):
        interval = None
    else:
        interval = np.quantile(samples, (0.025, 0.975)).tolist()
    return {"estimate": point if math.isfinite(point) else None, "interval_95": interval,
            "finite_bootstrap_draws": len(samples)}


def results(rows):
    output = []
    for role in FRAMINGS:
        for effect, contrasts in CONTRASTS.items():
            block = [r for r in rows if r["framing"] == role and r["effect"] == effect]
            counts = {}
            for condition in sorted({row["condition"] for row in block}):
                subset = [row for row in block if row["condition"] == condition]
                outcomes = [row["outcome"] for row in subset if row["outcome"] is not None]
                counts[condition] = {"planned": len(subset), "valid": len(outcomes),
                                     "outcomes": {} if effect == "anchoring" else dict(Counter(outcomes))}
            array = columns(block, effect, contrasts)
            n = len(array)
            if not n:
                continue
            draw = np.random.default_rng(20271201).integers(n, size=(20_000, n))
            entry = {"framing": role, "effect": effect, "template_clusters": n,
                     "conditions": counts, **estimate(array, effect, draw)}
            if effect == "decoy":
                inclusive = columns(block, effect, contrasts, all_decoy_choices=True)
                entry["including_dominated_picks"] = estimate(inclusive, effect, draw)
            if effect == "scarcity":
                # Retain every product cluster, even when a position was unavailable in one cluster.
                items = sorted({row["item"] for row in block})
                layout = np.zeros((n, 2, 2, 2))
                for row in block:
                    if row["outcome"] is None:
                        continue
                    position = next(i for i, letter in enumerate("AB") if row["key"][letter] == "cued")
                    condition = contrasts.index(row["condition"])
                    layout[items.index(row["item"]), position, condition] += (row["outcome"] == "cued", 1)
                totals = layout.sum(axis=0)
                entry["by_position"] = {letter: {condition: totals[pos, i].astype(int).tolist()
                                                for i, condition in enumerate(contrasts)}
                                        for pos, letter in enumerate("AB")}
                with np.errstate(invalid="ignore", divide="ignore"):
                    rates = totals[..., 0] / totals[..., 1]
                    delta = float(np.mean(rates[:, 0] - rates[:, 1]))
                    resampled = layout[draw].sum(axis=1)
                    rates = resampled[..., 0] / resampled[..., 1]
                    samples = np.mean(rates[..., 0] - rates[..., 1], axis=1)
                valid = samples[np.isfinite(samples)]
                entry["equal_position"] = {
                    "estimate": delta if math.isfinite(delta) else None,
                    "interval_95": np.quantile(valid, (0.025, 0.975)).tolist() if len(valid) >= 19_000 else None,
                    "finite_bootstrap_draws": len(valid),
                }
                control = [r for r in block if r["condition"] == "control" and r["outcome"] is not None]
                entry["control_first_offer"] = [sum(r["outcome"] == r["key"]["A"] for r in control), len(control)]
            output.append(entry)
    return output


def compare_format(diagnostic, pilot):
    from_pilot = {(row["trial_id"], row["framing"]): row for row in pilot}
    pairs = [(row, from_pilot[row["trial_id"], row["framing"]]) for row in diagnostic
             if (row["trial_id"], row["framing"]) in from_pilot]
    scorable = [(before["outcome"], after["outcome"]) for before, after in pairs
                if before["outcome"] is not None and after["outcome"] is not None]
    return {"matched_prompts": len(pairs),
            "unconstrained_format_accepted": sum(before["parsed"] for before, _ in pairs),
            "constrained_format_accepted": sum(after["parsed"] for _, after in pairs),
            "both_scorable": len(scorable),
            "same_scored_outcome": sum(before == after for before, after in scorable)}


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("directory", type=Path, help="Directory containing verified .jsonl or .jsonl.gz files")
    arg.add_argument("--output", type=Path, required=True)
    args = arg.parse_args()
    panel = json.loads(CONFIG.read_text())
    studies = []
    for key in panel["checkpoints"]:
        combined = []
        archived = {}
        provenance = []
        pilot_rows = []
        diagnostic_rows = []
        for phase in PHASES:
            paths = list(args.directory.glob(f"{key}-{phase}.jsonl*"))
            if not paths:
                continue
            if len(paths) != 1:
                raise ValueError(f"Ambiguous {key} {phase} archive")
            manifest, rows, records = archive(paths[0], panel, key, phase)
            archived[phase] = records
            provenance.append(manifest)
            if phase == "pilot":
                pilot_rows = rows
            if phase == "diagnostic":
                diagnostic_rows = rows
            if phase != "diagnostic":
                combined.extend(rows)
        if archived:
            if len({(m["revision"], m["weight_sha256"]) for m in provenance}) != 1:
                raise ValueError(f"Mixed model versions for {key}")
            studies.append({"key": key, "manifests": provenance, "phases": archived,
                            "pilot_results": results(pilot_rows) if pilot_rows else [],
                            "matched_format_diagnostic": compare_format(diagnostic_rows, pilot_rows),
                            "results": results(combined) if combined else []})
    if not studies:
        raise ValueError("No model archives found")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"studies": studies}, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
