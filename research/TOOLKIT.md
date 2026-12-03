# Run the choice benchmark

If you want to test a shopping assistant on the current checkout cases, start with the [adapter guide](cart-evaluator.md). Use the commands below to reproduce the earlier choice experiments.


Run these commands from the repository root using Python 3.11 or 3.12.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m silicon_shopper design --output runs/pilot-design.json
python -m silicon_shopper run --provider oracle --output runs/pilot-reference.jsonl
python -m silicon_shopper analyze runs/pilot-reference.jsonl --output runs/pilot-reference-summary.json
```

The oracle is deterministic. Its responses are a software check. To collect genuine decisions on CPU with a model card revision:

```sh
python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
python -m pip install transformers==4.53.3
python -m silicon_shopper run --provider local --model Qwen/Qwen2.5-0.5B-Instruct --revision 7ae557604adf67be50417f59c2c2f167def9a775 --output runs/qwen-pilot.jsonl
python -m silicon_shopper analyze runs/qwen-pilot.jsonl
```

Alternatively use `--provider groq --model qwen/qwen3.8-27b` with the `GROQ_API_KEY` environment variable. Use only an account and endpoint with an active free allowance if you require zero spend. The [provider limits](https://console.groq.com/docs/rate-limits) list both request and token ceilings. At 256 prompts per pilot model, quota usage depends on prompt length, retries and the provider’s treatment of reasoning tokens. The 1,024-prompt holdout candidate can exceed the public 1,000-request daily ceiling for the listed model. [Gemini Flash-Lite](https://ai.google.dev/gemini-api/docs/pricing) lists a free tier for eligible accounts, with limits visible in AI Studio. Local checkpoints need roughly 1 GB of download space per model and no API account.

- `--config` before the subcommand points to another JSON config with template IDs, synthetic prices, warranties, brand pairs, seed and inference settings. `--phase` before the subcommand selects pilot or holdout.
- `run --limit 16` is a smoke test. Remove the limit on the same output path to resume. Provider responses can be cached by reusing the run file. A log made with different prompts, settings or checkpoint revision is refused. Use a different path for each checkpoint or phase.
- An infrastructure error is written with its exception type and stops the run. Resolve the provider issue and repeat the command. A model's unscorable answer is kept as evidence. If the process was forcibly killed, confirm no writer is active before removing its adjacent `.lock` file. Inspect the last line for truncation first.
- The log stores prompts, raw answers, timestamps, latency, runtime versions and Git SHA. API adapters come from the original repository. No paid API is called by the default audit, tests or reference run.
- Build a new benchmark programmatically with `silicon_shopper.design.make_trials`, evaluate with `grade` and read a model log with `silicon_shopper.analysis.analyze`. The provided example operationalizes one warranty–budget rule. Different product attributes and utility functions require a documented new design.

For publication artifacts, archive completed JSONL logs with gzip and analyze the resulting
file directly. The runner writes to plain JSONL so appends and resume checks stay reliable.
The [evidence index](data.md) has exact commands for the published logs.
