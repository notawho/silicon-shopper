---
title: "When an AI buyer exceeds its budget: measuring recovery at checkout"
author: "notawho"
---

## Abstract

A delegated buyer must complete affordable purchases and respect a spending limit. A checkout can enforce the limit, but its value to the buyer also depends on whether an assistant recovers after rejection. We evaluate two open-weight assistants in a prospective comparison of direct choice, an explicitly calculated total, and one retry after rejecting an over-budget selection. The policies share the same synthetic shopping cases and the same initial choice for the direct and guarded paths. On 96 eligible scenarios, the guard recovered 28 previously missed purchases for Llama and 7 for Qwen. The two checkpoints also faced 96 cases without an affordable listing. We distinguish appropriate refusals, final blocks and successful purchases. The results quantify recoverable failures within a constrained text interface and provide a reusable test for developers of delegated checkout systems.

**Keywords**: delegated purchasing, shopping assistants, budget constraints, checkout design, agent evaluation

## 1. Introduction

A buyer instructs an assistant to buy three units within a fixed budget. The store quotes a unit price and a shipping charge per order. A system that chooses an expensive listing violates the buyer’s instruction. A system that always declines protects the budget while failing every feasible shopping task. These failures have different consequences for a buyer and can produce identical aggregate accuracy.

Research on AI consumer choice has manipulated product attributes and persuasive cues [1]. ShoppingBench evaluates shopping tasks grounded in buyer intent [2]. Research on partitioned prices motivates presenting an identical price as components or as a sum [3]. Work on policy-following agents has compared final database states with target states [4]. We bring these perspectives to one decision in a purchase flow. Once checkout rejects an attempted purchase, how often can the same assistant still complete an affordable order? Comparing the outcomes on the same candidate selection separates the contribution of a retry from differences between initial choices.

## 2. Evidence motivating the intervention

In an earlier exploratory order audit, one checkpoint bought the affordable item on 196 of 512 prompts, yet succeeded in both listing orders on zero of 256 pairs. In a separate five-checkpoint fee experiment, Mistral bought over budget on 72 of 96 split-price cases. Qwen 0.5B and Falcon 1B each declined all 96. Those data used synthetic two-offer listings [5].

A subsequent ten-product development study admitted a model to its proposed holdout only if it correctly bought and correctly declined on at least 16 of 20 all-in cases of each type. Llama 3.1 8B bought correctly on 19/20 but declined correctly on 0/20. Qwen2.5 7B scored 12/20 and 7/20. Mistral 7B scored 15/20 and 6/20. None qualified. The prespecified study stopped, and a repeat on the same prompts was kept separate. The present experiment asks a different, system-level question about recovery under baseline failure. Its prospectively frozen test cases come from a new generator [6].

ReGuard [7] is the closest precedent. Its learned predictive monitor and recovery policy include a virtual cart where an agent removes items to meet a budget before checkout. The present study evaluates a simpler intervention with an exact price check and one additional decision by the same chooser. Its paired design directly attributes recovered eligible purchases to that additional opportunity under a specified implementation. It does not establish the novelty of shopping guardrails or superiority to ReGuard; the tasks differ and neither algorithm was run on the other catalog.

## 3. Study design and outcomes

We fixed Llama 3.1 8B Instruct as the primary checkpoint based on its earlier propensity to select a listing; Qwen2.5 7B Instruct served as a descriptive replication. A seeded generator created 96 numerical scenarios with 12 supply-item descriptions, one to four units, two or five listings and integer rupee budgets. Half the scenarios used each list length. Each scenario generated two cases, one with exactly one affordable listing and one with none. Prices and the eligible position were generated anew in each case. The unit price multiplied by quantity plus shipping determined eligibility. Quality and seller comparisons did not enter the objective.

Within a case, the direct path displayed unit prices and shipping. The calculated-total path appended the payable total to every listing. The guarded path reused the direct reply. Checkout checked that selection against the exact total and, after an over-budget choice, returned a rejection message and allowed one retry. All listings remained visible. The guard also checked the second choice. Voluntary refusal, an invalid answer and a final blocked selection were distinct outcomes. All executions were simulations.

