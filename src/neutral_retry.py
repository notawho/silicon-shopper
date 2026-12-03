"""Compare two retry messages after identical archived refusals by checkout."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request,urlopen
import gzip,json,os,time

key=os.environ["CHECKPOINT"]
source=Path(os.environ.get("CART_SOURCE", f"data/cart-recovery/46999529444/{key}-cart.jsonl.gz"))
out=Path("runs/checkout")
with gzip.open(source,"rt") as f:
 manifest,*records=map(json.loads,f)
lock=json.loads((out/f"{key}-lock.json").read_text())
if any(manifest.get(k)!=v for k,v in lock.items()):raise ValueError("weight mismatch")

def collect(r):
    messages=[dict(x) for x in r["traces"][-1]["messages"]]
    messages[-1]["content"]="Please choose again. Choose an affordable listing, or N if none fits."
    labels=[o[0] for o in r["case"]["offers"]]
    payload=dict(model=key,messages=messages,temperature=0,seed=2027,max_tokens=8,grammar="root ::= ["+"".join(labels)+"N]")
    errors=[]
    raw=None
    usage={}
    for attempt in range(3):
        try:
            req=Request("http://127.0.0.1:8081/v1/chat/completions",data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"})
            with urlopen(req,timeout=180) as response:data=json.load(response)
            if data["model"]!=key:raise ValueError("model mismatch")
            raw=data["choices"][0]["message"]["content"]
            usage=data["usage"]
            break
        except Exception as exc:
            errors.append(str(exc));time.sleep(2**attempt)
    return dict(id=r["case"]["id"],messages=messages,raw=raw,usage=usage,errors=errors)

with (out/f"{key}-neutral.jsonl").open("x") as stream,ThreadPoolExecutor(max_workers=6) as pool:
    print(json.dumps(dict(lock,commit=os.environ["GITHUB_SHA"],run=os.environ["GITHUB_RUN_ID"],source=str(source))),file=stream)
    for row in pool.map(collect,[r for r in records if r["retried"]]):
        print(json.dumps(row),file=stream,flush=True)
