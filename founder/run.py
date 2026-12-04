"""Run a position-swapped launch rehearsal against a local OpenAI-compatible chat server."""
import argparse
import json
from pathlib import Path
import time
from urllib.request import Request, urlopen

def run(brief,key,lock,endpoint,run_id,commit,out):
    records=[]
    def ask(messages,alphabet):
        errors=[]
        for attempt in range(3):
            try:
                payload=dict(model=key,messages=messages,temperature=0,seed=2027,
                             max_tokens=8 if alphabet else 100)
                if alphabet:
                    payload["grammar"]="root ::= ["+alphabet+"]"
                request=Request(endpoint,data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"})
                with urlopen(request,timeout=180) as stream: response=json.load(stream)
                if response["model"]!=key: raise ValueError("unexpected model alias")
                reply=response["choices"][0]["message"]["content"].strip()
                if not reply or alphabet and reply not in list(alphabet): raise ValueError("invalid response")
                return dict(messages=messages,reply=reply,usage=response.get("usage",{}),errors=errors)
            except Exception as exc:
                errors.append(str(exc))
                time.sleep(2**attempt)
        raise RuntimeError(errors)
    context="\n".join(brief[k] for k in ("product","audience","moment","alternative","decision","metric"))
    for order in ("AB","BA"):
        prompt=(context+f"\nOption X: {brief[order[0]]}\nOption Y: {brief[order[1]]}\n"
                "Forecast the relative activation rate. Reply X or Y for the option you expect to lead, or U if the evidence is insufficient. There are no user results.")
        messages=[dict(role="user",content=prompt)]
        forecast=ask(messages,"XYU")
        answer=forecast["reply"]
        critic=ask(messages+[dict(role="assistant",content=answer),
                            dict(role="user",content="Name one concrete reason this forecast could be wrong for this audience and one observable action that would distinguish the explanations. Use at most 45 words. No invented numbers, quotations or research results.")],None)
        records.append(dict(order=order,choice={"X":order[0],"Y":order[1],"U":"uncertain"}[answer],
                            forecast=forecast,challenge=critic))
    out.write_text(json.dumps(dict(lock=lock,brief=brief,run=run_id,commit=commit,records=records),indent=2)+"\n")

if __name__=="__main__":
    import os
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("brief",type=Path)
    p.add_argument("out",type=Path)
    args=p.parse_args()
    key=os.environ["CHECKPOINT"]
    lock=json.loads(Path(f"runs/checkout/{key}-lock.json").read_text())
    run(json.loads(args.brief.read_text()),key,lock,"http://127.0.0.1:8081/v1/chat/completions",
        os.environ["GITHUB_RUN_ID"],os.environ["GITHUB_SHA"],args.out)
