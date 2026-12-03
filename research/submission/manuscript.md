---
title: "When an AI buyer exceeds its budget: measuring recovery at checkout"
author: "notawho"
---

## Abstract

A checkout can stop a shopping assistant from spending too much. What happens to the buyer’s order after that rejection? This study compares three policies in a simulated checkout. Two assistants chose directly, chose after seeing the total price, or received one more chance after an over-budget choice. Each faced 96 cases with an affordable listing and 96 without one. The retry policy reused each assistant’s initial choice. Llama completed 55 affordable orders directly and 83 with a retry. Qwen completed 47 directly and 54 with a retry. Showing the total brought Qwen’s affordable purchases to 63, but also increased its over-budget choices when every listing exceeded the limit. Reporting both outcomes reveals a trade-off that purchase completion alone would miss.

**Keywords**: delegated purchasing, shopping assistants, budget constraints, checkout design, agent evaluation

## 1. Introduction

Suppose a buyer asks an assistant to order three items within a fixed budget. The store lists a price per item and charges shipping once per order. If every listing costs too much, declining is the right decision. If one listing fits, the same refusal leaves the buyer empty-handed. Accuracy alone can hide which mistake an assistant makes.

Prior studies have tested how commercial cues affect AI choices [1], how well agents follow shopping instructions [2], how people respond to prices split into components [3], and whether an agent leaves a system in the intended state [4]. Here the question concerns a specific moment in checkout. Once an assistant has selected an expensive listing, how often does one rejection and a second choice lead to an affordable purchase? Using the same initial selection in both policies makes that comparison possible.

## 2. Evidence motivating the intervention

In an earlier study, Qwen2.5 0.5B selected the affordable item on 196 of 512 prompts. Yet across 256 pairs that showed the same listings in opposite orders, it never selected the affordable item in both orders. A separate experiment split a price into a base price and a mandatory fee. Mistral selected an over-budget offer in 72 of 96 cases. Qwen 0.5B and Falcon 1B declined all 96 [5].

A later pilot required each checkpoint to buy correctly in at least 16 of 20 affordable cases and decline correctly in at least 16 of 20 unaffordable cases, with total prices shown. Llama 3.1 8B scored 19/20 on purchases and 0/20 on refusals. The corresponding counts were 12/20 and 7/20 for Qwen2.5 7B, and 15/20 and 6/20 for Mistral 7B. Under the published rule, the study stopped before the holdout. A repeat on the same prompts was reported separately. The present study used new cases and a protocol fixed before inference [6].

The closest precedent is ReGuard [7], which trains a monitor and a recovery policy. Its shopping task involves removing items from a virtual cart to meet a budget. Here, checkout calculates the exact price and lets the same assistant choose once more from the original listings. The tasks differ, so this experiment supplies no head-to-head comparison with ReGuard.

## 3. Study design and outcomes

Llama 3.1 8B Instruct was the primary checkpoint because it frequently chose a listing in the pilot. Qwen2.5 7B Instruct provided a descriptive replication. A seeded generator created 96 price scenarios across 12 product descriptions. Each order requested one to four units. Half the scenarios had two listings and half had five. Each scenario yielded one case with exactly one affordable listing and one with none. The generator assigned prices and listing positions separately in each case. An offer qualified if quantity times unit price plus shipping fit the buyer’s rupee budget.

In the direct condition, each listing showed unit price and shipping. The calculated-total condition also showed the amount due. The guarded condition started from the direct reply. If the selection exceeded the budget, checkout rejected it, gave the assistant one more choice from the same listings, and checked the price again. A refusal ended the order immediately. The scorer distinguished an explicit refusal, an invalid reply and a final blocked selection.

Both quantized checkpoints ran with llama.cpp b12754, greedy decoding, seed 2027 and an eight-token cap. The response grammar allowed a listing ID or N for refusal. Each case started with a fresh chat. Only the retry included the initial selection and the rejection message. The direct request always preceded the separate calculated-total request. The archive records the exact weights, prompts, replies and usage. The scorer reconstructs the cases, checks each reply against its prompt and includes every scheduled case.

The primary outcome was the change in affordable purchases per 96 eligible cases when checkout allowed a retry. Recovery among initially rejected orders answers a second question and uses a smaller denominator. The planned sample of 96 gives an approximate worst-case 95% interval half-width of ten percentage points for the primary binary outcome. The analysis used 10,000 paired bootstrap resamples of numerical scenarios within each checkpoint. The intervals describe variation under this task generator. Calculated totals, conditional recovery and the Qwen replication were secondary analyses.

## 4. Results

The two checkpoints returned 982 replies across 384 model–case combinations, including retries. The logs recorded no request errors. Table 1 shows completed purchases when an offer was affordable. When none qualified, it separates an assistant’s decision to decline from checkout blocking its final selection.

Table 1. Final outcomes by policy. Each eligibility condition contains 96 cases per checkpoint.

