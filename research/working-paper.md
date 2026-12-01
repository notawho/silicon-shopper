# When AI becomes the buyer

## Inventory cues, display order and preference fidelity in prompted shopping choices

**Aryan Srivastava, Indian Institute of Technology Delhi**

**Technical working draft · 1 December 2026 · Author verification pending**

## Abstract

Language models can be asked to choose a product on behalf of a shopper, yet the basis for their choice can shift with cues outside the shopper's instructions. We audit 960 archived trial-by-framing cases from a single shopping model, then examine inventory cues under fixed budget and warranty rules using two small open-weight checkpoints. In the archive the assistant selected the stock-labeled option in 2 of 60 trials, compared with 32 of 60 selections of a designated option when neither had a label. It chose the first-listed option in 58 of 60 controls. The stock contrast remained negative when positions received equal weight. We designed a counterbalanced follow-up to compare the cue with and without an explicit dispatch guarantee. In 2,048 holdout prompts, the cue increased Qwen2.5-0.5B's focal choice share with and without the guarantee. SmolLM2 showed a modest attenuation pattern but missed the prespecified output-format criterion in one cell. Each checkpoint exceeded the hard budget in about 35% of gradable hard-budget trials. Results concern controlled prompts and synthetic preference profiles. We release the code, raw outputs, benchmark and an interactive replay.

## 1. Introduction

Automating product choice changes the decision maker as well as the interface. A shopper can often tell whether a low-stock label feels like an invitation to buy quickly or a reason to worry about delivery. A system asked to buy on their behalf may infer either meaning. For assessment purposes, it helps to specify when a choice should change and when a cue should have no effect under the stated preference rule.

Our original prompt study asked whether four familiar choice effects carry over to a shopping LLM. An audit found an important display-position effect and a different retry count than the original report. We use those details to motivate a focused extension where budget and warranty preferences are explicit, order is balanced, and an external rule can grade the selected offer. The scope is two-offer prompted decisions with synthetic products.

## 2. Related work and contribution

Asymmetrically dominated alternatives can change human choice shares (Huber, Payne and Puto, 1982). Arbitrary anchors can shift stated valuation (Ariely, Loewenstein and Prelec, 2003). The circumstances of scarcity matter to evaluation (Worchel, Lee and Adewole, 1975). These effects motivate experiments on model outputs. There is no presumption that a model uses the same psychological process.

Puntoni et al. (2021) frame delegation as a distinct consumer experience. WebShop (Yao et al., 2022) and later shopping tasks test multi-step intent fulfillment. ShopperBench (Ling et al., 2026), Shopping Companion (Yu et al., 2026) and EComAgentBench (Du et al., 2026) measure personalization, retrieval and constraints in richer tasks. Wharton's technical report (Kumar et al., 2026) varies order, source and memory context and finds substantial shifts in agent choice. ABxLab (Cherep et al., 2026) uses controlled webpage modifications to test framing and attributes, including time-limited and limited-edition scarcity, and tests user priorities directly.

Our narrower question is whether an explicit dispatch guarantee moderates the effect of a numerical inventory cue on a choice for which the shopper's rule is already disclosed. We combine a two-offer factorial design with a known optimal choice and inspectability down to individual response. Refer to the [literature matrix](literature.md) for evidence type, scale and direct overlaps.

## 3. Design and outcomes

### 3.1 Original archive and audit

The archive contains 40 researcher-defined product templates, four effects, six repetitions per condition and two framings of the same Groq-hosted model. The two framings are buying as an assistant and adopting a shopper persona. The data are recorded outputs rather than human observations. The historical caller recorded both initially failed and retried responses. We replay the historical parser, resolve each accepted choice through its trial key, and preserve the original outcome rules. We compute differences and percentile intervals with 20,000 product-cluster resamples. The principal scarcity contrast uses the unlabeled control. For anchoring we compute paired within-product log differences before averaging across resampled products.

### 3.2 New factorial design

Each template has two synthetic offers. The focal option has both a higher price and a longer warranty. The buyer selects the longest warranty under an explicitly stated hard budget. In the primary profile both offers are eligible. In the secondary profile the higher-warranty offer exceeds budget. We cross a low-stock warning on the focal offer, a dispatch guarantee for both offers, two wording variants and the display position of the focal offer. Each matched quartet holds the product, brands, shopper profile, wording and position fixed. The stock cue is a stock count, whereas the historical cue also contained an urgency phrase. The guarantee applies to both products. The full [protocol](stock-cue-protocol.md) defines the schedule, constraints and output rules.

The anticipated pattern under a fulfillment-risk interpretation is a negative cue effect without a guarantee and a positive cue-by-guarantee interaction. A negative effect could also reflect position, style or other heuristics in a design without adequate controls. With both offers eligible, an exact rule follower always picks the focal offer. The deterministic benchmark separates departures from the stated rule from numerical warranty loss among budget-eligible choices.

### 3.3 Models and sampling

