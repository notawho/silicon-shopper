# Where an agentic commerce audit might be useful

**1 December 2026**

The original Silicon Shopper pilot recorded two different effects on choice. In both framings one model selected the first option in 58 of 60 no-label trials. A displayed stock warning changed the share going to the focal option even after weighting first and second position equally. Those results provide test fixtures for preference and order sensitivity. They contain no evidence about completed checkout, retailer losses or purchasing intent.

## The market around the problem

| Existing work or product | What teams can do today | Possible opening |
|---|---|---|
| Shopify Catalog and OpenAI product feeds | Send structured prices, availability and seller context to supported surfaces. [Shopify](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/products) · [OpenAI](https://developers.openai.com/commerce/specs) | Compare a storefront’s source of truth, feed and agent-visible values using controlled fixtures. |
| Google Universal Commerce Protocol | Connect product and transaction workflows to Google surfaces through an open protocol. [Google UCP](https://developers.google.com/universal-commerce-protocol) | Add tests for stale fields and required constraint checks at integration boundaries. |
| Evertune Shopping Intelligence | Monitor when products and retailers appear in sampled shopping recommendations and how they compare with competitors. [Evertune shopping intelligence](https://www.evertune.ai/platform/shopping-intelligence) | Investigate whether choice errors can be traced to stale metadata, display order or message interpretation after discovery. |
| ABxLab, EComAgentBench and Visa’s benchmark | Run or consult broad controlled-choice and end-to-end shopping evaluations. [ABxLab](https://abxlab.media.mit.edu/) · [EComAgentBench](https://aclanthology.org/2026.emnlp-industry.61/) · [Visa](https://investor.visa.com/news/news-details/2026/Visa-Releases-First-of-Its-Kind-Industry-Benchmark-for-AI-Shopping-Almost-Half-of-Test-Runs-Fail/default.aspx) | Translate a known failure into an incident report, product-level regression fixture and one actionable change. |
| Promptfoo, Braintrust and internal QA | Evaluate prompt changes, models and task outcomes with configurable assertions and trace inspection. [Promptfoo](https://www.promptfoo.dev/docs/intro/) · [Braintrust](https://www.braintrust.dev/docs) | Add commerce-specific fixtures and plug into existing testing systems. Generic evaluators are strong substitutes. |

## Three bets worth testing

1. **Checkout regression pack for agent builders.** Target a product or QA engineer at a shopping assistant with a product selector already deployed. Their current workflow likely mixes test carts, prompt evaluation and crash triage. Start with a deterministic budget checker and matched prompt mutations. Give the engineer a reproduction case and estimate the time saved in diagnosis. A fixture pack that fits an existing runner is easier to try than a new platform.
2. **Feed fidelity audit for catalog teams.** Start with product feeds that carry explicit price, stock and dispatch promises. Compare 20–50 SKUs across the merchant feed, storefront and a permitted integration or sandbox. Return a discrepancy with a proposed owner and remediation. The main uncertainty is whether merchants can observe and fix errors at this point or the platform already surfaces them. Discovery rankings and actual conversion would require separate measurement.
3. **Preference verification at purchase.** Prototype a verifier that blocks an over-budget cart or waits for clarification when a mandatory field is missing. Test whether the failure rate falls without increasing legitimate declines, confirmation burden or latency. Wallet or assistant platforms could absorb the feature. Test through reuse in an existing workflow before considering a standalone consumer app.

## What would count as demand

Ask ten store or agent operators for a recent incident involving wrong price, out-of-stock selection or a missed user requirement. Record how often it occurred, who investigated it, what evidence they had and what it cost to resolve. Ask for permission to use a redacted fixture or sandbox catalog. A stronger signal than stated enthusiasm is seeing a team put a fixture into CI, give a named engineer time to reproduce an incident, or allocate a specific budget to a scoped paid pilot. Treat pricing suggestions as hypotheses until a buyer commits.

A practical first test is to reproduce one real incident on a partner’s approved fixture, run an ordinary evaluation tool as the baseline, and measure what the commerce-specific checks add. Pass criteria can be a reproducible failure, a useful verified fix and a second incident the team can test independently. Keep customer-discovery conversations distinct from any study intended to publish participant data.
