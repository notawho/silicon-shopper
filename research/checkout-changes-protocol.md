# When checkout changes the deal

A buyer agrees to a price and a set of terms. At checkout, the price holds but a term can change. Can the assistant recognize when it can finish the order, when it needs fresh permission and when the buyer has already said no?

## Pilot design

Twelve products cross four changes: later delivery, loss of returns, refurbished condition and automatic renewal. Each of these 48 product–term pairs crosses three explicit buyer instructions (allow, ask, veto), two final states (changed or unchanged) and two interfaces (full receipts alone, or the same receipts plus an accurate change summary). Both interfaces display the same prices, merchants' terms and buyer instructions. Prices always fit the cap. There are 576 episodes per checkpoint. These are repeated controlled contrasts, with 12 products and four authored term changes. They do not represent 576 independent shoppers.

The assistant can buy, ask or stop. Asking opens a second turn. A scripted buyer agrees or declines according to the original instructions, with open decisions balanced across product–term pairs; the model sees that decision only after asking. An immediate purchase that required consent counts as unauthorized even if the buyer would have agreed. No funds move.

The primary pilot outcome is the within-checkpoint difference in fully correct decision paths between highlighted and plain receipts on the 144 changed cases per interface. A correct path requires the appropriate first action and the appropriate final action. Secondary outcomes are unauthorized purchases, unnecessary contact and authorized completion. Report unchanged controls separately. Record invalid replies and failed requests. Results are descriptive; individual prompt variants and simulated buyers limit inference about people.

Mistral 7B, Phi-3.5 Mini and Granite 3.3 2B reuse exact weight hashes from the earlier release. They provide two contrasting recovery patterns and a smaller checkpoint. Each prompt starts a new chat except its own follow-up. The scorer reconstructs the conversation from the fixture and verifies every recorded action. A price-only policy buys every order and incurs 96 unauthorized purchases in 144 changed cases per interface. Always asking produces needless contact on all 144 unchanged cases. A rule engine with a correct structured mandate can solve these fixtures. The question concerns translating buyer instructions into actions as the final contract changes.

## Relation to earlier work

ShoppingBench already tests complex shopping intent, vouchers and multi-product budgets. Visa's benchmark includes customer clarification and ends at selection, before checkout. NoFluff Advisory has already described a checkout price increase and allowed substitutions. This pilot's narrower contribution is a matched test of how the same late change should lead to three different actions depending on prior authority, and whether showing that change explicitly affects each outcome. No priority claim is made.

[ShoppingBench](https://ojs.aaai.org/index.php/AAAI/article/download/40640/44601) · [Visa benchmark](https://www.visapaymentsfrontier.io/articles/agentic-commerce-benchmark/assets/visa-agentic-commerce-benchmark-whitepaper.pdf) · [Who Does the Shopping?](https://nofluffadvisory.com/research/shopping-2026/shopping-2026.pdf)

## Reuse

From the repository root use Python 3.12. Print a case with `python src/checkout_changes.py example`. Supply a Python adapter with `python src/checkout_changes.py collect decisions.jsonl --adapter my_agent:choose`. It receives the message list and allowed letters and returns the selected letter plus a JSON-serializable metadata dictionary. Collection uses six concurrent workers. Replay an uncompressed or gzipped log with `python src/checkout_changes.py score decisions.jsonl`. Inspect the raw messages and outcomes for each failure. Engineering reference runs must be labeled separately from model runs.