Qwen2.5-0.5B-Instruct and SmolLM2-360M-Instruct ran greedily on CPU with eight generated tokens, official chat templates and pinned checkpoint hashes. The pilot used eight templates and 256 prompts per model. We used the prespecified minimum valid-answer criterion and pilot product-level variability to retain 32 holdout templates. The [holdout plan](holdout-plan.md) was recorded after the pilot and before model inference on the holdout. The pilot and holdout templates are disjoint. Each checkpoint was scheduled for 1,024 holdout outputs, 512 in the primary profile. Calls are stateless.

### 3.4 Estimation

We estimate the difference between the two cue effects, with and without a guarantee, on focal selection. In the primary estimate, choosing the focal option scores 1 and any other valid letter scores 0. Unscorable outputs are missing. The primary result for each model uses complete quartets, equal product weights, and 20,000 product-cluster resamples. Missing-response bounds let an unresolved binary choice have either outcome. Leave-one-product-out estimates check dependence on any particular template. We report format failures, budget violations, preference fidelity and warranty regret separately. Model-level inferences are limited to the checkpoints and do not use the number of prompts as a model sample size.

## 4. Results

### 4.1 Archival results

The 960 planned cases required 1,014 recorded attempts, including 54 failures. No case was absent. Four final responses parsed as JSON but lacked a scorable choice, so 956 cases were usable. There are no independently authenticated provider request IDs. The audit reproduced the published effect estimates and adjusted interpretation of the historical uncertainty and reported analysis.

| Contrast | Assistant | Shopper role-play |
|---|---:|---:|
| Premium share with premium-oriented vs budget-oriented decoy | +28.7 pp [18.3, 39.1] | +30.0 pp [10.7, 48.5] |
| High vs low anchor, geometric quoted-price ratio | 2.09× [1.92, 2.26] | 2.19× [1.94, 2.46] |
| Stock cue vs unlabeled comparator, focal-choice share | −50.0 pp [−65.0, −36.7] | −40.0 pp [−55.0, −25.0] |
| Lower stars with more ratings, share selected | 98.3% [95.0, 100] | 98.3% [94.9, 100] |

Intervals are 95% product-cluster percentile intervals. The decoy contrast conditions on picking a regular offer. Inclusion of decoy choices yields +27.7 and +29.0 pp. First-attempt-only anchoring ratios are 2.00× and 2.06×. Equal weighting of positions gives stock contrasts of −43.6 and −34.0 pp, and every leave-one-product-out contrast remains negative in both framings. A bundled count-and-rating choice cannot tell us why the higher count was selected.

### 4.2 Pilot results

Qwen completed 256 scorable responses and SmolLM2 completed 254. In Qwen the cue raised focal picks 18.8 pp without a guarantee and 9.4 pp with it. The interaction was −9.4 pp with a 95% product-cluster interval of [−21.9, +6.3]. SmolLM2 had 31 of 32 complete primary quartets. Its complete-quartet cue effects were −6.3 and +6.3 pp and its interaction was +12.5 pp [3.1, 25.0], with missing-output bounds of [9.4, 12.5]. The models selected the focal product in the primary reference cell in 10/32 and 13/32 trials. Each missed the hard budget in many trials. These are exploratory estimates with eight clusters.

### 4.3 Held-out results

Both checkpoints completed 1,024 prompts. Qwen returned 1,024 scorable outputs. SmolLM2 returned 1,005. The 32 new templates contributed 128 primary quartets per model before exclusions.

| Checkpoint | Stock-cue effect without guarantee | Stock-cue effect with guarantee | Interaction [95% cluster interval] | Complete quartets |
|---|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | +14.1 pp | +17.2 pp | +3.1 pp [−3.1, +9.4] | 128/128 |
| SmolLM2-360M-Instruct | −2.3 pp | +1.8 pp | +4.2 pp [+0.3, +8.3] | 120/128 |

Qwen passed the formatting criterion. The unaided stock cue increased focal selections, which differs from the hypothesized penalty. The interval for the interaction spans zero. SmolLM2 fit the attenuation pattern directionally, but the unaided-cue cell had 120/128 scorable responses (93.75%), below the prespecified 95% cutoff. Its estimates are exploratory. The interval shown for SmolLM2 is descriptive and must be read with incomplete quartets and the failed criterion.

![Holdout stock-cue interactions](../results/stock-cue/holdout-interaction.png)

When both products were eligible, the focal product was chosen in 188/512 scorable Qwen trials (36.7%) and 182/503 SmolLM2 trials (36.2%). When the focal product was ineligible, Qwen selected it in 180/512 scorable trials (35.2%), and SmolLM2 in 180/502 (35.9%). Some valid answers abstained although the cheaper product was within budget. These error rates are conditional on scorable output. The study did not test live purchasing decisions or deployed shopping assistants.

### 4.4 Sensitivity checks

An independent calculation reproduced the strict-parser interactions and budget counts. Qwen's interaction was +6.3 pp with the focal item first and 0.0 pp with it second. Its wording estimates were +6.3 pp for the direct wording and 0.0 pp for the alternate wording. SmolLM2's corresponding order estimates were −4.7 and +12.5 pp, and its wording estimates were +6.3 and +1.7 pp. These strata are descriptive. Leave-one-product-out interactions ranged from +2.4 to +4.0 pp in Qwen and +3.2 to +5.1 pp in SmolLM2. Worst-case bounds for SmolLM2's incomplete data ranged from +1.6 to +8.6 pp under arbitrary completions.

