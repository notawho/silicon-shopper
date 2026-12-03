# Try the checkout test

To check Llama’s results, run this from the repository root. Replace `llama8` with `qwen7` to check Qwen. The scorer uses the Python standard library.

```sh
python src/cart_eval.py score data/cart-recovery/46999529444/llama8-cart.jsonl.gz
```

## Test your own assistant

Save a function like this in `my_adapter.py`. It gets the conversation so far and the listing IDs it can choose. It should return one ID, or `N` to decline.

```python
def choose(messages, labels):
    return "N"
```

Run `PYTHONPATH=. python src/checkout_benchmark.py my_adapter:choose > report.json`. This example declines every order, including the 96 it could afford. Replace the function body with a call to your assistant and keep a record of its model and settings. Each run makes 384 initial calls and up to 192 retries. The report gives you the totals and the first example of each kind of failure.

You can also run `python src/checkout_benchmark.py cart_calculator:choose`. The calculator reads the prices in the prompt and applies the budget exactly. Under each policy it buys in all 96 affordable cases and declines in all 96 unaffordable cases.
