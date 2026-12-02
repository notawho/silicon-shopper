"""Reconstruct hard-budget order pairs in the original holdout and fresh screen."""
from collections import Counter, defaultdict

from export_model_results import LABELS, ROOT, grade, jsonl, make_trials, read_config, score, screen_config


def main():
    original = read_config("scarcity.json")
    full = make_trials(original, "holdout")
    for cohort in ("full", "matched", "fresh"):
        if cohort == "fresh":
            trials = make_trials(read_config("fresh-products.json"), "holdout")
        elif cohort == "matched":
            trials = make_trials(screen_config(original), "holdout")
        else:
            trials = full
        for key, name in LABELS.items():
            reused = key in ("qwen", "smollm") and cohort != "fresh"
            if cohort == "full" and not reused:
                continue
            path = (ROOT / "data/stock-cue" / f"holdout-{key}.jsonl.gz" if reused else
                    ROOT / "data/model-screen" / f"{cohort}-{key}.jsonl.gz")
            score(trials, full if cohort == "matched" else None, path)
            _, *records = jsonl(path)
            by_id = {r["id"]: r for r in records if r["error"] is None}
            pairs = defaultdict(dict)
            for t in trials:
                if t["profile"] != "hard_budget":
                    continue
                prefix, pos = t["id"].rsplit("/", 1)
                choice = by_id[t["id"]]["choice"]
                flags = grade(t, choice)
                pairs[prefix][pos] = flags["valid"] and choice != "N" and not flags["violation"]
            assert all(set(x) == {"A", "B"} for x in pairs.values())
            counts = Counter(sum(x.values()) for x in pairs.values())
            print(cohort, name, len(pairs), counts[2], counts[1], counts[0], sep=" | ")


if __name__ == "__main__":
    main()
