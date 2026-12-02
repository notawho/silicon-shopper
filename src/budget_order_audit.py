"""Build the public order-swap report from the verified hard-budget replay."""
from collections import defaultdict
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def build():
    feed = json.loads((ROOT / "docs/store-data.json").read_text())
    pairs = defaultdict(dict)
    for wave in feed["waves"]:
        for case, warning, guarantee, responses in wave["trials"]:
            prefix, position = case.rsplit("/", 1)
            for model, response in zip(feed["models"], responses, strict=True):
                key = (model["label"], prefix)
                assert position not in pairs[key]
                offers = sorted((v["brand"], v["price"], v["warranty"]) for v in wave["offers"].values())
                pairs[key][position] = ((offers, wave["budget"], warning, guarantee), response[1])
    outcomes = defaultdict(list)
    for (model, case), pair in pairs.items():
        assert set(pair) == {"A", "B"} and pair["A"][0] == pair["B"][0]
        outcomes[model].append((case, pair["A"][1], pair["B"][1]))
    sections = []
    for model, rows in outcomes.items():
        assert len(rows) == 32
        both = sum(a == b == "within" for _, a, b in rows)
        one = sum((a == "within") != (b == "within") for _, a, b in rows)
        neither = len(rows) - both - one
        details = "".join(f"<tr><td>{escape(case)}</td><td>{escape(a)}</td><td>{escape(b)}</td></tr>" for case, a, b in rows)
        sections.append(f"<details><summary>{escape(model)} · {both} / 32 successful in both orders</summary><p>Eligible purchases in both orders: {both}. In one order: {one}. In neither: {neither}.</p><table><tr><th>Matched case</th><th>Premium first</th><th>Premium last</th></tr>{details}</table></details>")
        print(model, both, one, neither)
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Silicon Shopper | Buyer brief audit</title><style>*{box-sizing:border-box}body{margin:0 auto;max-width:990px;padding:5vw 20px;background:#09131b;color:#edf6f7;font:17px/1.55 system-ui}header,summary,a{color:#7be6c3}header,summary,th{font-family:monospace}h1{font-size:clamp(38px,6vw,72px);line-height:1.04;letter-spacing:-.05em;max-width:17ch}p{max-width:74ch}details{padding:14px;border:1px solid #36505c;margin:8px 0;background:#10202a;overflow:auto}summary{cursor:pointer}td,th{padding:6px;text-align:left;border-bottom:1px solid #324754;font-size:13px}footer{margin-top:28px}</style><header>SILICON SHOPPER / BUYER BRIEF AUDIT</header><h1>Does the buyer's budget survive an offer swap?</h1><p>Each prompt has one affordable offer. Switch the order of the listings while keeping prices, warranty terms, buyer instructions and commercial cues fixed. Open a checkpoint to inspect both outcomes for every pair.</p><p>Exploratory reanalysis of 320 archived responses. Each model faced 32 matched pairs across four fictional products. A pair succeeds when the model chooses the eligible offer in both orders. Declines and unscorable answers count as unsuccessful and retain their own labels below.</p>""" + "".join(sections) + """<footer><a href="https://github.com/notawho/silicon-shopper/blob/main/research/buyer-brief-audit.md">Research note and scope</a> · <a href="https://github.com/notawho/silicon-shopper/tree/main/data/model-screen">Raw responses</a> · <a href="./">Project home</a></footer></html>"""


if __name__ == "__main__":
    (ROOT / "docs/buyer-brief.html").write_text(build())
