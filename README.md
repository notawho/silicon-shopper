# Silicon Shopper

Say you give an AI assistant ₹1,574 to buy two cork stoppers. It picks a listing for ₹1,618. Checkout blocks the order. Can it find the one that fits?

That’s the question behind Silicon Shopper. You can follow a recorded choice from the buyer’s instructions to the final order, or run the same checkout test on your own assistant.

[Explore the results](https://notawho.github.io/silicon-shopper/checkout-preview.html) · [Read the Zenodo preprint](https://doi.org/10.5281/zenodo.24799655) · [Try your own assistant](research/cart-evaluator.md)

## What happened at checkout

Eight open-weight checkpoints faced the same 96 orders with an affordable listing and 96 with none. The six added checkpoints generated 3,338 replies, bringing the checkout archive to 4,534. Each retry starts from the model’s own first choice. Each cell counts completed purchases out of the 96 eligible orders.

| Checkpoint | Direct | Show total | Budget feedback | Generic retry |
|---|---:|---:|---:|---:|
| Llama 3.1 8B | 55 | 71 | 83 | 91 |
| Qwen2.5 7B | 47 | 63 | 54 | 50 |
| Mistral 7B v0.3 | 43 | 21 | 47 | 54 |
| Granite 3.3 2B | 7 | 18 | 11 | 15 |
| Falcon3 1B | 0 | 0 | 0 | 0 |
| StableLM Zephyr 3B | 41 | 45 | 61 | 44 |
| Gemma 3 1B | 26 | 23 | 26 | 26 |
| Phi-3.5 Mini | 61 | 78 | 84 | 66 |

Explaining the rejection helped Phi recover 23 of 30 affordable orders it initially missed by overspending. A generic retry recovered 5. For Mistral the same comparison went the other way, 4 of 25 versus 11. Falcon declined every order at the first step, so it never saw either retry message.

The preprint brings the original two-checkpoint experiment and six-checkpoint replication together. Both retry messages ran in the same session for the six additional checkpoints. [Download the versioned preprint and replication package](https://github.com/notawho/silicon-shopper/releases/tag/v2.4.0). [Full replication and raw data](research/checkout-family-results.md) · [Replay all eight models](https://notawho.github.io/silicon-shopper/checkout-preview.html)

## Run it yourself

From the repository root, score the archived traces with Python 3.12. These commands use the standard library and require no inference credentials.

```sh
python src/summarize_checkout_families.py data/checkout-families/47110645006 > counts.csv
python src/retry_intervals.py counts.csv
python src/checkout_benchmark.py cart_calculator:choose
```

The last command runs the exact-price reference through the same interface. To test another assistant, provide a function that accepts the conversation and listing IDs and returns a choice. [Adapter guide](research/cart-evaluator.md)

## Earlier studies

- [Budget, listing order and mandatory fees](research/budget-order-paper.md) examines consistency across checkout displays.
- [Baseline qualification pilot](research/verified-total-results.md) reports why the planned holdout stopped.
- [Consumer-choice experiments](research/original-panel-results.md) compare decoys, anchoring, scarcity and review cues across eight checkpoints. The animated Routing Grid replays choices from this archive.
- [Checkout preselection](research/checkout-preselection-note.md) compares defaults and position, including a held-out single-checkpoint test.

[Evidence index](research/data.md) · [Contributions and AI use](research/AI-USE.md) · [Citation](CITATION.cff) · [@notawho](https://github.com/notawho)

