# Research terminal and public paper

The homepage opens with the [checkout recovery study](cart-recovery-protocol.md). Expand the recorded order example or read the current manuscript at [checkout-recovery.pdf](../docs/checkout-recovery.pdf). The Routing Grid below it replays the earlier eight-checkpoint cue study.


[Open Silicon Shopper](https://notawho.github.io/silicon-shopper/) · [Read the working paper](../docs/research-paper.pdf)

The Routing Grid replays the eight-checkpoint scarcity and review experiments. The model nodes show recorded choices and the trial inspector opens the corresponding prompt and reply. The budget study and mandatory-fee study use separate cohorts. Their section labels give the actual model and product coverage. Timing and travel along the graph are illustrative.

The [supermarket replay](https://notawho.github.io/silicon-shopper/supermarket.html#store) retains the five-model budget exhibit, stock-warning scanner and interactive cohort comparison. Existing home-page anchors for these exhibits redirect to the supermarket page.

## Local use

Run `python -m http.server 8080 --directory docs` from the repository root and open <http://localhost:8080>. The site reads static data and uses no hosted inference service. Run `python src/expanded_budget_pairs.py` and `python src/analyze_fee_panel.py data/fee-display/46930475228` to reproduce the new paper's tables.

## Browser verification

With the local server running, install Playwright Chromium and run `python tests/check_replay_browser.py`. The repository workflow checks the Routing Grid, checkout task, desktop and mobile layouts, legacy exhibits, archived data interactions and failure states.

## GitHub Pages

The site is served from the root of the gh-pages branch. Publish the tested docs tree from main as a normal descendant of the current gh-pages head. Verify the Pages deployment and the paper link after changes.
