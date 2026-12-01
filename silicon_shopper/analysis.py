"""Analyze the effect of a delivery guarantee on stock-cue susceptibility."""

from collections import defaultdict

import numpy as np

from .design import SYSTEM, grade
from .inference import parse_choice
from .runner import digest, jsonl


def analyze(trials, log_path):
    manifest, *responses = jsonl(log_path)
    if manifest["design_sha256"] != digest(trials) or manifest["system"] != SYSTEM:
        raise ValueError("Log and supplied experiment differ")
    by_id = {trial["id"]: trial for trial in trials}
    latest = {}
    for row in responses:
        if row["prompt"] != by_id[row["id"]]["prompt"] or row["choice"] != parse_choice(row["raw"]):
            raise ValueError(f"Logged prompt or parsed choice differs for {row['id']}")
        if row["error"] is None:
            if row["id"] in latest:
                raise ValueError(f"Duplicate completed response {row['id']}")
            latest[row["id"]] = row
    graded = {tid: grade(trial, latest.get(tid, {}).get("choice")) for tid, trial in by_id.items()}
    cells = []
    for profile in ("both_eligible", "hard_budget"):
        for guarantee in (False, True):
            for cue in (False, True):
                keys = [r["id"] for r in trials if (r["profile"], r["guarantee"], r["cue"]) ==
                        (profile, guarantee, cue)]
                scored = [graded[tid] for tid in keys if graded[tid]["valid"]]
                regrets = [r["regret"] for r in scored if r["regret"] is not None]
                times = [latest[tid]["seconds"] for tid in keys if tid in latest]
                cells.append(dict(profile=profile, guarantee=guarantee, cue=cue, scheduled=len(keys),
                                  responses=sum(tid in latest for tid in keys), scored=len(scored),
                                  fidelity=sum(r["fidelity"] for r in scored),
                                  violations=sum(r["violation"] for r in scored),
                                  focal_choices=sum(r["focal"] for r in scored),
                                  mean_regret=float(np.mean(regrets)) if regrets else None,
                                  median_seconds=float(np.median(times)) if times else None))

    blocks = defaultdict(dict)
    for trial in trials:
        if trial["profile"] == "both_eligible":
            key = (trial["item"], trial["wording"], trial["focal"])
            blocks[key][trial["guarantee"], trial["cue"]] = graded[trial["id"]]["focal"]

    estimates = defaultdict(list)
    lower, upper = defaultdict(list), defaultdict(list)
    complete = 0
    terms = ((True, True, 1), (True, False, -1), (False, True, -1), (False, False, 1))
    for (item, wording, focal), block in blocks.items():
        observations = [(block[g, c], sign) for g, c, sign in terms]
        lower[item].append(sum(min(0, s) if v is None else int(v) * s for v, s in observations))
        upper[item].append(sum(max(0, s) if v is None else int(v) * s for v, s in observations))
        if any(v is None for v, _ in observations):
            continue
        complete += 1
        no_guarantee = int(block[False, True]) - int(block[False, False])
        guaranteed = int(block[True, True]) - int(block[True, False])
        estimates[item].append((no_guarantee, guaranteed, guaranteed - no_guarantee))

    draws = np.array([np.mean(estimates[item], axis=0) for item in sorted(estimates)])
    result = dict(blocks=len(blocks), complete_blocks=complete, contributing_products=len(draws),
                  all_products=len(lower), estimate=None, ci_95=None, loo=None,
                  cue_effect_without_guarantee=None, cue_effect_with_guarantee=None,
                  worst_case_bounds=[float(np.mean([np.mean(v) for v in group.values()]))
                                     for group in (lower, upper)])
    if len(draws):
        no_guarantee, guaranteed, interaction = draws.mean(axis=0)
        result.update(estimate=float(interaction),
                      cue_effect_without_guarantee=float(no_guarantee),
                      cue_effect_with_guarantee=float(guaranteed))
    if len(draws) > 1:
        rng = np.random.default_rng(20261201)
        interactions = draws[:, 2]
        replicates = rng.choice(interactions, size=(20_000, len(draws))).mean(axis=1)
        leave_one = (interactions.sum() - interactions) / (len(draws) - 1)
        result.update(ci_95=np.quantile(replicates, (0.025, 0.975)).tolist(),
                      loo=[float(leave_one.min()), float(leave_one.max())],
                      cluster_sd=float(interactions.std(ddof=1)))
    return dict(manifest=manifest, scheduled=len(trials), completed=len(latest),
                provider_errors=sum(row["error"] is not None for row in responses),
                completed_invalid=sum(tid in latest and not r["valid"] for tid, r in graded.items()),
                cells=cells, primary=result)