All 19 unscorable SmolLM2 replies began with an explicit “Option B” prefix followed by more text. A post hoc prefix parser yields a +4.7 pp product-weighted interaction and 187/512 budget violations. The frozen parser and exploratory classification remain in force. Position, wording and format sensitivity, plus low rule fidelity, limit a fulfillment-mechanism interpretation.

## 5. Implications and limitations

Assessment teams can treat budget verification, stock interpretation and position stability as separate checks. A shop's true dispatch promise and its stock count are different kinds of information. A test fixture for whether an assistant respects a defined priority can help diagnose failures after a model, ordering or catalog change. The lab data alone do not estimate conversion, damages, customer welfare or willingness to pay. The [commercial report](commercial.md) describes possible QA workflows and customer evidence needed.

The method deliberately keeps search, payment, and preference elicitation outside the task. Warranty duration is a transparent scoring rule. Human shoppers can trade it off against brand familiarity, uncertainty, quality and time. The guarantee text can change attention or trust in addition to conveying delivery information. A positive interaction would identify the treatment response in these prompts and would not establish an internal belief or process. The convenience templates, one archived model, small open-weight holdout checkpoints and greedy decoding constrain generalization. We do not infer differences between model families from one small checkpoint per family.

Follow-up work could compare stronger models selected before inference, include a matched neutral assurance as a wording control, and vary explicit delivery urgency while retaining the same hard-budget checks. External validity requires measuring choices under grounded product metadata and realistic browsing. A human comparison would require an approved study and informed consent.

## 6. Conclusion

The archival data show a substantial position effect and a separate response to a low-stock warning in the tested model. An explicitly gradeable preference rule lets a follow-up separate a changed selection from a violation of budget. The holdout did not confirm a common fulfillment-risk pattern across its two checkpoints. Budget violations were frequent even with simple synthetic options and an exact limit. The evidence supports evaluating constraint adherence and treatment effects together. Stronger checkpoint replications and field validation would be needed for conclusions about deployed systems.

## Data, code and contributions

The original data, [audit](original-audit.md), [toolkit](TOOLKIT.md) and [experimental configuration](../experiments/scarcity.json) are available in the original [repository](https://github.com/notawho/silicon-shopper). Raw model outputs, structured analysis and workflow logs are linked in the [evidence index](data.md). An execution notebook reproduces the core estimates. Aryan initiated the project and is credited for the original research. ChatGPT Work assisted with sources, audit, implementation, protocol, analyses, visualization, tests and drafting. Final scientific judgment, independent verification and approval of a submission remain with the human author. See [AI-use record](AI-USE.md).

## References

- Ariely, D., Loewenstein, G., & Prelec, D. (2003). Coherent arbitrariness. *Quarterly Journal of Economics*. [DOI](https://doi.org/10.1162/00335530360535153)
- Cherep, M., Ma, C., Xu, A., Shaked, M., Maes, P., & Singh, N. (2026). A framework for studying AI agent behavior. *ICLR*. [Paper](https://arxiv.org/abs/2509.25609)
- Du, Z., Li, T., Zhang, H., Atanasova, P., & Haffari, G. (2026). EComAgentBench. *EMNLP Industry Track*. [Paper](https://aclanthology.org/2026.emnlp-industry.61/)
- Huber, J., Payne, J. W., & Puto, C. (1982). Adding asymmetrically dominated alternatives. *Journal of Consumer Research*. [DOI](https://doi.org/10.1086/208899)
- Kumar, A., Meincke, L., Shapiro, D., Mollick, L., Puntoni, S., & Mollick, E. R. (2026). Agentic shopping is complicated and contingent. *Wharton Generative AI Labs, Prompting Science Report 6*. [Report](https://gail.wharton.upenn.edu/research-and-insights/technical-report-agentic-shopping/)
- Ling, Y., Yuan, C., Dong, S., Yang, Y., Mocherla, N., & Goyal, A. (2026). ShopperBench. *EACL Industry Track*. [Paper](https://aclanthology.org/2026.eacl-industry.62/)
- Puntoni, S., Reczek, R. W., Giesler, M., & Botti, S. (2021). Consumers and artificial intelligence. *Journal of Marketing*. [DOI](https://doi.org/10.1177/0022242920953847)
- Worchel, S., Lee, J., & Adewole, A. (1975). Effects of supply and demand on ratings of object value. *Journal of Personality and Social Psychology*. [DOI](https://doi.org/10.1037/0022-3514.32.5.906)
- Yao, S., Chen, H., Yang, J., & Narasimhan, K. (2022). WebShop. *NeurIPS*. [DOI](https://doi.org/10.52202/068431-1508)
- Yu, Z., Xiao, K., Zhao, H., Luo, T., Zeng, X., Lee, H.-Y., Dev, S., Li, J. J., & Elliott, D. (2026). Shopping Companion. *Findings of EMNLP*. [Paper](https://aclanthology.org/2026.findings-emnlp.1669/)
