# Silicon Shopper

**Would you let a shopping assistant spend ₹1,500 on your behalf?** An assistant can respect your limit by refusing everything. A useful buyer also buys when an offer meets your brief. Silicon Shopper tests both obligations and lets you inspect the exact prompt and reply behind a recorded decision.

[Open the interactive terminal](https://notawho.github.io/silicon-shopper/) · [Read the working paper (PDF)](docs/research-paper.pdf) · [Inspect the raw fee experiment](data/fee-display/46930475228/)


## Can a rejected order still succeed?

On 96 cases with an affordable listing, Llama completed 55 purchases directly, 71 with calculated totals and 83 with a budget guard and one retry. For Qwen the counts were 47, 63 and 54. All purchases were simulated. [Read the intervention manuscript](research/submission/manuscript.pdf) · [Try the evaluator](research/cart-evaluator.md) · [Inspect the decisions](data/cart-recovery/46999529444/)

## One experiment in a minute

Each buyer saw two fictional offers. Half the cases contained one affordable offer. In the other half, both exceeded the budget. We kept the payable prices fixed and changed how they appeared. The table shows Mistral-7B-Instruct-v0.3's correct decisions on the same 96 cases.

| Checkout display | Correct decisions |
| --- | ---: |
| Payable total | 48 / 96 |
| Base price and mandatory fee | 24 / 96 |
| Base price, mandatory fee and payable total | 44 / 96 |

With the fee shown separately, Mistral selected an over-budget offer 72 times. Falcon3-1B and Qwen2.5-0.5B declined all 96 cases each, missing 48 affordable purchases. A single accuracy number hides this difference. The study used 24 product templates, one fixed fee and constrained letter replies. [All five checkpoints and failure counts](results/fee-display/comparison.json)

## Explore the evidence

| Question | What to open |
| --- | --- |
| What did the model actually see and say? | Open the [Routing Grid](https://notawho.github.io/silicon-shopper/), select a checkpoint and inspect a recorded scarcity or review trial. The movement is a replay. |
| Does the buyer choose the affordable offer in both listing orders? | Browse [paired decisions](https://notawho.github.io/silicon-shopper/buyer-brief.html) on four fresh products. The [paper](research/budget-order-paper.md) also reports the larger, two-checkpoint holdout. |
| How do decoys, anchors, stock warnings and reviews change choices? | The [original panel](research/original-panel-results.md) covers eight checkpoints on the same 960 scheduled cases each, plus separate format checks. |
| Does a preselected offer change the choice? | Read the [checkout study](research/checkout-preselection-note.md), including a single-checkpoint confirmation on 40 unseen products. |

The budget paper covers 1,536 unique archived order-study replies and 1,440 new fee-study replies. These are separate experiments with different model panels. The working paper is public and exploratory. The observations are text choices on synthetic listings.

A subsequent [verified-total pilot](research/verified-total-results.md) tested two- and five-offer checkouts. None of three checkpoints met the preset purchase and refusal thresholds on all-in prices. The independent holdout stayed unused.

## Reproduce the paper

Use Python 3.12 from the repository root. These commands score committed responses offline after installing dependencies. They require no inference key.

```sh
python -m pip install -r requirements.txt
python src/expanded_budget_pairs.py
python src/analyze_fee_panel.py data/fee-display/46930475228
python -m unittest discover -s tests -v
```

To explore locally, run `python -m http.server 8080 --directory docs` and open <http://localhost:8080>. Each experiment's logs carry its own model and inference settings. [Evidence index](research/data.md) · [Demo guide](research/DEMO.md) · [AI contributions](research/AI-USE.md) · [Software citation](CITATION.cff)

Maintained by [@notawho](https://github.com/notawho).
