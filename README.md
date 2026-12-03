# Silicon Shopper

Say you give an AI assistant ₹1,574 to buy two cork stoppers. It picks a listing for ₹1,618. Checkout blocks the order. Can it find the one that fits?

That’s the question behind Silicon Shopper. You can follow a recorded choice from the buyer’s instructions to the final order, or run the same checkout test on your own assistant.

[Explore the results](https://notawho.github.io/silicon-shopper/) · [Read the manuscript](research/submission/manuscript.pdf) · [Try your own assistant](research/cart-evaluator.md)

A follow-up tested whether the second chance alone helped. A generic retry recovered more orders for Llama, while Qwen recovered more with explicit budget feedback. [Paired results](research/neutral-retry-results.md) · [Interactive checkout preview](https://notawho.github.io/silicon-shopper/checkout-preview.html)

## What happened at checkout

The cork stoppers are a real example from the simulation. On its second try, Llama picked the ₹1,569 listing.

How often did that work? Each assistant saw 96 cases where it could buy something and 96 where it should walk away. The table shows how many affordable orders it completed. For the retry column, checkout started from exactly the same choice as in the first column.

| Assistant | Unit price and shipping | Calculated total shown | Budget check and one retry |
|---|---:|---:|---:|
| Llama 3.1 8B Instruct | 55 | 71 | 83 |
| Qwen2.5 7B Instruct | 47 | 63 | 54 |

Llama found an affordable alternative after 28 of its 41 rejected choices. Qwen did so after 7 of 15. Showing Qwen the total helped it buy more often when the buyer could afford something. But when everything was too expensive, it also chose an over-budget listing more often: 74 times instead of 62. Counting successful purchases alone would miss that.

The study used two pinned model configurations, 12 fictional product descriptions and 96 distinct numerical scenarios. The complete archive contains 982 model replies, including retries. The manuscript is public and has not been peer reviewed. [Frozen protocol](research/cart-recovery-protocol.md) · [Raw replies](data/cart-recovery/46999529444/) · [Outcome counts and intervals](results/cart-recovery/comparison.json)

## Run it yourself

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
