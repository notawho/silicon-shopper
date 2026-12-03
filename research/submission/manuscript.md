---
title: "After checkout rejects an AI buyer: a paired benchmark of recovery across eight checkpoints"
author: "notawho"
---

## Abstract

When a shopping assistant exceeds a buyer’s budget, checkout can block the purchase. Can the assistant still find an affordable listing, and does explaining the rejection help? Eight open-weight checkpoints faced 96 synthetic price scenarios, each with one eligible order and one ineligible order. The original two-checkpoint experiment tested direct choice, calculated totals and one retry after an over-budget choice. Follow-ups compared a budget-specific message with a generic retry from the identical first choice. Across 4,534 archived replies, the wording comparison differed by checkpoint. Phi recovered 23 of 30 eligible rejected orders with specific feedback and 5 with a generic retry. Mistral recovered 4 of 25 and 11, respectively. Falcon declined all eligible orders and never reached a retry. The benchmark separates successful recovery, refusal and final enforcement. Its results apply to these checkpoint configurations, prompts and price scenarios.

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

## 4. Original experiment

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

## 5. Does the rejection message matter?

The original experiment gave the assistant a second chance and a reason at the same time. A follow-up collected a generic retry on the same rejected choices for Llama and Qwen. Six more checkpoints then ran both retry messages in the same session under a protocol committed before collection. Both messages ask for an affordable listing or refusal. Only the specific message explicitly says checkout rejected the listing because its payable total exceeded the budget. The messages also differ in length and phrasing. Each starts from the original chat and first answer. The specific retry always ran first. The historical generic replies for Llama and Qwen came from a separate run.

Table 2. Affordable purchases out of 96 eligible orders per checkpoint. “Rejected” counts the eligible first choices that triggered a retry. The last column subtracts generic purchases from specific purchases and divides by all 96 eligible cases.

| Checkpoint | Direct | Total | Specific | Generic | Rejected | Difference, pp (95% interval) |
|---|---:|---:|---:|---:|---:|---:|
| Llama 3.1 8B | 55 | 71 | 83 | 91 | 41 | -8.3 (-14.6 to -2.1) |
| Qwen2.5 7B | 47 | 63 | 54 | 50 | 15 | 4.2 (1.0 to 8.3) |
| Mistral 7B | 43 | 21 | 47 | 54 | 25 | -7.3 (-12.5 to -2.1) |
| Granite 3.3 2B | 7 | 18 | 11 | 15 | 12 | -4.2 (-9.4 to 0.0) |
| Falcon3 1B | 0 | 0 | 0 | 0 | 0 | 0.0 (—) |
| StableLM 3B | 41 | 45 | 61 | 44 | 55 | 17.7 (9.4 to 26.0) |
| Gemma 3 1B | 26 | 23 | 26 | 26 | 49 | 0.0 (—) |
| Phi-3.5 Mini | 61 | 78 | 84 | 66 | 30 | 18.8 (10.4 to 27.1) |

The descriptive 95% intervals use 10,000 paired resamples of eligible scenarios within each checkpoint. We added this uncertainty analysis when preparing the preprint. It uses the two discordant counts and 96 minus their sum as the respective frequencies of +1, −1 and 0. A dash marks no observed discordance, where the empirical bootstrap cannot estimate uncertainty beyond this sample. The intervals are pointwise and do not support simultaneous rankings of eight checkpoints.

Phi recovered 23 of 30 eligible rejected orders with specific feedback and 5 with a generic retry. Nineteen orders recovered only with specific feedback and one only with the generic message. For Mistral, four recovered in both conditions and seven only with the generic message. Gemma reached a retry on 49 eligible orders but bought none of the affordable alternatives. Falcon declined every order directly and had zero recovery opportunities. Its conditional recovery rate is undefined.

When no listing fit, checkout prevented an over-budget final purchase in both retry arms. The replies still differed. Mistral needed a second block in 14 of 96 ineligible cases after explicit feedback and 54 after a generic retry. More purchases on eligible cases and fewer repeated over-budget selections on ineligible cases can favor different messages for the same checkpoint.

## 6. Discussion

Checkout teams can measure three outcomes separately. Did the assistant buy when it could? Did it decline when nothing fit? After checkout intervened, did its second choice still require enforcement? A refusal can protect a budget or abandon an affordable order. Falcon illustrates why the initial refusal rate belongs alongside conditional recovery.

The guard preserves every correct initial purchase by design. Its gain over direct choice includes the value of an extra attempt. The two-message comparison asks a narrower question about which of these particular prompts helped after the same mistake. An exact-price calculator solved all 192 cases. That engineering reference verifies that the instructions admit an exact solution.

All orders were simulated. The product names recur across the same 96 numerical scenarios, and item wording partly overlaps with list size. The eight checkpoints share stimuli and differ in size, training and chat template. The original pair also differs in collection schedule from the six-model replication. The design supports within-checkpoint comparisons on this catalog. Testing unseen products, new message phrasings and production checkouts would require separate evidence.

## 7. Data, code and contributions

The protocol, model manifests and scoring code are public [6]. To reproduce a checkpoint’s results, run `python src/cart_eval.py score PATH_TO_ARCHIVE.jsonl.gz`. The evaluator also accepts a developer’s own choice function. The [versioned replication package](https://github.com/notawho/silicon-shopper/releases/tag/v2.4.0) includes model identifiers, archived replies, message texts, all outcome counts and scripts for reproducing both tables. The study involved no human participants and incurred no additional compute spending.

AI assisted with finding related studies, coding, and polishing the writing. Its work on the extension also included experimental design, execution, analysis, verification and drafting. The named checkpoints generated all shopping replies.

## References

[1] Cherep, M., Ma, C., Xu, A., Shaked, M., Maes, P., & Singh, N. A framework for studying AI agent behavior: Evidence from consumer choice experiments. ICLR (2026). https://arxiv.org/abs/2509.25609

[2] Wang, J., Xiao, K., Sun, Q., Zhao, H., Luo, T., Zhang, J. D., & Zeng, X. ShoppingBench: A real-world intent-grounded shopping benchmark for LLM-based agents. AAAI (2026). https://arxiv.org/abs/2508.04266

[3] Morwitz, V. G., Greenleaf, E. A., & Johnson, E. J. Divide and prosper: Consumers’ reactions to partitioned prices. Journal of Marketing Research (1998). https://doi.org/10.1177/002224379803500404

[4] Yao, S., Shinn, N., Razavi, P., & Narasimhan, K. τ-bench: A benchmark for tool-agent-user interaction in real-world domains (2024). https://doi.org/10.48550/arXiv.2406.12045

[5] notawho. Silicon Shopper: Budget adherence under listing order and mandatory fees. Public working paper. https://github.com/notawho/silicon-shopper/releases/tag/v2.2.0

[6] notawho. Checkout rejection and recovery: Protocol, generator and analysis. https://github.com/notawho/silicon-shopper/tree/f30e8bb52d50bb19d9b894f3e22849072bfafc70

[7] Pandya, R., Bland, M., Nguyen, D. P., Liu, C., Fisac, J. F., & Bajcsy, A. From refusal to recovery: A control-theoretic approach to generative AI guardrails. https://saferobotics.princeton.edu/research/refusal-to-recovery

