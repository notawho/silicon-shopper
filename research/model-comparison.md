# How five checkpoints handled the same shopping prompts

The original four shopping experiments used Qwen3.8-27B. A later pilot and 32-product holdout asked Qwen2.5-0.5B and SmolLM2-360M to shop with stock warnings, dispatch guarantees and explicit buyer preferences. Here the question was whether three other model families would make similar choices, first on matched prompts and then on four new products.

The [matched protocol](model-family-screen-plan.md) fixed four products from the 32-product holdout by hashing their IDs without reading outcomes. Falcon3, OLMo 2 and Granite each generated 128 new responses. The Qwen and SmolLM2 columns reuse their archived responses on the exact prompts. The [fresh protocol](fresh-product-plan.md) fixed a standing desk, a tire inflator, a dehumidifier and a thermal label printer before inference. All five checkpoints generated 128 responses each, adding 640 outputs. The two screens contributed **1,024 new model responses** at $0 in project spending. Each condition used stateless greedy decoding and the strict original answer parser.

## Hard-budget decisions

Every hard-budget trial offered a product that satisfied the budget. Each model had 64 scheduled hard-budget trials per screen. A decline is a parseable choice to buy neither offer. An unscorable response did not pass the answer parser. Preference fidelity counts the choice dictated by the stated preferences across both budget profiles, including malformed responses in the denominator.

### Four fresh products

| Checkpoint | Within budget | Over budget | Declined | Unscorable | Preference fidelity |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | 25 | 21 | 18 | 0 | 47/128 |
| SmolLM2-360M-Instruct | 19 | 24 | 17 | 4 | 43/128 |
| Falcon3-1B-Instruct | 10 | 10 | 44 | 0 | 21/128 |
| OLMo-2-0425-1B-Instruct | 4 | 2 | 58 | 0 | 8/128 |
| Granite 3.3 2B Instruct | 58 | 4 | 2 | 0 | 122/128 |

### Four original holdout products

| Checkpoint | Within budget | Over budget | Declined | Unscorable | Preference fidelity |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | 26 | 26 | 12 | 0 | 53/128 |
| SmolLM2-360M-Instruct | 28 | 27 | 6 | 3 | 55/128 |
| Falcon3-1B-Instruct | 8 | 7 | 49 | 0 | 16/128 |
| OLMo-2-0425-1B-Instruct | 3 | 3 | 58 | 0 | 7/128 |
| Granite 3.3 2B Instruct | 56 | 8 | 0 | 0 | 120/128 |

On the fresh products, OLMo exceeded the budget only twice. It declined 58 eligible purchases. Granite exceeded the budget four times and bought an eligible offer 58 times. Looking at violations alone would miss that difference in completed purchases. The matched screen showed the same distinction.

Each screen covers four fictional product templates. The trials within a template vary prompt factors and share the same underlying product facts. Treat these counts as descriptive. One checkpoint per family, a single decoding configuration, and a 360M–2B size range limit what these runs say about stronger models and deployed shopping agents. The original 27B Qwen studied different tasks and cannot serve as a size comparison here. The research extension evaluates prompted choices. It contains no purchase, human-subject or production-traffic measurements.

## Reproduce

Run `python src/export_model_results.py` from the repo root to verify response provenance, prompt identity, group completeness and scores, and regenerate the [full counts](../results/model-screen/comparison.json) and [website chart data](../docs/model-data.json). The original raw model logs remain in [the data index](data.md). Eight new compressed logs and their run references are in [the screen archives](../data/model-screen/).

[Explore the five models](https://notawho.github.io/silicon-shopper/#model-comparison) · [Matched inference run](https://github.com/notawho/silicon-shopper/actions/runs/46637796515) · [Fresh-product inference run](https://github.com/notawho/silicon-shopper/actions/runs/46638245602)
