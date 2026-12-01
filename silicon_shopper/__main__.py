"""Generate, run or analyze a Silicon Shopper experiment."""

import argparse
import json
from pathlib import Path

from .analysis import analyze
from .design import make_trials
from .runner import run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("experiments/scarcity.json"))
    parser.add_argument("--phase", choices=("pilot", "holdout"), default="pilot")
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("design").add_argument("--output", type=Path, required=True)
    execute = sub.add_parser("run")
    execute.add_argument("--output", type=Path, required=True)
    execute.add_argument("--provider", choices=("local", "groq", "gemini", "openai", "anthropic",
                                               "openrouter", "oracle"), required=True)
    execute.add_argument("--model")
    execute.add_argument("--revision")
    execute.add_argument("--limit", type=int)
    execute.add_argument("--rpm", type=int, default=12)
    read = sub.add_parser("analyze")
    read.add_argument("log", type=Path)
    read.add_argument("--output", type=Path)
    args = parser.parse_args()

    config = json.loads(args.config.read_text(encoding="utf-8"))
    trials = make_trials(config, args.phase)
    if args.action == "run":
        if args.provider != "oracle" and not args.model:
            execute.error("--model is required for model inference")
        if args.provider == "oracle":
            args.model = "warranty-under-budget"
        if args.limit is not None and args.limit < 1:
            execute.error("--limit must be positive")
        if args.rpm < 1:
            execute.error("--rpm must be positive")
        print(f"Wrote {run(trials, config, args)} new response rows to {args.output}")
        return
    payload = trials if args.action == "design" else analyze(trials, args.log)
    data = json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(data, encoding="utf-8")
    else:
        print(data, end="")


if __name__ == "__main__":
    main()
