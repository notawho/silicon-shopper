# Preselection and offer-count pilot archive

One gzip per model, preserved byte-for-byte from the uncompressed JSONL Action artifacts. The [run](https://github.com/notawho/silicon-shopper/actions/runs/46848665891), [weight locks](../../experiments/default-weight-locks.json) and [protocol](../../research/default-position-plan.md) document the setup. The manifest records the exact model ID, weight and design hashes, decoding settings, and run. Each subsequent line contains one transport attempt, exact prompt, raw completion, choice, token use and duration.

Analyze with:

```sh
python src/analyze_defaults.py data/default-position --output /tmp/default-position.json
diff -u results/default-position/comparison.json /tmp/default-position.json
```

The four checkpoints ran on standard public CPU runners. Project spend was $0.
