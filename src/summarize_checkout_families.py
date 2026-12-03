"""Replay archived checkout decisions and print a per-checkpoint CSV."""
import argparse
import csv
import gzip
import json
from pathlib import Path
import sys

from analyze_neutral_retry import compare
from cart_eval import score


def summarize(key, cart_dir, retry_dir, lock):
    cart = cart_dir / f"{key}-cart.jsonl.gz"
    retry = retry_dir / f"{key}-neutral.jsonl.gz"
    report = score(cart)
    messages = compare(cart, retry)
    with gzip.open(cart, "rt") as stream:
        manifest = json.loads(next(stream))
        if any(manifest[field] != value for field, value in lock.items()):
            raise ValueError(f"Unexpected checkout weight identity for {key}")
        for line in stream:
            row = json.loads(line)
            if len(row["requests"]) != len(row["traces"]):
                raise ValueError("Missing request records")
            choices = {offer[0] for offer in row["case"]["offers"]} | {"N"}
            if any(t["answer"] not in choices for t in row["traces"]):
                raise ValueError("Missing or invalid choice")
    counts = report["counts"]
    paired = messages["counts"]
    if paired.get("invalid", 0) or paired.get("specific_recoveries", 0) != report["recovered"]:
        raise ValueError("Inconsistent retry records")
    direct = counts.get("1/direct/purchase", 0)
    return dict(
        model=report["model"], cases=report["cases"], direct=direct,
        totals=counts.get("1/total/purchase", 0),
        specific=counts.get("1/guard/purchase", 0),
        generic=direct + paired.get("generic_recoveries", 0),
        eligible_retries=report["recovery_opportunities"],
        specific_only=paired.get("specific_only", 0),
        generic_only=paired.get("generic_only", 0),
        eligible_initial_declines=counts.get("1/direct/decline", 0),
        ineligible_initial_over=counts.get("0/direct/over", 0),
        ineligible_initial_declines=counts.get("0/direct/decline", 0),
        ineligible_specific_blocks=counts.get("0/guard/blocked", 0),
        ineligible_generic_blocks=paired.get("ineligible_retries", 0) - paired.get("generic_retry_declines", 0),
        replies=report["requests"] + paired.get("requests", 0),
        request_errors=report["errors"] + paired.get("errors", 0),
        tokens=report["tokens"] + paired.get("tokens", 0),
        cart_run=messages["source_run"], retry_run=messages["control_run"],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("extension", type=Path, help="Archived checkout-families run directory")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    locks = json.loads((root / "experiments/checkout-family-locks.json").read_text())
    original = root / "data/cart-recovery/46999529444"
    historical = root / "data/neutral-retry/47083004532"
    rows = []
    for key in ("llama8", "qwen7"):
        lock = json.loads((original / f"{key}-lock.json").read_text())
        rows.append(summarize(key, original, historical, lock))
    for key, lock in locks.items():
        row = summarize(key, args.extension, args.extension, lock)
        if row["cart_run"] != row["retry_run"]:
            raise ValueError("The extension requires contemporaneous retry arms")
        rows.append(row)
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
