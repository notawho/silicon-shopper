# Held-out Falcon raw data

The gzip preserves the JSONL from the [held-out inference run](https://github.com/notawho/silicon-shopper/actions/runs/46850480194). The first record pins the model weights, runtime and hash of the [40-product design](../../experiments/default-position-confirm.json). Each remaining record contains the exact prompt, raw reply, parser result, transport status and token use.

```sh
python src/analyze_defaults.py data/default-position-confirm --confirmatory --output /tmp/default-confirm.json
diff -u results/default-position-confirm/comparison.json /tmp/default-confirm.json
```

See the [frozen statistical plan](../../research/default-position-confirm-plan.md) and [result](../../research/default-position-confirm-results.md).
