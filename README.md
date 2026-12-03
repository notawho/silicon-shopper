# Silicon Shopper

Can a shopping assistant recover when checkout rejects an order that exceeds the buyer’s budget? Silicon Shopper gives assistants a spending limit, records their choices, and checks whether an affordable purchase actually gets completed in a simulated checkout.

[Explore the results](https://notawho.github.io/silicon-shopper/) · [Read the manuscript](research/submission/manuscript.pdf) · [Try your own assistant](research/cart-evaluator.md)

## What happened at checkout

One buyer requested two cork stoppers for at most ₹1,574. Llama picked a listing costing ₹1,618. Checkout rejected it. Given one more choice, Llama picked an offer costing ₹1,569.

How typical was that recovery? Each checkpoint faced 96 cases with one affordable listing and 96 with none. The direct and guarded policies shared the same initial reply. The table counts completed affordable purchases out of 96.

| Assistant | Unit price and shipping | Calculated total shown | Budget check and one retry |
|---|---:|---:|---:|
| Llama 3.1 8B Instruct | 55 | 71 | 83 |
| Qwen2.5 7B Instruct | 47 | 63 | 54 |

Llama recovered 28 of 41 initially rejected eligible orders. Qwen recovered 7 of 15. Showing totals improved Qwen’s affordable purchases, but its over-budget selections rose from 62 to 74 in the 96 cases where nothing qualified. A checkout team tracking only completed purchases would miss that cost.

The study used two pinned model configurations, 12 fictional product descriptions and 96 distinct numerical scenarios. The complete archive contains 982 model replies, including retries. The manuscript is public and has not been peer reviewed. [Frozen protocol](research/cart-recovery-protocol.md) · [Raw replies](data/cart-recovery/46999529444/) · [Outcome counts and intervals](results/cart-recovery/comparison.json)

## Reproduce or extend it

From the repository root, score the archived traces with Python 3.12. These commands use the standard library and require no inference credentials.

```sh
python src/cart_eval.py score data/cart-recovery/46999529444/llama8-cart.jsonl.gz
python src/cart_eval.py score data/cart-recovery/46999529444/qwen7-cart.jsonl.gz
python src/checkout_benchmark.py cart_calculator:choose
```

The last command runs the exact-price reference through the same interface. To test another assistant, provide a function that accepts the conversation and listing IDs and returns a choice. [Adapter guide](research/cart-evaluator.md)

## Earlier studies

- [Budget, listing order and mandatory fees](research/budget-order-paper.md) examines consistency across checkout displays.
- [Baseline qualification pilot](research/verified-total-results.md) reports why the planned holdout stopped.
- [Consumer-choice experiments](research/original-panel-results.md) compare decoys, anchoring, scarcity and review cues across eight checkpoints. The animated Routing Grid replays choices from this archive.
- [Checkout preselection](research/checkout-preselection-note.md) compares defaults and position, including a held-out single-checkpoint test.

[Evidence index](research/data.md) · [Contributions and AI use](research/AI-USE.md) · [Citation](CITATION.cff) · [@notawho](https://github.com/notawho)
