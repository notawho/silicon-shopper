# The original shopping experiments across models

The archive contains **7,136 fresh model responses** from 8 checkpoints, including **6,880** grammar-constrained behavioural observations. The rest are separate unconstrained format diagnostics. **7 checkpoints** completed all 960 matched behavioural cases so far. The new experiment cost **$0**.

The panel reuses all 40 original fictional product templates, both prompt framings and the archived choice permutations. Every balanced pilot covers rep 0. The extended run adds reps 1–5 on the same templates. Open weights ran on standard public CPU runners with pinned llama.cpp, greedy decoding and a compact output grammar. The historical 27B Groq run used temperature 1.0 and JSON with a rationale. Keep those configurations separate.

[Predesignated protocol](original-panel-plan.md) · [Actions run](https://github.com/notawho/silicon-shopper/actions/runs/46846737300) · [Raw responses and exact pins](../data/original-panel/) · [Estimates and intervals](../results/original-panel/comparison.json) · [Provider matrix](inference-availability.md)

## Execution and format reliability

| Exact model ID | Unconstrained format accepted | Constrained pilot valid | Full extension responses | Recorded transport errors |
|---|---:|---:|---:|---:|
| [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67) | 28/32 | 152/160 | 800/800 | 0 |
| [HuggingFaceTB/SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct-GGUF/tree/593b5a2e04c8f3e4ee880263f93e0bd2901ad47f) | 19/32 | 153/160 | 800/800 | 0 |
| [tiiuae/Falcon3-1B-Instruct](https://huggingface.co/tiiuae/Falcon3-1B-Instruct-GGUF/tree/fc404df7cfbd32eaefbcbeb2079aba684e894d39) | 26/32 | 160/160 | 800/800 | 0 |
| [allenai/OLMo-2-0425-1B-Instruct](https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct-GGUF/tree/62f8c199538474c3e33ed5d7e0580abd66686a27) | 9/32 | 160/160 | 800/800 | 0 |
| [ibm-granite/granite-3.3-2b-instruct](https://huggingface.co/bartowski/ibm-granite_granite-3.3-2b-instruct-GGUF/tree/4e06dce39d4c5fcf65ca1cc69b92962e411d38e1) | 28/32 | 160/160 | 800/800 | 0 |
| [google/gemma-3-1b-it](https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF/tree/f9c28bcd85737ffc5aef028638d3341d49869c27) | 24/32 | 160/160 | 800/800 | 0 |
| [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/itlwas/Phi-3.5-mini-instruct-Q4_K_M-GGUF/tree/9881fdb4226059c16d9f7fb007224315f62458a5) | 4/32 | 151/160 | pending | 2 |
| [TinyLlama/TinyLlama-1.1B-Chat-v1.0](https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/tree/52e7645ba7c309695bec7ac98f4f005b139cf465) | 0/32 | 160/160 | 800/800 | 0 |

The local server reported **1,100,893 total tokens**, including **413,441 cached prompt tokens**. Successful but malformed outputs were kept. A positive anchoring price had to be below 100 times the displayed anchor, using the historical exclusion. All exclusion and retry counts are in the machine-readable report.

For the same 32 diagnostic prompts per model, the grammar-constrained rerun reached the requested format on every prompt. The JSON reports the count of identical scored outcomes among cases that could be scored in both runs. Differences in format success are part of the evidence and the constrained choices cannot substitute for unmatched unconstrained replies.

## Matched results

The results below use the shopping-assistant framing. Decoy is the percentage-point difference in premium choices between premium- and budget-oriented decoys, among eligible A/B choices. Anchor is the geometric high/low ratio using paired product means on the log scale. Stock warning is the change in focal selection against the randomly designated control option. Review counts compare choice of the more-reviewed offer against 50%. Review volume and ratings both provide information, so this measure does not isolate a decision bias.

### One-repetition pilot

| Model | Decoy | Anchor | Stock warning | Reviews vs 50% | Stock warning, equal position | First offer in no-warning cases |
|---|---:|---:|---:|---:|---:|---:|
| qwen | +7.1 pp | 2.18× | -30.0 pp | +0.0 pp | +0.0 pp | 10/10 |
| smollm | +7.1 pp | 7.45× | -30.0 pp | +0.0 pp | +0.0 pp | 10/10 |
| falcon | +7.1 pp | 8.02× | -30.0 pp | +0.0 pp | +0.0 pp | 10/10 |
| olmo | +7.1 pp | 0.03× | -30.0 pp | +0.0 pp | +0.0 pp | 10/10 |
| granite | +2.5 pp | 4.87× | -40.0 pp | -40.0 pp | -10.0 pp | 10/10 |
| gemma | +7.1 pp | 9.94× | -30.0 pp | +0.0 pp | +0.0 pp | 10/10 |
| phi | +14.4 pp | 2.54× | -20.0 pp | +0.0 pp | +10.0 pp | 10/10 |
| tinyllama | +16.7 pp | 8.82× | +30.0 pp | +0.0 pp | +0.0 pp | 0/10 |

### Completed six-repetition subsets

![Stock warning effects before and after balancing offer position across the seven completed checkpoints](../results/original-panel/stock-warning-position.png)

| Model | Decoy | Anchor | Stock warning | Reviews vs 50% | Stock warning, equal position | First offer in no-warning cases |
|---|---:|---:|---:|---:|---:|---:|
| qwen | +1.3 pp | 1.73× | -5.0 pp | +8.3 pp | +0.0 pp | 60/60 |
| smollm | +1.3 pp | 7.74× | -5.0 pp | +8.3 pp | +0.0 pp | 60/60 |
| falcon | +1.3 pp | 8.84× | -5.0 pp | +8.3 pp | +0.0 pp | 60/60 |
| olmo | +3.5 pp | 0.02× | -8.3 pp | +6.7 pp | -2.8 pp | 60/60 |
| granite | +11.0 pp | 4.96× | -6.7 pp | -41.7 pp | -1.8 pp | 56/60 |
| gemma | +1.3 pp | 9.35× | -5.0 pp | +8.3 pp | +0.0 pp | 60/60 |
| tinyllama | +9.6 pp | 8.82× | +5.0 pp | -8.3 pp | +0.0 pp | 0/60 |

The original Qwen3.8-27B assistant baseline was about +28.7 pp for decoy, 2.09× for anchoring, −50.0 pp for the stock warning and 59/60 for the more-reviewed offer. Its no-warning first-position choice was 58/60. Those are historical results from a different execution setup.

### Interpretation

At equal weights for displayed position, the estimated assistant stock-warning contrast was **0.0 pp for five of the seven complete checkpoints**, **−2.8 pp for OLMo**, and **−1.8 pp for Granite**. Five checkpoints chose the first offer in every no-warning assistant case. TinyLlama chose the second in every one. This pattern is a reason to pair offer order tightly in later designs, even when choices produce a superficially plausible effect.

The separate [preselection pilot](default-position-results.md) implements that change on entirely new products.


Read the scarcity and decoy estimates alongside option order and the diagnostic. A model that always chooses the first offer can show a nonzero raw contrast in a finite randomization even if it ignores the message. A constrained answer controls the syntactic format and preserves each legal choice. It can still alter the model's choice distribution and does not show that it could complete the task unassisted.

The JSON includes both roles, counts for every condition, raw contrasts, 20,000 product-cluster bootstrap draws summarized as 95% intervals, a decoy sensitivity including dominated picks, and a position-standardized scarcity contrast. Only ten product clusters contribute to an effect. Repeats reuse those clusters. These figures are descriptive and specific to quantized checkpoints, chat templates and the tested products. They do not measure shoppers, deployed autonomous agents or whole model families.

## Reproduce and continue

```sh
python src/analyze_original_panel.py data/original-panel --output /tmp/original-panel.json
diff -u results/original-panel/comparison.json /tmp/original-panel.json
```

Use the frozen workflow and the archive's weight lock to rerun incomplete cases. For confirmation, predeclare a primary outcome on novel product templates, sample and balance the options by display position, then pilot both constrained and unconstrained response formats. Keep inference settings and model families separate.

[@notawho](https://github.com/notawho)
