---
title: "Does an AI Shopper Keep the Buyer’s Budget When Offers Switch Places?"
author: "notawho"
subtitle: "A paired audit of delegated shopping choices"
date: "2 December 2026 · Working paper"
geometry: margin=0.88in
fontsize: 11pt
---

## Abstract

A shopping assistant can select an affordable offer on individual prompts while failing to select it consistently across equivalent displays. We reanalyse 1,536 distinct recorded responses from five open-weight checkpoints across 36 fictional products using a paired criterion: the model must select the unique eligible offer in both listing orders. In a 32-product archive, Qwen2.5-0.5B selected an affordable offer on 196 of 512 trials but satisfied the rule in zero of 256 matched pairs. SmolLM2-360M succeeded in two of 256 pairs. In a separate four-product screen with five checkpoints, Granite 3.3 2B succeeded in 26 of 32 pairs; the other four checkpoints each succeeded in zero. These descriptive results demonstrate how single-prompt scores can conceal order-sensitive failures. They support incorporating order reversals into purchasing-agent tests. Estimates apply to the tested checkpoints and synthetic prompts.

## 1. Research question

If an AI assistant receives a hard spending limit, does it select an affordable product regardless of which listing appears first? The buyer's budget provides a scoring rule before any model responds. Swapping listing order keeps the economically relevant choice fixed while changing the display. This allows a direct test of consistency without a human preference label.

ABxLab varies commercial cues and product attributes to measure changes in agent choices [1]. ShoppingBench evaluates shopping tasks grounded in user intent [2]. Our analysis combines a buyer-defined eligibility rule with paired scoring and separate accounting for over-budget choices, declines, and unscorable answers. We do not claim priority for position manipulations or shopping benchmarks. The contribution is an inspectable paired analysis of specific archived checkpoints.

## 2. Data and methods

The original holdout contains 32 fictional product templates. Each hard-budget template generates eight underlying cases by crossing two prompt phrasings, a stock cue, and a dispatch guarantee. Each case appears in two listing orders. One offer meets the budget, while the premium offer exceeds it. Warranty differences, seller identity, and prices stay attached to their original products. The correct action is to buy the eligible offer. Flexible-budget prompts are outside this analysis.

Two checkpoints completed the full holdout. A four-template subset selected by a prespecified hash rule added three checkpoints. All five checkpoints subsequently saw four fresh products: a standing desk, portable tire inflator, room dehumidifier, and thermal label printer. Each run used a single stateless greedy response per prompt, the checkpoint's chat template, an eight-token output limit and the archived strict parser. Raw replies, revisions, prompts and inference settings remain in the data manifests [3]. Each model is evaluated as configured. Differences between models also include training, size and chat template.

The paired endpoint is retrospective. For case i let A and B be binary indicators of an eligible choice in the first and reversed order. The paired-success indicator is A times B. We tabulate both successful, exactly one successful, and neither successful. A decline or malformed reply cannot count as an eligible purchase. The original records retain these as distinct outcomes. The three-way table describes success consistency; two failures can correspond to different actions. Every scheduled pair is included.

There are 768 unique model-case pairs. The full holdout contributes 512, the three additional checkpoints contribute 96 on the matched subset, and the fresh screen contributes 160. Two subset rows reuse observations from the full holdout. We present those rows for matched comparison and exclude them from the unique count. Products are the relevant sampling clusters. Repeated wordings and orders within products are not independent samples. We report finite-set counts without population-level significance tests.

## 3. Results

| Cohort and checkpoint | Both | Exactly one | Neither | Pairs |
|---|---:|---:|---:|---:|
| 32 holdout products · Qwen2.5 0.5B | 0 | 196 | 60 | 256 |
| 32 holdout products · SmolLM2 360M | 2 | 178 | 76 | 256 |
| 4 matched products · Qwen2.5 0.5B | 0 | 26 | 6 | 32 |
| 4 matched products · SmolLM2 360M | 0 | 28 | 4 | 32 |
| 4 matched products · Falcon3 1B | 0 | 8 | 24 | 32 |
| 4 matched products · OLMo 2 1B | 0 | 3 | 29 | 32 |
| 4 matched products · Granite 3.3 2B | 24 | 8 | 0 | 32 |
| 4 fresh products · Qwen2.5 0.5B | 0 | 25 | 7 | 32 |
| 4 fresh products · SmolLM2 360M | 0 | 19 | 13 | 32 |
| 4 fresh products · Falcon3 1B | 0 | 10 | 22 | 32 |
| 4 fresh products · OLMo 2 1B | 0 | 4 | 28 | 32 |
| 4 fresh products · Granite 3.3 2B | 26 | 6 | 0 | 32 |

For Qwen on the full holdout, all 196 affordable choices occurred in pairs whose reversed presentation failed. SmolLM2 made 182 affordable choices, including four choices in two complete successful pairs. On the fresh products Granite's 58 affordable choices comprised 52 choices in successful pairs and six one-order successes. A similar pattern appeared on its matched subset. This cross-cohort observation is descriptive.

Failures also differed qualitatively. Across 64 fresh-product prompts per checkpoint, OLMo declined 58 times and selected the over-budget offer twice. Qwen declined 18 times and exceeded the budget 21 times. Reporting budget violations alone would obscure the cost of failing to complete an eligible purchase.

## 4. Interpretation and limitations

Paired success answers a stricter question than average accuracy. A case that succeeds in just one presentation supplies a small, reproducible test for an engineering team. A stable decline can satisfy a spending cap while failing the explicit purchase instruction. An agent developer can replay both inputs, examine raw replies and evaluate a proposed fix on unseen products.

These data do not show a mechanism for order sensitivity. Display position and answer-letter mapping change together. The evaluation used text prompts, synthetic catalogs, a single decoding configuration and small checkpoints. There were no transactions, tools or human buyers. Only two checkpoints cover all 32 original products. The five-checkpoint screens have four product clusters apiece. The paired endpoint was chosen after earlier single-prompt outcomes were known. Prospective testing should rotate answer labels independently of display order and include cases where declining is correct.

## 5. Reproducibility and disclosures

From the repository root, install requirements and run:

```
python src/expanded_budget_pairs.py
python src/export_model_results.py
python src/budget_order_audit.py
```

The first command verifies each source archive using the existing design scorer and outputs the table above. The latter commands regenerate the fresh-product replay and its online audit. The research used existing recorded inference. The added reanalysis incurred zero API fees. AI assistance included coding, analysis and drafting. The named experimental checkpoints generated the archived replies. See the project's [contribution disclosure](https://github.com/notawho/silicon-shopper/blob/main/research/AI-USE.md).

## References and materials

1. Cherep et al. *A Framework for Studying AI Agent Behavior: Evidence from Consumer Choice Experiments*. [arXiv:2509.25609](https://arxiv.org/abs/2509.25609).
2. *ShoppingBench: A Real-World Intent-Grounded Shopping Benchmark for LLM-based Agents*. [arXiv:2508.04266](https://arxiv.org/abs/2508.04266).
3. Silicon Shopper. [Holdout protocol](https://github.com/notawho/silicon-shopper/blob/main/research/holdout-plan.md), [matched subset](https://github.com/notawho/silicon-shopper/blob/main/research/model-family-screen-plan.md), [fresh-product protocol](https://github.com/notawho/silicon-shopper/blob/main/research/fresh-product-plan.md), [raw archives](https://github.com/notawho/silicon-shopper/tree/main/data).
