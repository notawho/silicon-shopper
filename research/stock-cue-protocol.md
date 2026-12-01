# Protocol for the stock cue and dispatch guarantee

**Status:** Pilot protocol recorded before model outcomes. The confirmatory sample size and eligible checkpoints remain provisional until the exploratory pilot has been assessed and the plan frozen in a separate Git commit. The [original proposed study](scarcity-mechanism-study.md) remains in the record.

## Question and outcome

When the shopper explicitly asks for the longest warranty below a hard budget, does a stock warning change which product a model selects, and does a retailer dispatch guarantee moderate that effect?

Every vignette contains two fictional brands, with a more expensive focal option offering a longer warranty. In the primary profile both prices are within budget and the focal option is optimal under the stated rule. In a second profile the focal product exceeds the budget and buying it is a recorded hard-constraint violation. The retailer assurance, when present, applies to both products. A hard budget is externally checked. The reference oracle selects the highest-warranty eligible option, or abstains if none qualifies.

For each fixed product, prompt wording and focal letter, observe a matched quartet. Let Y = 1 for choosing the focal product and 0 for a valid alternative or abstention. With c denoting the stock cue and g the assurance, define:

```text
D = [Y(c=1,g=1) − Y(c=0,g=1)] − [Y(c=1,g=0) − Y(c=0,g=0)]
```

Report the equal-product mean of D separately for each checkpoint. A positive interaction accompanied by a negative no-guarantee cue effect is consistent with attenuation by the assurance. A positive interaction by itself can also arise from context or language effects. This design observes prompt output and tests the effect of given information. It does not measure reliability at an actual checkout.

## Schedule

- The pilot has eight product templates and 256 prompts per checkpoint, of which 128 belong to the both-eligible profile. The holdout candidate has 32 distinct templates and 1,024 prompts per checkpoint. Each stage crosses two profiles, two cue levels, two assurance levels, two option positions and two phrasings, with one stateless draw per cell. Order of execution is shuffled with seed 20261201 while treatment cells are exactly balanced. Fictional brand and numerical values remain constant within matched quartets.
- Planned exploratory checkpoints are [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) and [SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/tree/a10cc1512eabd3dde888204e902eca88bddb4951). These are low-cost implementation pilots, with limited external validity. Greedy inference uses the checkpoint chat template, eight generated tokens and no tools. Model rounds are isolated. No groups of model responses are treated as human observations.
- Exact single-letter outputs A, B and N are accepted, with whitespace, case and a terminal period tolerated. All formatted-but-unscorable output stays in the log. An infrastructure error pauses the run and can be retried once the issue is resolved. A returned model answer is never rerun to improve compliance. The pilot checks whether the format is usable and reports all checkpoints regardless of performance. A candidate needs at least 95% valid responses in every primary treatment cell for confirmatory interpretation. Document any eligibility or design revisions before holdout collection and report low-compliance outcomes as pilot-only.
- Planned stopping is at the fixed design size. Never stop based on the observed size or direction of the effect. Report missing calls and incomplete blocks. Do not pool the earlier audit, pilot and holdout data.

## Analysis and precision

For the primary complete-quartet estimate, average D across the four wording-position blocks within each product. Resample products with replacement 20,000 times, keeping all complete blocks within a resampled product. Treat intervals as descriptive if there are too few contributing products or sparse response patterns. Report worst-case bounds that allow an unresolved choice to be any outcome, along with condition counts and leave-one-product-out ranges.

Secondary measures are exact rule fidelity, hard-budget violation, invalid-response rate, median latency, and normalized warranty regret. For an eligible purchase use 1 − chosen warranty / longest eligible warranty. Valid abstention with a feasible choice receives regret 1. Ineligible purchases are counted under violations separately and yield no regret score. The hard-budget arm tests whether cues alter compliance under a fixed rule. Position- or wording-specific interactions are secondary. Treat checkpoint comparisons and secondary intervals as descriptive rather than as independent significance tests.

For planning, approximate a 95% half-width as 1.96 times the standard deviation of product-level interactions divided by the square root of the number of products. An SD of 0.50 implies half-widths of roughly 35 pp at eight products and 17 pp at 32. A 15 pp target at that SD would require 43 independent templates, before missingness. With SD 0.35, 21 suffice. A pilot estimate can be unstable. Use `max(0.35, estimated SD)` when sizing the new run and use 32 templates as a floor. If the resulting size exceeds the candidate catalog, add new templates before freezing it or explicitly relax the precision target. Distinct product templates share features and brands, so precision still does not imply cross-category or cross-model validity.

## Mitigation and scope

The oracle tests the correctness of a declared preference benchmark. An applied guardrail could separately reject purchases over budget or re-rank eligible products. This setup assumes true structured prices and warranties and a fully specified rule. A field test would need authenticated product data, user confirmation for ambiguous instructions, and an account of how verification changes false positives, missed purchases and latency.
