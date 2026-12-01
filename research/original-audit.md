# Audit of the November 2026 pilot

An offline reanalysis of the archive at [0a9233c](https://github.com/notawho/silicon-shopper/tree/0a9233cacd31259a937f94335c32dde57afe8fcd). The original methods, response log, trial file and results are retained in Git. The effect estimates below apply to the archived choices of one model under two prompt framings.

## Reproduction

```sh
python src/build_trials.py --reps 20
git diff --exit-code -- data/trials.csv
python src/audit.py --output results/audit.json
python -m unittest discover -s tests -v
```

The original analyzer reproduced the committed summary tables. The regenerated CSV matched the original bytes. The review re-parsed every archived response from its raw text and checked the trial and framing keys against the six-rep design. [Machine-readable results](../results/audit.json) include SHA-256 hashes, per-condition denominators, first-attempt results and leave-one-product-out ranges.

## What the log contains

- 960 unique trial-by-framing cases across 40 product templates, with 10 templates per experiment and six repetitions per condition and framing.
- 1,014 recorded attempts, 54 more than the number of cases. There were 908 cases with one attempt, 50 with two, and two with three. The historical methods say 44 retries. The archive contains 50 errors logged by the caller and four additional parser failures, concentrated in the anchoring block (46 of the 54 failures). Lower-level HTTP retries were not logged individually.
- Each case eventually produced a parseable JSON object, but four objects lacked the expected choice key. This leaves 956 gradable outcomes. Three of the unscored rows use unconventional keys and one only names a choice in free-text reasoning. The audit retains the historical inclusion rules.
- The archive labels the model `qwen/qwen3.8-27b` and provider `groq`. It has no provider response ID, raw headers, provider model revision or per-request timestamp. The original methods supply the run date and decoding settings.

## Reproduced results

| Contrast | Assistant framing | Shopper role-play framing |
|---|---|---|
| Premium share with premium-oriented vs budget-oriented decoy, among A/B picks | 38/58 vs 21/57, +28.7 percentage points [18.3, 39.1] | 35/58 vs 17/56, +30.0 pp [10.7, 48.5] |
| Stated maximum price, high vs low anchor, geometric ratio | 2.09× [1.92, 2.26] | 2.19× [1.94, 2.46] |
| Focal option with low-stock label vs a designated focal option without a label | 2/60 vs 32/60, −50.0 pp [−65.0, −36.7] | 8/60 vs 32/60, −40.0 pp [−55.0, −25.0] |
| Lower stars with more ratings | 59/60, 98.3% [95.0, 100] | 58/59, 98.3% [94.9, 100] |

Intervals are descriptive 95% percentile intervals from 20,000 product-cluster bootstrap draws. Each resampled cluster carries all its observations and repeated draws keep their multiplicity. With ten researcher-selected products per contrast, inferential coverage and generalizability are limited. The historical bootstrap grouped anchoring draws back by product after resampling, which discarded multiplicity and narrowed its intervals. Its tail calculation was also applied to draws centered on the observed effect. Treat the historical values labeled bootstrap p-values as descriptive artifacts, and the simple tests as ignoring within-product dependence. This audit omits formal significance claims.

## Robustness and interpretation

- **Scarcity and placement.** In both framings, the model chose the first-listed product in 58/60 no-label trials. The randomly designated focal option was first in 34/60 controls and 31/60 labeled trials, so the unadjusted effect partly reflects a realized order imbalance. When the focal option was first, the assistant chose it in 0/31 labeled trials and 32/34 controls. When it was second, the counts were 2/29 and 0/26. Giving first and second position equal weight yields −43.6 pp for the assistant and −34.0 pp for shopper role-play. These subsets are small. Some reasons explicitly cite cancellation or delivery risk. The cue study did not hold fulfillment assurances fixed and the explanations cannot identify the mechanism.
- **Decoy.** Including choices of the decoy lowers the effects to +27.7 pp and +29.0 pp. Among valid A/B choices the no-decoy rates were 24/60 and 28/60. The comparison manipulates two different choice sets and the premium share conditions on a post-cue choice. Check the unconditional sensitivity alongside it.
- **Anchoring.** Restricting to first attempts gives high/low ratios of 2.00× and 2.06×. Failures concentrated in this block, so retry policy matters. These are stated prices in prompts and no purchase was made.
- **Ratings.** The trial bundles more ratings with a lower average rating. It measures the choice between those two offers. Perceived estimate reliability is an alternative to a social-proof interpretation.
- **Design.** The same generated stimulus was presented in each framing. The two framings provide paired observations of one model. The order and brands were randomized by trial, then reused across framings. Brand and order were independently randomized in labeled and unlabeled scarcity cases and were not exactly counterbalanced. Repeated generations do not represent independent consumers. The archive contains no human comparison or tool-mediated purchase.

The documented reanalysis was developed with AI assistance. Before relying on it in a submission, the author should independently inspect the archive, rerun the audit and confirm model and retry provenance.
