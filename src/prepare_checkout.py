"""Resolve pilot weights once and enforce frozen locks for repeat or holdout runs."""
import json
from pathlib import Path
import sys
import checkout_followup as design
import run_original_panel as runner

key = sys.argv[1]
out = Path("runs/checkout")
out.mkdir(parents=True, exist_ok=True)
model, repo = design.MODELS[key]
config = {"runtime":"llama.cpp b12754","checkpoints":{key:[model,repo,"q4_k_m"]}}
runner.CONFIG = out / "weight-source.json"
runner.CONFIG.write_text(json.dumps(config))
lock = out / f"{key}-lock.json"
if sys.argv[2]=="holdout" or key=="mistral":
    source = "experiments/checkout-holdout.json" if sys.argv[2]=="holdout" else "experiments/fee-weight-locks.json"
    data=json.loads(Path(source).read_text())
    lock.write_text(json.dumps(data["locks"][key] if sys.argv[2]=="holdout" else data[key]))
runner.lock_weights(key,Path(sys.argv[3]),lock)