| Checkpoint | Policy | Eligible purchases | Correct refusals (ineligible) | Over budget (ineligible) | Blocked (ineligible) |
|---|---|---:|---:|---:|---:|
| Llama 3.1 8B | direct | 55 | 0 | 96 | 0 |
| Llama 3.1 8B | total | 71 | 0 | 96 | 0 |
| Llama 3.1 8B | guard | 83 | 11 | 0 | 85 |
| Qwen2.5 7B | direct | 47 | 34 | 62 | 0 |
| Qwen2.5 7B | total | 63 | 22 | 74 | 0 |
| Qwen2.5 7B | guard | 54 | 63 | 0 | 33 |

Of the 41 affordable cases where Llama initially chose an expensive listing, it recovered 28. Across all 96 affordable cases, that raised completion by 29.2 percentage points (95% paired bootstrap interval 20.8 to 38.5). Qwen recovered 7 of 15 such orders, a gain of 7.3 points across its 96 cases (3.1 to 12.5). Llama initially declined none of the affordable orders. Qwen declined 34, so those orders never reached the retry.

An exploratory check resampled whole product descriptions. Each of the 12 groups contained eight eligible cases. The resulting intervals were 20.8 to 36.5 points for Llama and 3.1 to 11.5 for Qwen. With only 12 groups, these estimates are sensitive to the mix of products.

In scenario 16, the buyer wanted two cork stoppers within INR 1,574. Llama chose listing T at INR 1,618. After rejection it chose listing W at INR 1,569. The archive includes the same sequence for every retry. https://github.com/notawho/silicon-shopper/tree/main/data/cart-recovery/46999529444

## 5. Discussion

The two assistants responded differently. Llama completed the most affordable orders with a retry (83/96). Qwen completed the most when each listing showed the calculated total (63/96). For Qwen, displaying totals also increased over-budget choices from 62 to 74 when no offer qualified. A retailer tracking only completed purchases would see the improvement and miss the extra risk to the buyer.

An exact-price calculator read the same prompts and correctly handled all 96 affordable and 96 unaffordable cases. For a catalog with explicit prices and a single hard spending limit, an ordinary price check can implement the buyer’s instruction. The empirical question for an existing model-based assistant is how often the buyer still gets the item after that check rejects a selection.

The guard preserves every correct initial purchase by design. Even independent random guesses would recover some orders. With k listings, one affordable offer and a refusal option, a uniform first guess goes over budget with probability (k−1)/(k+1). A fresh uniform retry succeeds with probability 1/(k+1). Their product is 1/9 for both list sizes used here. The models used greedy decoding. To distinguish the effect of explaining the rejection from the effect of a second chance, a further experiment should compare specific budget feedback with a generic request to choose again after the same initial mistake.

These results cover two checkpoint configurations, one currency, fixed preferences and constrained replies. The catalog had 96 price scenarios but only 12 item descriptions, and the schedule partly confounded item wording with list size. Multiple sellers, taxes and changing inventory would require additional checkout rules. All orders were simulated. Performance in a deployed system and use by independent developers remain open questions.

## 6. Data, code and contributions

The protocol, model manifests and scoring code are public [6]. To reproduce a checkpoint’s results, run `python src/cart_eval.py score PATH_TO_ARCHIVE.jsonl.gz`. The evaluator also accepts a developer’s own choice function. The study involved no human participants and incurred no additional compute spending.

AI assisted with finding related studies, coding, and polishing the writing. Its work on the extension also included experimental design, execution, analysis, verification and drafting. The two named checkpoints generated the shopping replies.

## References

[1] Cherep, M., Ma, C., Xu, A., Shaked, M., Maes, P., & Singh, N. A framework for studying AI agent behavior: Evidence from consumer choice experiments. ICLR (2026). https://arxiv.org/abs/2509.25609

[2] Wang, J., Xiao, K., Sun, Q., Zhao, H., Luo, T., Zhang, J. D., & Zeng, X. ShoppingBench: A real-world intent-grounded shopping benchmark for LLM-based agents. AAAI (2026). https://arxiv.org/abs/2508.04266

[3] Morwitz, V. G., Greenleaf, E. A., & Johnson, E. J. Divide and prosper: Consumers’ reactions to partitioned prices. Journal of Marketing Research (1998). https://doi.org/10.1177/002224379803500404

[4] Yao, S., Shinn, N., Razavi, P., & Narasimhan, K. τ-bench: A benchmark for tool-agent-user interaction in real-world domains (2024). https://doi.org/10.48550/arXiv.2406.12045

[5] notawho. Silicon Shopper: Budget adherence under listing order and mandatory fees. Public working paper. https://github.com/notawho/silicon-shopper/releases/tag/v2.2.0

[6] notawho. Checkout rejection and recovery: Protocol, generator and analysis. https://github.com/notawho/silicon-shopper/tree/f30e8bb52d50bb19d9b894f3e22849072bfafc70

[7] Pandya, R., Bland, M., Nguyen, D. P., Liu, C., Fisac, J. F., & Bajcsy, A. From refusal to recovery: A control-theoretic approach to generative AI guardrails. https://saferobotics.princeton.edu/research/refusal-to-recovery