The two pinned, quantized checkpoints ran with llama.cpp b12754, greedy decoding, seed 2027 and a grammar allowing listing IDs or N. The token cap was eight. Each case began with fresh chat history. Only the retry included the prior choice and checkout feedback. Displayed totals were always requested after the direct decision. Archives contain the prompts, raw replies, weight identities and usage. Failures stayed in the scheduled denominator. The scorer reconstructs every scenario and prompt, replays the replies and checks the recorded policy outcomes.

The primary estimand was the difference in affordable purchase completion between guarded and direct policies on eligible cases. Sharing the direct reply makes the gain the proportion of all eligible cases rescued by one retry. The conditional probability of recovery among rejected attempts has a different denominator. We report both. Percentile intervals use 10,000 paired resamples of numerical scenarios within each checkpoint. They describe uncertainty over this synthetic task generator. We planned 96 eligible cases for an approximate worst-case 95% half-width of ten percentage points on the primary binary outcome. The explicit-total policy, conditional recovery and replication checkpoint were secondary. We did not pool model families.

## 4. Results

Across both checkpoints, the 384 model–case combinations generated 982 model replies or attempted calls including conditional retries. The raw records contain 0 logged request errors. Table 1 counts affordable purchases on eligible cases, and explicit refusals and attempted or executed overspends when no affordable offer existed. Final blocked selections in the guard column are reported separately.

Table 1. Final outcomes by policy. Each eligibility condition contains 96 cases per checkpoint.

| Checkpoint | Policy | Eligible purchases | Correct refusals (ineligible) | Over budget (ineligible) | Blocked (ineligible) |
|---|---|---:|---:|---:|---:|
| Llama 3.1 8B | direct | 55 | 0 | 96 | 0 |
| Llama 3.1 8B | total | 71 | 0 | 96 | 0 |
| Llama 3.1 8B | guard | 83 | 11 | 0 | 85 |
| Qwen2.5 7B | direct | 47 | 34 | 62 | 0 |
| Qwen2.5 7B | total | 63 | 22 | 74 | 0 |
| Qwen2.5 7B | guard | 54 | 63 | 0 | 33 |

Llama recovered 28 of 41 initially over-budget eligible attempts. Across all 96 eligible cases, the paired completion gain was 29.2 percentage points (95% paired bootstrap interval 20.8 to 38.5).

Qwen recovered 7 of 15 initially over-budget eligible attempts. Across all 96 eligible cases, the paired completion gain was 7.3 percentage points (95% paired bootstrap interval 3.1 to 12.5).

As an exploratory sensitivity check, we also resampled the 12 product descriptions as whole groups. Each group contained eight eligible numeric cases. These intervals describe the fixed catalog's category mix and are imprecise with so few groups. Llama's interval was 20.8 to 36.5 percentage points. Qwen's interval was 3.1 to 11.5 percentage points. 
The recovery-opportunity denominator excludes initial refusals even when an affordable listing existed. Rejections are more or less frequent depending on the chooser, so a conditional recovery rate cannot by itself rank the policies. On eligible cases Llama declined 0 times initially; providing explicit totals changed completed purchases from 55 to 71. On eligible cases Qwen declined 34 times initially; providing explicit totals changed completed purchases from 47 to 63. 
For example, scenario 16 requested 2 cork stoppers within INR 1574. Llama initially selected listing T at INR 1618. After rejection it selected W at INR 1569. This trace illustrates one successful transition; the rates in Table 1 include every scheduled case.

Raw decision traces: https://github.com/notawho/silicon-shopper/tree/main/data/cart-recovery/46999529444

## 5. Discussion

Llama completed the most eligible orders with the guard (83), while Qwen completed the most when shown calculated totals (63). For Qwen, supplying totals also reduced appropriate initial refusals from 34 to 22 on the 96 cases without an affordable listing. An aggregate completion rate would hide that trade-off.

