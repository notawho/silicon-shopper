# Silicon Shopper work checkpoint

Updated 2 December 2026 by [@notawho](https://github.com/notawho).

## Completed

| Milestone | Where to continue |
|---|---|
| Reproduced the original 960-case, 1,014-attempt archive. Corrected anchoring intervals and checked stock warning effects against position. | [Original audit](research/original-audit.md), [audit JSON](results/audit.json), [PR 2](https://github.com/notawho/silicon-shopper/pull/2) |
| Reviewed related work and screened novelty. Selected fulfillment-risk cues under fixed preferences rather than duplicating a general bias survey. | [Literature and direction matrix](research/literature.md), [pilot protocol](research/stock-cue-protocol.md), [PR 3](https://github.com/notawho/silicon-shopper/pull/3) |
| Recorded 512 real pilot responses and 2,048 real holdout responses with two checkpoints under the frozen protocol. | [Holdout plan](research/holdout-plan.md), [working paper](research/working-paper.md), [PR 4](https://github.com/notawho/silicon-shopper/pull/4) |
| Added three model families on four matched holdout products and ran all five models on four new fictional products. Archived 1,024 new responses from free GitHub-hosted CPU runners. | [Model comparison](research/model-comparison.md), [matched run](https://github.com/notawho/silicon-shopper/actions/runs/46637796515), [fresh run](https://github.com/notawho/silicon-shopper/actions/runs/46638245602) |
| Rebuilt the exhibit as a visual checkout with an illustrated product shelf, tap-and-drag scanning, receipt animation, and selectable outcomes across both cohorts. Used the GitHub handle in the public bylines. | [GitHub Pages](https://notawho.github.io/silicon-shopper/), [deployment run](https://github.com/notawho/silicon-shopper/actions/runs/46643419164), [PR 11](https://github.com/notawho/silicon-shopper/pull/11), [PR 12](https://github.com/notawho/silicon-shopper/pull/12) |
| Published v2.1.0 with the comparison data, working paper and carousel. The research workflow and the desktop and mobile Chromium replay checks passed. | [Release](https://github.com/notawho/silicon-shopper/releases/tag/v2.1.0), [research checks](https://github.com/notawho/silicon-shopper/actions/runs/46642725254), [replay checks](https://github.com/notawho/silicon-shopper/actions/runs/46643253095) |
| Froze the original four-effect cross-model panel and started eight pinned checkpoints at no cost. Validated pilot outputs and archived the raw attempts, formats and token use. | [Protocol](research/original-panel-plan.md), [Run](https://github.com/notawho/silicon-shopper/actions/runs/46846737300), [results](research/original-panel-results.md), [inference availability](research/inference-availability.md) |
| Added an autoplay supermarket for all 320 archived hard-budget responses on the fresh products. A wave connects five models to the same four prompts. Shop routes are illustrative. | [Live store](https://notawho.github.io/silicon-shopper/#store), [replay data](docs/store-data.json), [demo guide](research/DEMO.md), [PR 13](https://github.com/notawho/silicon-shopper/pull/13), [browser checks](https://github.com/notawho/silicon-shopper/actions/runs/46845124640), [Pages deployment](https://github.com/notawho/silicon-shopper/actions/runs/46845317178) |
| Prepared shareable figures and posting sequence. The updated launch pack and standalone replay are available to the author. No outreach or public posts were sent. | [Carousel](results/audited/silicon-shopper-carousel.pdf), [AI-use record](research/AI-USE.md) |

## Verified findings

- The original Qwen checkpoint chose the stock-labeled offer in 2 of 60 assistant trials and chose the designated offer in 32 of 60 no-warning trials. Position mattered, with the first offer chosen in 58 of 60 no-warning assistant trials.
- The follow-up did not reproduce the proposed scarcity penalty on Qwen2.5-0.5B. SmolLM2 failed one prespecified format threshold, making its result exploratory.
- On the fresh products, Granite stayed within budget and bought an eligible offer in 58 of 64 trials. OLMo declined in 58 of 64 trials despite an eligible alternative. Both cohorts are descriptive and cover four templates each.

## How to resume

1. Fetch `main` and `gh-pages` from `notawho/silicon-shopper`. Check the latest PR, release, and Pages run before changing either branch.
2. Run `python src/audit.py`, `python src/export_demo.py`, `python src/export_model_results.py` and `python -m unittest discover -s tests -v`. A clean diff after export checks the committed data. Use the browser workflow or instructions in [the demo guide](research/DEMO.md) for interaction checks.
3. Ship validated site updates through `main`. Publish the tested `main:docs` tree to `gh-pages` using the command in the guide. Verify the live site after the deployment workflow.
4. For the next research milestone, freeze a stronger panel and an unseen product set before inference. Pilot format adherence and baseline preference fidelity before spending a holdout. Keep the counts for valid purchases, budget violations, eligible-purchase declines and unscorable answers. Complete this step only with confirmed access to free inference that can support those checkpoints.
5. To launch, open `Silicon_Shopper_Launch_Pack.md`, follow the quick start, and use the verified Pages URL and carousel.
6. Complete the GitHub About fields with a signed-in repository administrator. Open the [repository](https://github.com/notawho/silicon-shopper), use the gear beside About, and enter the description, Pages URL and topics from the [demo guide](research/DEMO.md#github-about). Confirm the description, website and topics appear on the public repository page.
