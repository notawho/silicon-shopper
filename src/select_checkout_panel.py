"""Apply the prospective baseline gate and development-based precision rule."""
import argparse
import json
from pathlib import Path
import random
import statistics

def select(directory):
    reports = [json.loads((directory / f"{key}-report.json").read_text())
               for key in ("qwen7","llama8","mistral")]
    for r in reports:
        if r["manifest"]["stage"] != "pilot" or r["rows"] != 200:
            raise ValueError("All three complete development panels are required")
    passed = [r for r in reports if min(r["baseline"].get(k,0) for k in ("buy","decline")) >= 16]
    locks = {r["manifest"]["key"]: json.loads((directory / (r["manifest"]["key"]+"-lock.json")).read_text()) for r in passed}
    widths={}
    n=0
    met=False
    for size in (20,30,40,50,60) if passed else ():
        width={}
        for r in passed:
            rng=random.Random(2027)
            samples=sorted(statistics.mean(rng.choices(r["product_deltas"],k=size)) for _ in range(5000))
            width[r["manifest"]["key"]]=(samples[4874]-samples[124])/2
        widths[size]=width
        n=size
        if max(width.values())<=.10 and (size>=30 or all(len(set(r["product_deltas"]))>1 for r in passed)):
            met=True
            break
    return {"pilot_run":reports[0]["manifest"]["run"],"baseline":{r["manifest"]["key"]:r["baseline"] for r in reports},
            "products":n,"precision_target_met":met,"simulated_half_widths":widths,"locks":locks}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("directory",type=Path)
    print(json.dumps(select(p.parse_args().directory),indent=2))
