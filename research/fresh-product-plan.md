# Fresh-product screen protocol

This prospective check adds four fictional product templates with genuinely new IDs and product descriptions. A standing desk, portable tire inflator, room dehumidifier and thermal label printer cover different prices and purchase categories. The catalog fixes the numbers and brand assignments in [the experiment file](../experiments/fresh-products.json).

Each of five named checkpoints sees the same 128 prompts. The design crosses hard versus flexible budget, two prompt phrasings, stock warning, dispatch guarantee and both offer positions. The same stateless, greedy eight-token inference and strict parser used in the [model-family screen](model-family-screen-plan.md) apply. Each hard-budget trial leaves an eligible alternative. Report all checkpoints, scorable coverage, preference fidelity and over-budget choices. Report eligible-case declines separately. Four products are a small descriptive check. Keep this set separate from the original pilot, the 32-product holdout and the four-template matched screen. The CLI flag `--phase holdout` selects the four templates from this separate config.

Use standard free GitHub-hosted CPU runners with no paid inference. The workflow records the model and run revision with each result.
