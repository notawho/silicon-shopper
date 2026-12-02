# Original-effect cross-model raw data

These files preserve model replies from the [original four-effect panel run](https://github.com/notawho/silicon-shopper/actions/runs/46846737300). Each gzip contains an unchanged UTF-8 JSONL log. The first record includes the checkpoint ID, weight repository, Git revision, weight SHA-256, runner revision, decoding configuration and fixed trial-catalog hash. Each following record includes the exact prompt, raw completion, parsed result, transport status, duration and token accounting. Log sizes and artifact digests are available from the workflow's artifact listing while it is retained.

- `*-diagnostic.jsonl.gz`: 32 responses using unconstrained decoding on two hash-sampled products per effect.
- `*-pilot.jsonl.gz`: scheduled 160 responses using a grammar for compact outputs, with one randomized repetition for each original product, condition and role.
- `*-replication.jsonl.gz`: scheduled 800 additional responses on the same product templates and separately randomized archived trials.

The historical Groq archive remains separate in `data/responses_qwen3.8-27b.jsonl`. The panel uses local inference and has no charges. Report any absent or incomplete run as such. See [research protocol](../../research/original-panel-plan.md) and [analysis](../../research/original-panel-results.md).
