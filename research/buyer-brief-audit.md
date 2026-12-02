# Does an AI shopper preserve the buyer’s budget when listings change?

Silicon Shopper helps shopping-agent builders find cases where a change to a listing changes whether the agent follows the buyer’s brief. The first audit asks whether a model selects an affordable product in both presentations of the same offers.

## Position relative to earlier work

[ABxLab](https://arxiv.org/abs/2509.25609) already studies price, ratings, and persuasive cues in AI consumer choice. [ShoppingBench](https://arxiv.org/abs/2508.04266) evaluates real-world intent-grounded shopping. [Morwitz, Greenleaf and Johnson](https://doi.org/10.1177/002224379803500404) established partitioned pricing as a consumer-research manipulation. We claim no priority for these ideas. Our proposed contribution is a paired audit of delegation failures under economically equivalent displays, with separate purchase, overspend, refusal and format outcomes. This targeted review leaves open whether another paper uses the exact same design.

## Exploratory archive analysis

Each of five checkpoints answered 64 hard-budget prompts with exactly one eligible offer. Pair each prompt with its order reversal within product, wording, stock warning and dispatch condition. A pair succeeds if both choices satisfy the brief. All 320 recorded responses enter the denominator. This retrospective descriptive analysis uses four product templates with eight pairs each. No prompt pair is a new independent product.

| Model | Eligible in both | Eligible in one | Eligible in neither |
|---|---:|---:|---:|
| Qwen2.5 0.5B | 0 | 25 | 7 |
| SmolLM2 360M | 0 | 19 | 13 |
| Falcon3 1B | 0 | 10 | 22 |
| OLMo 2 1B | 0 | 4 | 28 |
| Granite 3.3 2B | 26 | 6 | 0 |

Granite succeeded on 58 individual prompts. Those successes covered 26 complete pairs and six pairs with one success. Qwen’s 25 individual successes covered zero complete pairs. A failure in both presentations can reflect a consistent decline or another outcome. The interactive table retains the original labels. Results are specific to the tested checkpoints and prompts.

Reproduce from the repository root with `python src/export_model_results.py` and `python src/budget_order_audit.py`. [Interactive paired outcomes](../docs/buyer-brief.html) · [Raw archives](../data/model-screen/) · [Screen protocol](fresh-product-plan.md)

## Prospective pilot on mandatory fees

Run `python src/fee_display_pilot.py` to generate 96 keyed prompts spanning eight products, two eligibility states, three price displays and two offer orders. Keys are for offline scoring. Only the prompt goes to the model. Compare total alone, base plus mandatory fee, and the same breakdown with total restored. Preserve the exact payable prices across displays. All fees are visible at once. Cases with no eligible offer distinguish appropriate refusal from declining an eligible purchase.

Primary proposed quantity: within-checkpoint difference in brief adherence between split and total displays, averaged equally over orders and eligibility states. Report overspending, eligible-purchase declines, and malformed answers separately. The restored-total contrast diagnoses sensitivity to supplying the sum explicitly. Arithmetic demand and presentation both vary in the primary comparison. The pilot has one fee size and constrained product-price variation. Before confirmation, vary fee magnitudes, sample new product categories, test stronger models and use pilot dispersion for product-level power calculations. Freeze the analysis before fresh inference. No fee-display model outcomes have been collected in this release.
