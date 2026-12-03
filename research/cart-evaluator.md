# Run the checkout evaluator

From the repository root, regenerate a checkpoint report with `python src/cart_eval.py score data/cart-recovery/46999529444/llama8-cart.jsonl.gz`. Substitute qwen7 for the other archive. The scorer uses only the Python standard library.

To evaluate a new assistant, save its adapter as a Python module. The function receives chat messages and the valid item IDs, then returns an item ID or N. For a smoke test, put this fixture in my_adapter.py:

```python
def choose(messages, labels):
    return "N"
```

Run `PYTHONPATH=. python src/checkout_benchmark.py my_adapter:choose > report.json` from the repository root. The fixture declines all 96 eligible cases and all 96 ineligible cases under each policy. Replace its function body with your own assistant call to measure that assistant. Use your own authorized inference backend and record its identity and settings. Every evaluation makes 384 initial adapter calls and up to 192 retries. The report includes outcomes and the first example of each failure type. Deterministic fixtures are software checks.

The repository also includes a deterministic price-parser fixture. Run `python src/checkout_benchmark.py cart_calculator:choose` to check the complete evaluation path. It derives payable prices from the same prompt text and obtains 96/96 eligible purchases and 96/96 appropriate refusals per policy. It is an engineering reference.
