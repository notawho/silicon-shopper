# Checkout recovery across six additional checkpoints

This extension uses all six additional families with public, previously hashed Q4_K_M weights in the repository's fee, default and Phi studies. The weights and workflow are frozen before collection. The first two families, Llama and Qwen, remain historical comparisons. No selection depends on checkout outcomes in this extension.

Each checkpoint sees the original 96 generated scenarios twice, once with exactly one affordable listing and once with none. Run the original split-price decision, the displayed-total decision and the specific retry. For every over-budget first decision, fork the same recorded chat and request a generic retry in the same runner with the same loaded weights. Specific feedback always runs first. Decoding, grammar, prompts, case order and scorer match the published benchmark.

The primary descriptive outcome is the number of affordable orders completed under each policy out of 96 eligible cases. Report the specific-minus-generic paired difference and discordant counts. Report recoveries over eligible first attempts that exceeded budget, including zero opportunities as undefined. Report first-attempt overspending and declines separately. Compare within checkpoint. The catalog is fixed and reused, replies are deterministic and cases shared across models. Parameter size, training and chat template vary. This design estimates neither family-wide effects nor performance on unseen products.

Archive raw prompts and answers, usage, request failures, revision, weight hash and source commit for each job. Audit fixture and retry coverage before counting a checkpoint as complete. A failed job stays in the record. No paid inference services are used.
