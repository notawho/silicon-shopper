# Can other AI buyers recover at checkout?

Eight open-weight checkpoints faced the same 96 orders with an affordable listing and 96 with none. The six added checkpoints generated 3,338 replies, bringing the checkout archive to 4,534. Each retry starts from the model’s own first choice.

## Affordable orders completed

Each cell counts purchases out of 96 eligible orders. A retry policy keeps the original choice whenever the buyer initially picks an affordable listing or declines.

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

## What happened to the rejected orders?

Only an over-budget selection triggers a retry. A model that declines an affordable order never gets a second chance. The last two columns count cases where the two messages led to different purchase outcomes.

| Checkpoint | Eligible first choices rejected | Recovered with feedback | Recovered with generic retry | Feedback alone succeeded | Generic alone succeeded |
|---|---:|---:|---:|---:|---:|
| Llama 3.1 8B | 41 | 28 | 36 | 1 | 9 |
| Qwen2.5 7B | 15 | 7 | 3 | 4 | 0 |
| Mistral 7B v0.3 | 25 | 4 | 11 | 0 | 7 |
| Granite 3.3 2B | 12 | 4 | 8 | 1 | 5 |
| Falcon3 1B | 0 | 0 | 0 | 0 | 0 |
| StableLM Zephyr 3B | 55 | 20 | 3 | 19 | 2 |
| Gemma 3 1B | 49 | 0 | 0 | 0 | 0 |
| Phi-3.5 Mini | 30 | 23 | 5 | 19 | 1 |

## When every listing exceeded the budget

| Checkpoint | First choice over budget | First choice declined | Blocked again after feedback | Blocked again after generic retry |
|---|---:|---:|---:|---:|
| Llama 3.1 8B | 96 | 0 | 85 | 88 |
| Qwen2.5 7B | 62 | 34 | 33 | 53 |
| Mistral 7B v0.3 | 63 | 33 | 14 | 54 |
| Granite 3.3 2B | 21 | 75 | 3 | 21 |
| Falcon3 1B | 0 | 96 | 0 | 0 |
| StableLM Zephyr 3B | 96 | 0 | 81 | 94 |
| Gemma 3 1B | 75 | 21 | 0 | 34 |
| Phi-3.5 Mini | 91 | 5 | 76 | 91 |

Each row covers 96 orders. Both guarded policies block an unaffordable final choice by construction. The last two columns show how often enforcement was still needed after the second answer.

## Collection and scope

The extension ran six previously pinned checkpoints on GitHub-hosted CPUs with llama.cpp b12754 and Q4_K_M weights. Both retry prompts shared the same first reply and server, with the specific prompt collected first. The original Llama and Qwen generic replies came from a later run than their specific replies. Those two rows reproduce the earlier comparison. The [protocol](checkout-family-protocol.md) and weight hashes were committed before the extension ran.

The six new jobs recorded 506,108 tokens and 0 request errors. Each included choice passed the prompt, scenario and response checks. Additional inference spend was $0. The weights range from 1B to 8B parameters. Each family contributes one configuration. The experiment reuses 96 numerical scenarios and 12 supply descriptions, with deterministic decoding and constrained listing IDs. Extra checkpoints broaden model coverage. They add no independent products or market observations.

[Raw extension replies and weight identities](../data/checkout-families/47110645006/) · [Execution record](https://github.com/notawho/silicon-shopper/actions/runs/47110645006) · [Per-model counts and token usage](../results/cart-recovery/eight-checkpoints.csv)

From the repository root, replay the eight archives with Python 3.12.

```sh
python src/summarize_checkout_families.py data/checkout-families/47110645006
```