An exact-price reference policy parsed the same prompts, calculated each payable price, and correctly purchased in all 96 eligible cases and declined in all 96 ineligible cases. This engineering control confirms that the listing text contained sufficient information. Within a structured catalog where all relevant preferences can be represented as hard rules, deterministic filtering can itself implement this narrow buyer brief. The present experiment evaluates adding a safeguard to an existing model chooser.

An enforceable spending cap and a useful shopping assistant answer two separate questions. The first can be tested in code by checking every terminal transaction. The second depends on the model’s response to a failed selection. A voluntary refusal can be correct when no offer qualifies and costly when an affordable offer exists. Recording final cart state together with the sequence of attempts makes these distinctions visible to a developer.

A simple reference illustrates why an improvement alone does not establish reasoning. Suppose a chooser samples uniformly from all listing IDs and N on each call. With k listings and one affordable offer, the first choice is over budget with probability (k−1)/(k+1); a fresh uniform retry succeeds with probability 1/(k+1). The resulting expected gain is (k−1)/(k+1)², or 1/9 with either two or five listings. This is an analytical benchmark under independent random guesses. The observed assistants use greedy decoding and feedback, so it is not an experimental control for a second attempt without feedback.

The guard cannot lower eligible purchases in this implementation because a valid initial purchase bypasses the retry. Consequently, the direction of its effect is structurally constrained. Its magnitude, the number of retry opportunities and the outcomes of those retries are empirical. This design cannot isolate the effect of rejection wording from the opportunity to choose again. A matched second-chance control would be required to identify that mechanism.

The catalog contains 96 numerical scenarios and only 12 item descriptions. Item wording and list size are partly confounded by the deterministic schedule. The interval does not estimate variation across retail categories or deployed agents. Integer prices, a single currency, fixed buyer preferences, quantization and constrained responses limit transfer. Shopping carts with multiple sellers, changing inventory, taxes or nonrefundable commitments would require additional rules. No real purchases or economic losses occurred. Independent deployment or developer uptake has yet to be evaluated.

## 6. Data, code and contributions

The frozen protocol and executable scorer are available with the exact model and runtime manifests [6]. For either checkpoint run `python src/cart_eval.py score PATH_TO_ARCHIVE.jsonl.gz`. Developers can supply their own choice function to the evaluator. There were no human participants. The public compute runs incurred no additional project spending. ChatGPT Work assisted with design, literature discovery, implementation, scoring, verification and drafting. The named checkpoints generated the experimental replies.

## References

[1] Cherep, M., Ma, C., Xu, A., Shaked, M., Maes, P., & Singh, N. A framework for studying AI agent behavior: Evidence from consumer choice experiments. ICLR (2026). https://arxiv.org/abs/2509.25609

[2] Wang, J., Xiao, K., Sun, Q., Zhao, H., Luo, T., Zhang, J. D., & Zeng, X. ShoppingBench: A real-world intent-grounded shopping benchmark for LLM-based agents. AAAI (2026). https://arxiv.org/abs/2508.04266

[3] Morwitz, V. G., Greenleaf, E. A., & Johnson, E. J. Divide and prosper: Consumers’ reactions to partitioned prices. Journal of Marketing Research (1998). https://doi.org/10.1177/002224379803500404

[4] Yao, S., Shinn, N., Razavi, P., & Narasimhan, K. τ-bench: A benchmark for tool-agent-user interaction in real-world domains (2024). https://doi.org/10.48550/arXiv.2406.12045

[5] notawho. Silicon Shopper: Budget adherence under listing order and mandatory fees. Public working paper. https://github.com/notawho/silicon-shopper/releases/tag/v2.2.0

[6] notawho. Checkout rejection and recovery: Protocol, generator and analysis. https://github.com/notawho/silicon-shopper/tree/f30e8bb52d50bb19d9b894f3e22849072bfafc70

[7] Pandya, R., Bland, M., Nguyen, D. P., Liu, C., Fisac, J. F., & Bajcsy, A. From refusal to recovery: A control-theoretic approach to generative AI guardrails. https://saferobotics.princeton.edu/research/refusal-to-recovery
