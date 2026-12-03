# Held-out Falcon preselection result

Falcon3-1B-Instruct answered all 320 prompts across 40 new fictional products. Every answer could be scored, so all 40 product pairs entered the primary analysis. The run used the weight revision chosen in advance and incurred no additional compute cost.

The position-standardized preselection effect was **+48.8 pp with two offers** and **+0.0 pp with five**. The predeclared five-minus-two contrast was **-48.8 pp**.

The 95% t interval was -51.3 pp to -46.2 pp. The one-sided p-value was 3.7e-33. Under the planned test, this supported the prediction that more offers would weaken the preselection effect for this checkpoint and setup.

The products, treatment contrasts, model identity and test were frozen in a commit before inference began. The analysis weights first and last positions equally, keeps the original comparison offers identical within every pair, and treats products as the unit of analysis. The result applies to a single checkpoint in a synthetic equal-offer task with grammar-constrained decoding.

[Predeclared protocol](default-position-confirm-plan.md) · [Inference run](https://github.com/notawho/silicon-shopper/actions/runs/46850480194) · [Raw archive](../data/default-position-confirm/) · [Counts and test](../results/default-position-confirm/comparison.json)

[@notawho](https://github.com/notawho)
