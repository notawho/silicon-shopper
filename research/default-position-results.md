# Preselection and offer count

Four pinned open-weight checkpoints returned **384 responses** on 12 new fictional products. **384** were scorable. Each model saw 96 prompts. The public CPU run consumed 49,272 reported tokens and cost **$0**.

The focal offer was shown first or last in sets of two or five. The same offer order and wording were used with and without the preselection label. Options had the same terms and switching cost. The position-standardized difference averages first and last equally.

| Checkpoint | Preselection effect with two offers | Preselection effect with five offers | Five minus two | First option chosen with no label, two / five |
|---|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | +0.0 pp [+0.0 pp, +0.0 pp] | +0.0 pp [+0.0 pp, +0.0 pp] | +0.0 pp [+0.0 pp, +0.0 pp] | 100.0% / 100.0% |
| SmolLM2-360M-Instruct | +0.0 pp [+0.0 pp, +0.0 pp] | +12.5 pp [-8.3 pp, +33.3 pp] | +12.5 pp [-8.3 pp, +33.3 pp] | 100.0% / 87.5% |
| Falcon3-1B-Instruct | +50.0 pp [+50.0 pp, +50.0 pp] | +4.2 pp [+0.0 pp, +12.5 pp] | -45.8 pp [-50.0 pp, -37.5 pp] | 100.0% / 100.0% |
| gemma-3-1b-it | +16.7 pp [+4.2 pp, +29.2 pp] | +25.0 pp [+8.3 pp, +45.8 pp] | +8.3 pp [-16.7 pp, +33.3 pp] | 100.0% / 91.7% |

Brackets show descriptive 95% intervals from resampling the 12 products. An interval of zero width means the sampled product-level differences were identical. It does not establish precision across other products or prompt formulations. The sample does not establish population-wide effects. Equal attribute descriptions reduce price and quality confounding. The label could still imply endorsement, and the grammar may change the distribution of choices. No buying or delivery occurred.

[Frozen protocol](default-position-plan.md) · [Run](https://github.com/notawho/silicon-shopper/actions/runs/46848665891) · [Raw archives](../data/default-position/) · [Detailed counts](../results/default-position/comparison.json)

A prospective test on 40 unseen products replicated the Falcon finding under the same inference settings. [Held-out result](default-position-confirm-results.md)

[@notawho](https://github.com/notawho)
