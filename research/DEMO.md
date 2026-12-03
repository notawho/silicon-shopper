# Using the site

Start with the checkout table. Each column follows one assistant through the same 96 affordable cases. Open the cork-stopper order to see what Llama picked before and after checkout rejected its first choice. [Open Silicon Shopper](https://notawho.github.io/silicon-shopper/) · [Read the paper](../docs/checkout-recovery.pdf)

The Routing Grid further down replays an earlier study on stock warnings and review counts. Select a checkpoint to see its prompt and recorded reply. The animation sets the pace of the replay. The older supermarket view also lets you scan a product and compare five models on budget decisions. [Supermarket replay](https://notawho.github.io/silicon-shopper/supermarket.html#store)

## Run it locally

From the repository root, run `python -m http.server 8080 --directory docs` and open <http://localhost:8080>. The site reads the recorded data. To reproduce the current checkout table, follow the [evaluator guide](cart-evaluator.md). For the earlier order and fee paper, run `python src/expanded_budget_pairs.py` and `python src/analyze_fee_panel.py data/fee-display/46930475228`.

## Check and publish changes

With the local server running and Playwright Chromium installed, run `python tests/check_replay_browser.py`. The tests cover desktop and mobile layouts, the checkout task, archived replies and the older exhibits. Publish the tested `docs/` tree from main as a new commit on gh-pages. Check the deployment and open the paper from the homepage.
