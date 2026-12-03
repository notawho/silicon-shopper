# Does explaining a checkout rejection help?

The original paper compared an assistant’s first choice with the result after checkout explained that the listing was over budget and allowed a retry. That design could measure recovery, but could not separate the feedback from a second opportunity. In this follow-up, both checkpoints saw their original first choice in the same chat history and received a generic request to choose again. The generic message still mentioned affordability and the option to decline.

| Outcome | Llama 3.1 8B | Qwen2.5 7B |
|---|---:|---:|
| Initially rejected cases with an affordable alternative | 41 | 15 |
| Recovered with specific feedback | 28 | 7 |
| Recovered with the generic prompt | 36 | 3 |
| Recovered only with specific feedback | 1 | 4 |
| Recovered only with the generic prompt | 9 | 0 |
| Specific minus generic completion, percentage points across all 96 affordable cases | −8.3 | +4.2 |
| Explicit refusals after specific feedback when nothing was affordable | 11/96 | 29/62 |
| Explicit refusals after the generic prompt when nothing was affordable | 8/96 | 9/62 |

The generic prompt recovered more affordable orders for Llama. Specific feedback recovered more for Qwen and prompted more explicit refusals from both models when nothing qualified. The refusal denominators above include only cases that triggered a retry. The sample contains only 15 eligible Qwen retries. The two feedback arms ran at different times, and the original arm had already been inspected before this control was specified. These are paired observations on the tested histories, with limited evidence about other agents or wording.

The new run produced 214 replies, consumed 36,091 reported tokens and logged zero request errors. The scorer matched every triggered case to its original chat, verified the weights and checked for missing or duplicate replies. To reproduce a result, run `python src/analyze_neutral_retry.py data/cart-recovery/46999529444/llama8-cart.jsonl.gz data/neutral-retry/47083004532/llama8-neutral.jsonl.gz`. Substitute qwen7 for the other model.

[Protocol](neutral-retry-protocol.md) · [Raw replies](../data/neutral-retry/47083004532/) · [Original two-checkpoint paper](https://github.com/notawho/silicon-shopper/releases/tag/v2.3.0)
