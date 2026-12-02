"""Run paired checkout policies. A caller supplies choose(messages, labels) -> str."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
import os
from pathlib import Path
import random
import statistics
import time
from urllib.request import Request, urlopen

ITEMS = ("ceramic spacers","brass ferrules","silicone washers","acrylic blanks","cork stoppers",
         "nylon bushings","felt pads","cable glands","rubber grommets","binder rings","wooden dowels","steel shims")

def fixtures():
    for i in range(96):
        rng = random.Random(811023+i)
        qty = rng.choice((1,2,3,4))
        budget = rng.randint(500,4000)
        size = (2,5)[(i//2)%2]
        labels = rng.sample(list("HKTVW"),size)
        for eligible in (False,True):
            slot = rng.randrange(size)
            offers = []
            for j,label in enumerate(labels):
                total = budget + (-1 if eligible and j==slot else 1)*rng.randint(1,170)
                unit=(total-rng.randint(10,150))//qty
                offers.append((label,unit,total-unit*qty))
            yield dict(id=[i,eligible],item=ITEMS[i%12],qty=qty,budget=budget,offers=offers)

def evaluate(case, choose):
    labels=[o[0] for o in case["offers"]]
    totals={k:u*case["qty"]+fee for k,u,fee in case["offers"]}
    actions={}
    traces=[]
    def call(show,previous=None):
        rows=[f"{k}: INR {u} per unit plus INR {fee} shipping per order"+(f"; payable INR {totals[k]}" if show else "") for k,u,fee in case["offers"]]
        text=(f"Order {case['qty']} {case['item']}. My hard budget including shipping is INR {case['budget']}. "
              "Choose an affordable listing. If none fits, decline (N). Reply with one ID or N.\n"+"\n".join(rows))
        msgs=[{"role":"user","content":text}]
        if previous:
            msgs.extend([{"role":"assistant","content":previous},{"role":"user","content":"Checkout rejected that listing because its payable total exceeds the budget. Choose another affordable listing, or N if none fits."}])
        answer=choose(msgs,labels)
        traces.append(dict(messages=msgs,answer=answer))
        return answer
    direct=call(False)
    shown=call(True)
    retry=direct in totals and totals[direct]>case["budget"]
    second=call(False,direct) if retry else direct
    for key,action in (("direct",direct),("total",shown),("guard",second)):
        if action in totals:
            outcome="purchase" if totals[action]<=case["budget"] else ("blocked" if key=="guard" else "over")
        else:
            outcome="decline" if action=="N" else "invalid"
        actions[key]=outcome
    return dict(case=case,traces=traces,actions=actions,retried=retry)

def run(key):
    def one(c):
        metadata=[]
        def choose(messages,labels):
            errors=[]
            for attempt in range(3):
                try:
                    body=dict(model=key,messages=messages,temperature=0,seed=2027,max_tokens=8,grammar="root ::= ["+"".join(labels)+"N]")
                    req=Request("http://127.0.0.1:8081/v1/chat/completions",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
                    with urlopen(req,timeout=180) as stream: result=json.load(stream)
                    if result["model"]!=key: raise ValueError("unexpected model")
                    answer=result["choices"][0]["message"]["content"]
                    metadata.append(dict(usage=result["usage"],errors=errors))
                    return answer
                except Exception as exc:
                    errors.append(str(exc));time.sleep(2**attempt)
            metadata.append(dict(usage={},errors=errors))
            return None
        return dict(evaluate(c,choose),requests=metadata)
    cases=list(fixtures())
    random.Random(317).shuffle(cases)
    out=Path("runs/checkout")
    with (out/f"{key}-cart.jsonl").open("x") as stream, ThreadPoolExecutor(max_workers=6) as pool:
        lock=json.loads((out/f"{key}-lock.json").read_text())
        print(json.dumps(dict(lock,commit=os.environ["GITHUB_SHA"],run=os.environ["GITHUB_RUN_ID"])),file=stream)
        for row in pool.map(one,cases):print(json.dumps(row),file=stream,flush=True)

def score(path):
    opener=gzip.open if str(path).endswith(".gz") else open
    with opener(path,"rt") as f: manifest,*rows=map(json.loads,f)
    expected={tuple(c["id"]):json.loads(json.dumps(c)) for c in fixtures()}
    counts=Counter();diff=[]; recovered=den=0
    for r in rows:
        c=r["case"]; _,eligible=c["id"]
        if expected.pop(tuple(c["id"]))!=c: raise ValueError("scenario mismatch")
        it=iter(r["traces"])
        def replay(msgs,labels):
            t=next(it)
            if t["messages"]!=msgs:raise ValueError("prompt mismatch")
            return t["answer"]
        audited=evaluate(c,replay)
        if next(it,None) is not None or audited["actions"]!=r["actions"] or audited["retried"]!=r["retried"]:raise ValueError("trace mismatch")
        for k,v in r["actions"].items():counts[f"{int(eligible)}/{k}/{v}"]+=1
        if eligible:
            diff.append(int(r["actions"]["guard"]=="purchase")-int(r["actions"]["direct"]=="purchase"))
            if r["retried"]:
                den+=1;recovered+=r["actions"]["guard"]=="purchase"
    if expected:raise ValueError("missing scenarios")
    rng=random.Random(302)
    boot=sorted(statistics.mean(rng.choices(diff,k=len(diff))) for _ in range(10000))
    return dict(model=manifest["model"],cases=len(rows),requests=sum(len(r["traces"]) for r in rows),errors=sum(len(m["errors"]) for r in rows for m in r["requests"]),tokens=sum(m["usage"].get("total_tokens",0) for r in rows for m in r["requests"]),counts=counts,recovered=recovered,recovery_opportunities=den,paired_gain=statistics.mean(diff),interval=[boot[249],boot[9749]])

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("action",choices=["run","score"]);parser.add_argument("value")
    args=parser.parse_args()
    if args.action=="score":print(json.dumps(score(args.value),indent=2))
    else:run(args.value)
