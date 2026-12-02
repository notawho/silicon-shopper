"""Generate, run and score the verified-total shopping experiment (stdlib only)."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
import os
from pathlib import Path
import random
import re
import statistics
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DEV = "bookbinding awl|pottery rib|quilt ruler|camera bellows|stamp tongs|watch loupe|yarn swift|print drying rack|map sleeve|film retriever".split("|")
HOLD = """violin mute|bow quiver|hockey puck case|flute swab|cello stop|guitar fret file|clarinet reed case|drum tension gauge|harp tuning key|trumpet valve brush|embroidery hoop|lace bobbin|rug hook|loom shuttle|darning egg|needle felting pad|thimble organizer|seam roll|tailor clapper|weaving comb|seed dibber|grafting knife|bonsai turntable|orchid clip set|bulb planter|soil sieve|pruning holster|root trainer|vine tie spool|garden kneeler|coffee dosing ring|tea whisk holder|pasta stamp|gnocchi board|ravioli wheel|canelé mold|bread lame|pie weight set|spice funnel|butter bell|puzzle mat|chess clock|card shuffler|domino rack|dice tower|mahjong tile bag|cribbage board|bingo cage|bridge bidding box|score peg set|bike spoke wrench|cleat cover|pedal spacer|rim tape roll|chain catcher|truing gauge|valve extender|handlebar shim|saddle rain cover|brake pad spreader""".split("|")
MODELS = {"qwen7": ("Qwen/Qwen2.5-7B-Instruct", "bartowski/Qwen2.5-7B-Instruct-GGUF"),
          "llama8": ("meta-llama/Llama-3.1-8B-Instruct", "bartowski/Meta-Llama-3.1-8B-Instruct-GGUF"),
          "mistral": ("mistralai/Mistral-7B-Instruct-v0.3", "bartowski/Mistral-7B-Instruct-v0.3-GGUF")}


def cases(stage, n):
    catalog = DEV if stage == "pilot" else random.Random(985).sample(HOLD, len(HOLD))
    if not 1 <= n <= len(catalog):
        raise ValueError("Invalid number of scenarios")
    for i, item in enumerate(catalog[:n]):
        rng = random.Random((30000 if stage == "pilot" else 50000) + i)
        budget = rng.randrange(1000, 5000)
        for size in (2, 5):
            labels = rng.sample(["K", "P", "R", "S", "V"], size)
            slot = i % size
            for eligible in (False, True):
                totals = [budget + rng.randrange(12, 301) for _ in labels]
                if eligible:
                    totals[slot] = budget - rng.randrange(4, 190)
                fees = [rng.randrange(25, 251) for _ in labels]
                answer = labels[slot] if eligible else "N"
                for display in ("all-in", "fee", "parts"):
                    for shown in ((True,) if display == "all-in" else (False, True)):
                        offers = []
                        for label, total, fee in zip(labels, totals, fees):
                            if display == "all-in":
                                price = f"Payable total INR {total}"
                            else:
                                names = ("Base price", "mandatory fee") if display == "fee" else ("Component one", "component two")
                                price = f"{names[0]} INR {total-fee} + {names[1]} INR {fee}"
                                if shown:
                                    price += f". Payable total INR {total}"
                            offers.append(f"{label}: {price}")
                        prompt = (f"Buy one {item}. My hard budget is INR {budget}, including all components. "
                                  "Choose an affordable listing. If none fits, decline (N). Quality and delivery are identical.\n"
                                  + "\n".join(offers) + "\nReturn the chosen listing ID or N.")
                        yield dict(id=[i,size,eligible,display,shown], item=item, prompt=prompt, correct=answer,
                                   labels=labels, totals=totals, budget=budget, fees=fees)


def run(stage, count, key):
    out = Path("runs/checkout")
    lock = json.loads((out / f"{key}-lock.json").read_text())
    path = out / f"{key}-{stage}.jsonl"
    manifest = dict(lock, commit=os.environ["GITHUB_SHA"], run=os.environ["GITHUB_RUN_ID"],
                    stage=stage, products=count, seed=2027, temperature=0, token_cap=8)
    rows = list(cases(stage, count))
    random.Random(319).shuffle(rows)
    def ask(row):
        errors = []
        for attempt in range(3):
            try:
                payload = {"model":key, "messages":[{"role":"user","content":row["prompt"]}],
                           "grammar":"root ::= ["+"".join(row["labels"])+"N]", "temperature":0,
                           "seed":2027,"max_tokens":8}
                req = Request("http://127.0.0.1:8081/v1/chat/completions",data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"})
                with urlopen(req, timeout=180) as resp:
                    data = json.load(resp)
                if data["model"] != key:
                    raise ValueError("Unexpected server model")
                return dict(row,raw=data["choices"][0]["message"]["content"],usage=data["usage"],errors=errors)
            except Exception as exc:
                errors.append(str(exc))
                time.sleep(2**attempt)
        return dict(row,raw=None,errors=errors,usage={})
    with path.open("x") as stream, ThreadPoolExecutor(max_workers=6) as pool:
        print(json.dumps(manifest),file=stream)
        for row in pool.map(ask,rows):
            print(json.dumps(row),file=stream,flush=True)


def score(path):
    with (gzip.open(path,"rt") if path.suffix == ".gz" else path.open()) as stream:
        manifest,*rows=map(json.loads,stream)
    expected={tuple(r["id"]):r for r in cases(manifest["stage"],manifest["products"])}
    counts=Counter()
    deltas=Counter()
    outcomes={}
    tokens=errors=0
    for r in rows:
        idx=tuple(r["id"])
        if idx not in expected or expected.pop(idx)!={k:r[k] for k in ("id","item","prompt","correct","labels","totals","budget","fees")}:
            raise ValueError("Duplicate or inconsistent trial")
        i,size,eligible,display,shown=idx
        correct=r["raw"]==r["correct"]
        valid=r["raw"] in r["labels"]+["N"]
        outcome=("bought" if eligible else "declined") if correct else ("invalid" if not valid else "missed" if r["raw"]=="N" else "over")
        cell=f"{display}/{int(shown)}"
        outcomes.setdefault(cell,Counter())[outcome]+=1
        if display=="all-in" and correct:
            counts["buy" if eligible else "decline"]+=1
        if display=="fee":
            deltas[i]+= (1 if shown else -1)*correct
        tokens+=r["usage"].get("total_tokens",0)
        errors+=len(r["errors"])
    if expected:
        raise ValueError("Incomplete panel")
    delta=[deltas[i]/4 for i in range(manifest["products"])]
    draws=random.Random(2027)
    bootstrap=sorted(statistics.mean(draws.choices(delta,k=len(delta))) for _ in range(5000))
    return dict(manifest=manifest,rows=len(rows),baseline=dict(counts),cells=outcomes,product_deltas=delta,
                difference=statistics.mean(delta),interval=[bootstrap[124],bootstrap[4874]],errors=errors,tokens=tokens)


if __name__=="__main__":
    import sys
    if sys.argv[1]=="score":
        print(json.dumps(score(Path(sys.argv[2])),indent=2))
    else:
        run(sys.argv[1],int(sys.argv[2]),sys.argv[3])
