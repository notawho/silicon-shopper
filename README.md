# Silicon Shopper

**Can an AI shopping assistant follow the buyer’s brief when a store changes how it presents the same offers?**

Silicon Shopper is an open research project for people building and evaluating shopping agents. It pairs economically equivalent product listings, records what each model chooses, and checks the choice against a rule specified by the buyer.

[Explore the research terminal](https://notawho.github.io/silicon-shopper/) · [Read the working paper (PDF)](docs/research-paper.pdf) · [Inspect the paired outcomes](https://notawho.github.io/silicon-shopper/buyer-brief.html)

## What you can do

- **Replay a decision.** Follow eight checkpoints in the Routing Grid. Select a reply to read its exact prompt and answer. The routes and replay timing are illustrative.
- **Inspect a budget failure.** Compare the same case in both listing orders. Across 32 holdout products, Qwen2.5-0.5B selected the eligible offer on 196 of 512 prompts. None of its 256 matched pairs succeeded in both orders. [Paper and tables](research/budget-order-paper.md)
- **Try a checkout default.** Predict Falcon3-1B’s choice from two or five otherwise equivalent offers. [Frozen 40-product confirmation](research/default-position-confirm-results.md)

## Research collection

| Experiment | Coverage and evidence |
|---|---|
| Decoys, anchoring, stock warnings and review information | Historical 27B run plus an eight-checkpoint matched panel. The compact panel includes 960 cases per checkpoint and separate format diagnostics. [Cross-model results](research/original-panel-results.md) · [Historical audit](research/original-audit.md) |
| Budget and presentation order | 1,536 unique archived hard-budget replies across 36 products and five checkpoints. Two checkpoints cover the full 32-product holdout, and all five cover the smaller comparison screens. [Paired analysis](research/budget-order-paper.md) |
| Checkout preselection | Four-checkpoint exploratory study on 12 products, then a frozen single-checkpoint confirmation on 40 unseen products. [Working note](research/checkout-preselection-note.md) |
| Mandatory fees | 1,440 fresh replies from five checkpoints on 24 products. Mistral 7B and StableLM Zephyr 3B extend the project to ten checkpoint families across studies. [Execution record](data/fee-display/46930475228/) |

The project evaluates prompted choices on fictional listings. Each study documents its own model set, prompt format, and exclusions. [Data index](research/data.md) · [Model availability](research/inference-availability.md) · [AI contributions](research/AI-USE.md)

## Reproduce

From the repository root:

```sh
python -m pip install -r requirements.txt
python src/expanded_budget_pairs.py
python src/analyze_fee_panel.py data/fee-display/46930475228
python -m unittest discover -s tests -v
python -m http.server 8080 --directory docs
```

Open <http://localhost:8080> for the terminal. The analyses above read committed data and require no inference keys. [Toolkit](research/TOOLKIT.md) · [Source and deployment](research/DEMO.md) · [Citation](CITATION.cff)

[@notawho](https://github.com/notawho)
