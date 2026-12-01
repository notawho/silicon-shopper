# Methods and reproducibility review

This review checks the analysis through a second implementation and documents issues that remain open to an external researcher. It is part of the AI-assisted work and has no independent human sign-off.

| Issue | Verification and interpretation |
|---|---|
| Archive denominator and exclusions | The source has 960 unique trial-by-framing keys, 1,014 logged attempts and 956 gradable outcomes. The replay matches decoded trial keys to raw response text. HTTP-level attempts and original provider metadata have incomplete coverage. |
| Historical anchoring uncertainty | A regression test forces a duplicated cluster into an artificial resample and verifies that its weight changes the mean. The original point estimate survives. The new intervals preserve cluster multiplicity. |
| Historical scarcity order | The aggregate estimate uses two randomized condition groups. The order-stratified check gives both positions equal weight. The original warning bundled an inventory count with an urgency phrase, and control focal placement differed in realized frequency. |
| New schedule and inference | Every item × profile × wording × position includes all four treatments. The pilot and holdout item IDs do not overlap. The JSONL manifest binds responses to exact prompts, model revision and design hash. CPU inference is stateless. |
| Interaction calculation | The main analysis grades each row, constructs complete matched quartets and averages product effects. The independent `src/check_stock_cue.py` implementation re-parses raw strings, checks logged prompts, rebuilds the interaction and counts rule fidelity and budget violations. |
| Missing outcomes | The primary point estimate requires valid answers across a whole quartet. Worst-case bounds independently assign missing cells to both extremes. Format failures and incomplete quartets should be read beside the point estimate. |
| Dependence and sampling | Bootstrap resamples products and retains all prompted variants for that product. Checkpoint, synthetic brand and template dependencies constrain interpretation. Intervals describe sampling over the constructed templates and do not estimate uncertainty across model families or people. |
| Mechanism and construct validity | A dispatch statement can change trust or attention. Treat any measured interaction as a response to the supplied text in the tested setup. Completion and fidelity need to be high enough to make a mechanism interpretation plausible. |

The draft can support methodological feedback. Human-led verification should include the rationale for the utility rule, reasons for generalizing across products, the model-selection criterion and interpretation of any surprising asymmetry between wording or option positions.
