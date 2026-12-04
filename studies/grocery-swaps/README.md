# Which grocery swap offers earn the interruption?

This is a secondary analysis of a published online-supermarket experiment in which people were offered lower-energy alternatives while shopping. Here the decision belongs to the retailer: which offers should a shopping interface spend its limited prompts on? The unit of evidence is a person's recorded choice. This project does not treat an LLM as a shopper.

## Before opening the workbooks

First reproduce the published number of offers and acceptances, verify the join keys, detect repeated options and compare counts by experimental arm. The published aggregate (2,262 offers, 292 accepted) and the per-arm counts appear inconsistent; report both and explain what the data support. An offer with two alternatives still counts once. Stop any individual-level analysis if a one-to-one reconstruction is impossible.

The main descriptive test compares the share of observed accepted swaps covered at a 50% prompt budget against outcome-independent random selection. Use only information available before the offer. Split by participant to avoid learning a person's choices on the test set. Use at most one simple training-based ranking and an interpretable baseline. Resolve the exact feature and label mapping from the codebook before inspecting predictive performance. Report numerator and denominator, missing data, out-of-sample performance and uncertainty clustered by participant. Report a result that fails to outperform chance.

This is a retrospective replay. Hiding an offer could change later decisions. It cannot identify causal effects of fewer interruptions, willingness to delegate, satisfaction, or choices under forced stockout. The original trial randomized message framing, not which offers were shown. The original authors own the study and data. A prospective trial would have to randomize the prompt policy itself.

[Original study and supporting workbooks](https://doi.org/10.1371/journal.pone.0246455)
