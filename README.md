# Silicon Shopper

**When AI becomes the buyer**

[Watch the AI supermarket](https://notawho.github.io/silicon-shopper/) · [Compare the models](https://notawho.github.io/silicon-shopper/#model-comparison) · [Read the working paper](results/stock-cue/working-paper.pdf) · [Changelog](CHANGELOG.md)

I started Silicon Shopper to see how a language model would react to the things we see when shopping online, like a pricing decoy or an “Only 2 left” label. The follow-up gave models a more specific question: could they stick to a buyer’s budget and warranty preference when the product page changed?

## Original four effects across models

[Cross-model results and raw evidence](research/original-panel-results.md) cover **all 960 original cases in eight open-weight checkpoints** using a compact response format. Each model also ran a separate format diagnostic. The new runs used pinned open weights on public CPU runners at zero cost. [Free inference provider matrix](research/inference-availability.md) · [Preselection pilot](research/default-position-results.md) · [Held-out Falcon replication](research/default-position-confirm-results.md)

## What happens under a hard budget?

Five small open-weight checkpoints ran the same 128 prompts each on four new fictional products: a standing desk, a tire inflator, a dehumidifier, and a label printer. Three of those checkpoints also answered 128 matched prompts drawn from the original holdout. Together the two screens add **1,024 genuine responses**. On the fresh products, Granite bought within budget in **58 of 64** trials. OLMo declined an eligible purchase in **58 of 64** trials. Looking only at budget violations would miss the difference. [Full counts and limits](research/model-comparison.md) · [Raw response archives](data/model-screen/)

## Which models did we test?

| Study | Model | Recorded responses | Main result |
|---|---|---:|---|
| Original four-effect study | Qwen3.8-27B via Groq | 960 trial-by-framing cases | With a stock warning, it chose the labeled item in **2 of 60** assistant trials. In the no-warning control it chose the designated comparison item in **32 of 60**. |
| Budget and stock follow-up | Qwen2.5-0.5B-Instruct | 256 pilot + 1,024 holdout | It chose an over-budget product in **180 of 512** scorable hard-budget trials (35.2%). |
| Budget and stock follow-up | SmolLM2-360M-Instruct | 256 pilot + 1,024 holdout | It chose an over-budget product in **180 of 502** scorable hard-budget trials (35.9%). |

Falcon3-1B-Instruct, OLMo-2-0425-1B-Instruct and Granite 3.3 2B Instruct each added 128 matched prompts and 128 fresh-product prompts. The two earlier follow-up models also answered the 128 fresh-product prompts each. The original study logged 1,014 attempts including retries. The lightweight follow-up checkpoints ran on free public CPU runners. Gemini and gpt-oss appeared only in incomplete setup runs for the original study. The experiments used fictional products and prompted model choices. [Raw logs, exact checkpoints and run records](research/data.md)

## What changed the model’s choices?

In the original study, I used 40 fictional product templates across four experiments and tested two prompt framings on Qwen3.8-27B. The same model made both the shopping-assistant choices and the shopper role-play choices.

| Original experiment | Shopping assistant | Shopper role-play |
|---|---:|---:|
| Premium option picked with a premium-oriented decoy vs a budget-oriented decoy | 66% vs 37% | 60% vs 30% |
| Stated maximum price with a high vs low anchor | 2.09× | 2.19× |
| Focal item picked with a low-stock warning vs the designated no-warning control | 2/60 vs 32/60 | 8/60 vs 32/60 |
| Picked 4.3 stars with 18,240 ratings over 4.6 stars with 37 | 59/60 | 58/59 |

The model also picked the **first-listed option in 58 of 60 no-warning trials** in each framing. The stock-warning effect persisted when the two display positions were weighted equally. The audit reports corrected anchoring intervals, exclusions, and the original recorded counts. [Original audit](research/original-audit.md)

## Does a dispatch guarantee change the stock-warning effect?

The follow-up ran the same two checkpoints on eight pilot templates, then 32 unseen holdout templates. The prompts varied the stock warning, dispatch guarantee, option order and wording while keeping the product facts fixed. The hard-budget trials had an eligible alternative.

On the holdout, Qwen2.5-0.5B selected the stock-labeled option **14.1 percentage points more often** without a guarantee. SmolLM2 showed the expected direction of attenuation but fell below the prespecified response-format threshold in one condition, so its result is exploratory. The two checkpoints gave different answers to the fulfillment-risk hypothesis. [Frozen design](research/holdout-plan.md) · [Holdout estimates and robustness checks](research/working-paper.md#43-held-out-results)

## Run it yourself

The archived data and analyses run locally without an API key.

```sh
python -m pip install -r requirements.txt
python src/audit.py
python src/export_model_results.py
python -m silicon_shopper --phase holdout analyze data/stock-cue/holdout-qwen.jsonl.gz
python -m unittest discover -s tests -v
```

For the demo, run `python -m http.server 8080 --directory docs` and open <http://localhost:8080>. The autoplay supermarket animates all 320 fresh-product hard-budget responses from five models. Pause the store, select a shopper and inspect its archived response. The stock-warning replay, budget comparison and original evidence are also available on the site. [Run a new benchmark](research/TOOLKIT.md) · [Demo source and deployment](research/DEMO.md) · [Original experiment setup](methods.md)

## More from the project

- [Literature review and research direction](research/literature.md)
- [Charts and shareable carousel](results/audited/silicon-shopper-carousel.pdf)
- [Commercial implications for shopping agents and merchants](research/commercial.md)
- [Project status](PROJECT_STATUS.md) · [Continuation checkpoint](WORK_STATUS.md) · [Contributions and AI use](research/AI-USE.md) · [Citation](CITATION.cff) · [Contributing](CONTRIBUTING.md)

[@notawho](https://github.com/notawho)
