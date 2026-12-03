# Silicon Shopper work checkpoint

## Eight-checkpoint checkout study

Completed all six additional model jobs. Replayed every checkout and generic retry against the frozen cases. The combined archive contains 4,534 replies. [Results and replication command](research/checkout-family-results.md). The six new rows use same-session generic and specific retries. The two original rows use a later generic-retry run. The original manuscript is retained as the first study. For a generalization test, freeze a separately generated catalog before inference and keep these model estimates separate from the fresh sample.

## Generic retry comparison and site preview

Verified all 214 follow-up replies against the original chat histories. [Results and reproduction command](research/neutral-retry-results.md). The separate [checkout redesign](https://notawho.github.io/silicon-shopper/checkout-preview.html) is ready for design review. The working paper reports the original experiment; the follow-up is a linked research note. After design approval promote the preview, keeping earlier study URLs accessible.

## Writing update

The README, site, guides and checkout manuscript now use plainer language. The next research question is still whether specific feedback helps more than a generic second chance.

## Public release 2.3.0

Aligned the repository About, README, Pages homepage, data index, toolkit, citation and release with the cart-recovery manuscript. The archived display study keeps its original PDF address. The next design question is whether specific rejection feedback improves recovery beyond an equally long generic second attempt. External replication and author review remain open.


Updated 2 December 2026 by [@notawho](https://github.com/notawho).


## Cart intervention experiment

The [protocol](research/cart-recovery-protocol.md) and scorer were frozen before [inference](https://github.com/notawho/silicon-shopper/actions/runs/46999529444). The new catalog consists of 96 numeric scenarios in 12 product descriptions, each with an eligible and an ineligible case. Both archives reproduced the reported outcomes and matched their pinned weights. Across 982 replies, the guard rescued 28/41 eligible rejected attempts for Llama and 7/15 for Qwen. [Submission materials](research/submission/) include an editable manuscript, executive summary, draft cover letter and the remaining author-controlled steps. No journal submission has been made.

## Verified-total follow-up completed

The [verified-total pilot](research/verified-total-results.md) stopped at the published baseline gate. All six archived logs reproduced. No checkpoint qualified for holdout inference. Preserve the untouched catalog. A future protocol can test whether an explicit affordability calculation restores both buying and refusal on fresh development cases before any holdout use.

## Repository audit and next research decision

Verified the 207-file source snapshot at `4406132`, rebuilt both paper analyses and the earlier archive summaries, and checked local document links and JavaScript syntax. Added regression checks for the manuscript tables, complete five-checkpoint membership, weight identities and inference settings. The fee workflow now reuses the exact archived weight revisions on explicit dispatch. The [follow-up design](research/budget-holdout-design.md) is a proposal. Pilot the arithmetic and choice controls on development products, determine the product count from the precision target and freeze the design before opening the holdout. No additional inference was used for this audit.

## Published budget paper and completed fee panel

The [working paper](docs/research-paper.pdf) covers 1,536 unique archived hard-budget replies and 1,440 newly collected fee-display replies. The latter came from five pinned checkpoints across 24 products, three displays, two eligibility states and two listing orders. StableLM Zephyr 3B and Mistral 7B Instruct v0.3 expanded project coverage. All 1,440 requests produced scorable responses; the server reported 158,580 tokens and zero request errors. [Inference run](https://github.com/notawho/silicon-shopper/actions/runs/46930475228) · [Raw records](data/fee-display/46930475228/) · [Publication PR](https://github.com/notawho/silicon-shopper/pull/23)

Reproduce Study 1 with `python src/expanded_budget_pairs.py` and Study 2 with `python src/analyze_fee_panel.py data/fee-display/46930475228`. Check each model's purchase, refusal, overspend and unscorable counts. The PDF and terminal are the public release. External peer review and an independent confirmatory fee holdout remain open. A future study should cross fee amount with absolute price, vary list length and test new products on stronger checkpoints before inspecting holdout outcomes.

[Published Pages revision](https://github.com/notawho/silicon-shopper/commit/161821e18afd4825566c8233bb8984ef188902ce) · [Verified fee summary](results/fee-display/comparison.json)

## Completed

| Milestone | Where to continue |
|---|---|
| Reproduced the original 960-case, 1,014-attempt archive. Corrected anchoring intervals and checked stock warning effects against position. | [Original audit](research/original-audit.md), [audit JSON](results/audit.json), [PR 2](https://github.com/notawho/silicon-shopper/pull/2) |
| Reviewed related work and screened novelty. Selected fulfillment-risk cues under fixed preferences rather than duplicating a general bias survey. | [Literature and direction matrix](research/literature.md), [pilot protocol](research/stock-cue-protocol.md), [PR 3](https://github.com/notawho/silicon-shopper/pull/3) |
| Recorded 512 real pilot responses and 2,048 real holdout responses with two checkpoints under the frozen protocol. | [Holdout plan](research/holdout-plan.md), [working paper](research/working-paper.md), [PR 4](https://github.com/notawho/silicon-shopper/pull/4) |
| Added three model families on four matched holdout products and ran all five models on four new fictional products. Archived 1,024 new responses from free GitHub-hosted CPU runners. | [Model comparison](research/model-comparison.md), [matched run](https://github.com/notawho/silicon-shopper/actions/runs/46637796515), [fresh run](https://github.com/notawho/silicon-shopper/actions/runs/46638245602) |
| Rebuilt the exhibit as a visual checkout with an illustrated product shelf, tap-and-drag scanning, receipt animation, and selectable outcomes across both cohorts. Used the GitHub handle in the public bylines. | [GitHub Pages](https://notawho.github.io/silicon-shopper/), [deployment run](https://github.com/notawho/silicon-shopper/actions/runs/46643419164), [PR 11](https://github.com/notawho/silicon-shopper/pull/11), [PR 12](https://github.com/notawho/silicon-shopper/pull/12) |
| Published v2.1.0 with the comparison data, working paper and carousel. The research workflow and the desktop and mobile Chromium replay checks passed. | [Release](https://github.com/notawho/silicon-shopper/releases/tag/v2.1.0), [research checks](https://github.com/notawho/silicon-shopper/actions/runs/46642725254), [replay checks](https://github.com/notawho/silicon-shopper/actions/runs/46643253095) |
| Completed the 960-case original four-effect panel on eight pinned models. Published 7,936 raw responses including 256 format diagnostics. Phi’s four disjoint CPU shards supplied its 800-case extension. | [Protocol](research/original-panel-plan.md), [Run](https://github.com/notawho/silicon-shopper/actions/runs/46846737300), [results](research/original-panel-results.md), [inference availability](research/inference-availability.md) |
| Tested a preselected offer against an otherwise identical display on 12 new products, with first/last placement and two/five offers. All 384 responses are archived and scorable. Falcon’s observed preselection effect shrank from +50.0 pp with two offers to +4.2 pp with five. | [Results](research/default-position-results.md), [run](https://github.com/notawho/silicon-shopper/actions/runs/46848665891), [archive](data/default-position/) |
| Ran and scored all 320 held-out Falcon responses on 40 new templates under one frozen primary test. The label effect was +48.8 pp with two offers and 0.0 pp with five. | [Held-out protocol](research/default-position-confirm-plan.md), [result](research/default-position-confirm-results.md), [run](https://github.com/notawho/silicon-shopper/actions/runs/46850480194) |
| Added an autoplay supermarket for all 320 archived hard-budget responses on the fresh products. A wave connects five models to the same four prompts. Shop routes are illustrative. | [Live store](https://notawho.github.io/silicon-shopper/#store), [replay data](docs/store-data.json), [demo guide](research/DEMO.md), [PR 13](https://github.com/notawho/silicon-shopper/pull/13), [browser checks](https://github.com/notawho/silicon-shopper/actions/runs/46845124640), [Pages deployment](https://github.com/notawho/silicon-shopper/actions/runs/46845317178) |
| Prepared shareable figures and posting sequence. The updated launch pack and standalone replay are available to the author. No outreach or public posts were sent. | [Carousel](results/audited/silicon-shopper-carousel.pdf), [AI-use record](research/AI-USE.md) |
| Updated and verified the public GitHub About description, Pages link, and six research topics. | [Repository](https://github.com/notawho/silicon-shopper) |
| Refreshed the README with the live five-model replay, all eight matched checkpoints, the preselection confirmation, and a short launch guide. Reproduced the original-panel and held-out comparison JSON and passed six repository tests. | [README](README.md), [documentation commit](https://github.com/notawho/silicon-shopper/commit/bb65cd5dbbb7ad2c9d643289c6bca4011c28302b) |
| Prepared three private redesign mockups for approval using archived data. The directions are Shopping Swarm, Checkout Lab, and Evidence Atlas. | Review `Silicon_Shopper_Design_Review.html` with the author. |
| Prototyped a research terminal with two graph views, eight concurrent model nodes, and continuous replay of 1,440 verified scarcity and review responses. Validated all four filter totals, graph switching, response inspection, and reduced motion in JavaScript. | Review `Silicon_Shopper_Terminal_Mockup.html` with the author. |

## Verified findings

- The original Qwen checkpoint chose the stock-labeled offer in 2 of 60 assistant trials and chose the designated offer in 32 of 60 no-warning trials. Position mattered, with the first offer chosen in 58 of 60 no-warning assistant trials.
- The follow-up did not reproduce the proposed scarcity penalty on Qwen2.5-0.5B. SmolLM2 failed one prespecified format threshold, making its result exploratory.
- On the fresh products, Granite stayed within budget and bought an eligible offer in 58 of 64 trials. OLMo declined in 58 of 64 trials despite an eligible alternative. Both cohorts are descriptive and cover four templates each.

## Earlier continuation notes

1. Fetch `main` and `gh-pages` from `notawho/silicon-shopper`. Check the latest PR, release, and Pages run before changing either branch.
2. Run `python src/audit.py`, `python src/export_demo.py`, `python src/export_model_results.py` and `python -m unittest discover -s tests -v`. A clean diff after export checks the committed data. Use the browser workflow or instructions in [the demo guide](research/DEMO.md) for interaction checks.
3. Ship validated site updates through `main`. Publish the tested `main:docs` tree to `gh-pages` using the command in the guide. Verify the live site after the deployment workflow.
4. For the next research milestone, freeze a stronger panel and an unseen product set before inference. Pilot format adherence and baseline preference fidelity before spending a holdout. Keep the counts for valid purchases, budget violations, eligible-purchase declines and unscorable answers. Complete this step only with confirmed access to free inference that can support those checkpoints.
5. For the public launch steps, follow [Share the project](README.md#share-the-project). For draft posts and the outreach sequence, use the author’s `Silicon_Shopper_Launch_Pack.md`.
6. For future replay changes, verify the recorded choices against the archived scoring tables and run desktop and mobile browser checks.

## Experimental continuation

- The original panel and both preselection studies are complete. The archive contains 8,640 new responses from this round, with $0 inference cost. Use the [provider survey](research/inference-availability.md) for documented options. The experiments ran without hosted inference credentials.
- The [Phi continuation](https://github.com/notawho/silicon-shopper/actions/runs/46850211954) uses four mutually exclusive 200-trial archives. Check those logs with `python src/merge_panel_shards.py data/original-panel/phi-shards/phi-replication-*.jsonl.gz --output /tmp/phi-replication.jsonl.gz`. Retain the original single-run branch artifacts separately to prevent duplication.
- Reproduce with `python src/analyze_original_panel.py data/original-panel --output /tmp/original-panel.json` and `python src/analyze_defaults.py data/default-position --output /tmp/default-position.json`. Diff against the two committed comparison files. Redraw the stock plot with `python src/plot_original_panel.py results/original-panel/comparison.json results/original-panel/stock-warning-position.png`.
- Reproduce the held-out finding with `python src/analyze_defaults.py data/default-position-confirm --confirmatory --output /tmp/default-confirm.json`. Future replication should expand to stronger models and test responses without the grammar on unseen products.

## Publication preparation

Published the [checkout preselection working note](research/checkout-preselection-note.md) after reproducing the held-out JSON byte-for-byte. The absolute rank of the last offer changes with list size. Next, freeze a 2/5/10-offer study with common focal ranks, pilot stronger checkpoints on unseen product categories, and validate unconstrained responses before confirmation. Updated terminal positioning is in the private design preview. Formal submission and new inference are pending.

## Buyer brief audit

Silicon Shopper tests whether a shopping agent follows the buyer’s brief when a store changes the presentation of equivalent offers. [Explore the paired budget audit](https://notawho.github.io/silicon-shopper/buyer-brief.html) · [Results, related work and fee-display pilot](research/buyer-brief-audit.md)

Reproduced the five-checkpoint order-swap analysis on 320 archived replies and added 96 keyed fee-display pilot stimuli. Next run the three display conditions on pinned models, preserving each raw reply, before freezing a separate holdout.
