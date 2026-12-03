"""Evaluate an importable checkout assistant offline or with its own backend."""
import argparse
from collections import Counter
import importlib
import json
from cart_eval import evaluate, fixtures

def benchmark(choose):
    counts=Counter()
    examples={}
    for case in fixtures():
        row=evaluate(case,choose)
        for policy,outcome in row["actions"].items():
            eligible=case["id"][1]
            group="affordable" if eligible else "none_affordable"
            counts[f"{policy}/{group}/{outcome}"]+=1
            if (eligible and outcome!="purchase") or (not eligible and outcome!="decline"):
                examples.setdefault(f"{policy}/{group}",row)
    return {"counts":counts,"first_failure":examples}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("adapter",help="Python module:function accepting messages and listing IDs")
    a=p.parse_args()
    module,name=a.adapter.split(":",1)
    print(json.dumps(benchmark(getattr(importlib.import_module(module),name)),indent=2))
