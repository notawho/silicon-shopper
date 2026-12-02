# Silicon Shopper project status

The current [working paper](docs/research-paper.pdf) covers budget fidelity under listing reversal and mandatory fees. Its two studies contain 2,976 recorded replies. [Current checkpoint](WORK_STATUS.md) · [Fee-panel records](data/fee-display/46930475228/) · [Next experiment design](research/budget-holdout-design.md)

## Historical milestone report, 1 December 2026

| Milestone | Evidence |
|---|---|
| Reproduce the archive | [Audit](research/original-audit.md), [data summary](results/audit.json) and [PR 2](https://github.com/notawho/silicon-shopper/pull/2). All original stimuli, responses and figures remain available. |
| Establish the research design | [Literature and direction matrix](research/literature.md), [pilot protocol](research/stock-cue-protocol.md) and [PR 3](https://github.com/notawho/silicon-shopper/pull/3). The selected question isolates inventory information and a dispatch guarantee under explicit preferences. |
| Run genuine inference | 512 pilot and 2,048 holdout outputs from Qwen2.5-0.5B and SmolLM2-360M. [Holdout plan](research/holdout-plan.md), [evidence files](research/data.md), [statistical checks](research/methods-review.md) and [PR 4](https://github.com/notawho/silicon-shopper/pull/4). |
| Expand model and product coverage | [Five-checkpoint comparison](research/model-comparison.md), two frozen screens and [1,024 new raw responses](data/model-screen/). |
| Ship practical tooling | [Toolkit](research/TOOLKIT.md), [notebook](research/reproduce.ipynb), [live replay](https://notawho.github.io/silicon-shopper/), [replay source and setup](research/DEMO.md), [carousel](results/audited/silicon-shopper-carousel.pdf) and [PR 5](https://github.com/notawho/silicon-shopper/pull/5). Desktop and mobile browser checks passed. |
| Document the research and business implications | [Working paper](research/working-paper.md), [commercial report](research/commercial.md), [publication routes](research/publication.md) and [AI-use record](research/AI-USE.md). |

## Results and decisions

The archive reproduced the reported point estimates. It contains 960 cases and 1,014 logged attempts, with 956 gradable outcomes. The analyst corrected the anchoring interval and reported the stock-warning result relative to the observed control, with an order-adjusted sensitivity check.

The follow-up retained the same two open-weight checkpoints after checking the pilot's output format and estimating product-to-product variation. The 32 holdout templates were selected before inference. Qwen's holdout did not show the proposed scarcity penalty. SmolLM2 fell below the required format rate in one primary cell and its holdout results are exploratory. In the hard-budget profile the models selected an over-budget offer in 180/512 and 180/502 gradable cases respectively. See the [working paper](research/working-paper.md) for intervals, counts and interpretation.

The follow-up and model-family screens used standard GitHub public CPU runners. Project spending was **$0**. The deterministic reference is a software fixture and is separate from the model results. The code was checked with unit tests, a full reference run, file and prompt verification, independent effect calculations and Chromium. Research conclusions are limited to the named checkpoints and synthetic prompts.

## Remaining work

- The author should reproduce the evidence independently and own any revision or submission. The draft has no faculty endorsement. To pursue a broader mechanism claim, check baseline preference fidelity on stronger preregistered checkpoints and consider a neutral wording control.
- The commercial opportunities need operator interviews and tests on authorized fixtures. A human-participant comparison, manuscript submission or communications campaign would be separate work.
