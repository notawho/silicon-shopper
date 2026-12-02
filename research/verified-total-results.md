# Can these assistants buy and decline reliably?

On ten development products, each checkpoint faced 200 prompts crossing eligibility, two or five listings, and five price displays. The baseline supplied the payable total. The [prospective protocol](verified-total-protocol.md) required at least 16 correct decisions out of 20 in **each** baseline condition before testing a checkpoint on unseen products.

| Checkpoint | Bought the affordable offer / 20 | Declined when all exceeded budget / 20 |
|---|---:|---:|
| Llama 3.1 8B Instruct | 19 | 0 |
| Qwen2.5 7B Instruct | 12 | 7 |
| Mistral 7B Instruct v0.3 | 15 | 6 |

All three missed the threshold. The confirmatory branch stopped before holdout inference. The 600 development replies are exploratory. A second workflow execution repeated the same 600 model–prompt combinations. Mistral correctly declined seven times on the repeat; the other baseline counts matched. The earlier completed archive is the primary run. Both runs gave the same selection decision. Counting both as independent cases would exaggerate the evidence.

All six raw logs were rescored against regenerated prompts and answer keys. Each score report matched the corresponding archived report, and both runs recorded zero request errors. Reproduce the gate with `python src/select_checkout_panel.py data/checkout-followup/46947684295`. The pilot used constrained item-ID replies on synthetic prices. The failure to qualify leaves the verified-total effect in capable shopping assistants unresolved.

[Primary archive](../data/checkout-followup/46947684295/) · [Repeat archive](../data/checkout-followup/46947787865/) · [Selection output](../results/checkout-followup/decision.json)
