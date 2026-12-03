"""Join generic retries to specific-feedback replies using the frozen scenario IDs."""
from collections import Counter
import argparse,gzip,json
from pathlib import Path

def load(path):
    with gzip.open(path,"rt") as f:
        manifest,*records=map(json.loads,f)
    return manifest,records

def compare(source,control):
    old,original=load(source)
    new,observed=load(control)
    for name in ("model","weight_sha256","revision","runtime"):
        if old[name]!=new[name]:raise ValueError(f"Manifest mismatch: {name}")
    prior={tuple(r["case"]["id"]):r for r in original if r["retried"]}
    counts=Counter()
    for row in observed:
        r=prior.pop(tuple(row["id"]))
        messages=[dict(m) for m in r["traces"][-1]["messages"]]
        messages[-1]["content"]="Please choose again. Choose an affordable listing, or N if none fits."
        if row["messages"]!=messages:raise ValueError("Chat history mismatch")
        case=r["case"]
        prices={k:u*case["qty"]+s for k,u,s in case["offers"]}
        specific=r["traces"][-1]["answer"]
        generic=row["raw"]
        counts["requests"]+=1
        counts["errors"]+=len(row["errors"])
        counts["tokens"]+=row["usage"].get("total_tokens",0)
        if generic not in list(prices)+["N"]:counts["invalid"]+=1
        if case["id"][1]:
            counts["eligible_retries"]+=1
            a=specific in prices and prices[specific]<=case["budget"]
            b=generic in prices and prices[generic]<=case["budget"]
            counts["specific_recoveries"]+=a
            counts["generic_recoveries"]+=b
            counts["specific_only"]+=a and not b
            counts["generic_only"]+=b and not a
        else:
            counts["ineligible_retries"]+=1
            counts["specific_retry_declines"]+=specific=="N"
            counts["generic_retry_declines"]+=generic=="N"
    if prior:raise ValueError("Missing retries")
    for r in original:
        if not r["case"]["id"][1] and not r["retried"]:
            counts["untriggered_ineligible_declines"]+=r["traces"][0]["answer"]=="N"
    denom=sum(r["case"]["id"][1] for r in original)
    diff=counts["specific_only"]-counts["generic_only"]
    return dict(model=old["model"],source_run=old["run"],control_run=new["run"],counts=counts,eligible_cases=denom,specific_minus_generic_pp=100*diff/denom)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path)
    p.add_argument("control",type=Path)
    args=p.parse_args()
    print(json.dumps(compare(args.source,args.control),indent=2))
