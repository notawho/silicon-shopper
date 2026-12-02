# Silicon Shopper

Silicon Shopper tests whether a shopping agent follows the buyer’s brief when a store changes the presentation of equivalent offers. [Explore the paired budget audit](https://notawho.github.io/silicon-shopper/buyer-brief.html) · [Results, related work and fee-display pilot](research/buyer-brief-audit.md)

**How do AI models decide what to buy?**

[Watch the live supermarket](https://notawho.github.io/silicon-shopper/) · [Compare budget outcomes](https://notawho.github.io/silicon-shopper/#model-comparison) · [Browse the raw data](research/data.md) · [Read the stock-cue working paper](results/stock-cue/working-paper.pdf)

Silicon Shopper tests how price anchors, decoys, stock warnings, review counts, and checkout defaults affect AI shopping choices. It also tests whether models buy an eligible product when given a hard budget. The experiments use fictional listings and archived model responses.

## Try the live demo

The [autoplay store](https://notawho.github.io/silicon-shopper/#store) replays **320 hard-budget responses from five models** on a standing desk, tire inflator, dehumidifier, and label printer. Pause a wave, spotlight a model, or click a shopper to see what it chose and read the archived reply. The paths and timing are illustrated. The [stock-warning replay](https://notawho.github.io/silicon-shopper/#replay) lets you compare matched listings directly.

## What the experiments found

| Experiment | Result | Reproduce or inspect |
|---|---|---|
| **Original four effects** | Across 960 cases, the historical Qwen3.8-27B checkpoint chose the stock-labeled product in **2/60** shopping-assistant trials, compared with **32/60** for the designated offer in the no-warning control. It chose the first offer in **58/60** no-warning trials. Its stated maximum price was **2.09×** higher with the high reference price. | [Audit and uncertainty](research/original-audit.md) · [Original data](data/) |
| **Same four effects, eight checkpoints** | All eight checkpoints completed the same **960 behavioural cases per model** across decoy, anchoring, scarcity, and review information. The position-balanced stock-warning effect was **0.0 pp in five of eight checkpoints** in the assistant task. | [Results by model and effect](research/original-panel-results.md) · [Raw logs and exact weight revisions](data/original-panel/) |
| **Hard budget, five checkpoints** | On four fresh products, **Granite bought within budget in 58/64** hard-budget trials. **OLMo declined in 58/64** despite an eligible offer in each trial. The matched and fresh product screens added **1,024** new responses. | [Both cohorts and all outcome counts](research/model-comparison.md) · [Raw logs](data/model-screen/) |
| **Stock warning and dispatch guarantee** | In the held-out products, Qwen2.5-0.5B selected the stock-labeled offer **14.1 pp more often** without a dispatch guarantee. SmolLM2 failed a prespecified format threshold in one condition, so its result is exploratory. | [Frozen protocol](research/holdout-plan.md) · [Working paper](research/working-paper.md#43-held-out-results) |
| **Preselection, two vs five offers** | A four-model pilot motivated a frozen 40-product test. On the held-out products, Falcon3-1B’s preselection effect was **+48.8 pp with two offers** and **0.0 pp with five**, with first and last positions weighted equally. | [Pilot](research/default-position-results.md) · [Held-out result](research/default-position-confirm-results.md) · [Raw logs](data/default-position-confirm/) |

## Models and execution

The latest round produced **8,640 genuine responses at $0** using pinned open weights on public CPU runners. It includes 7,680 behavioural responses, 256 format diagnostics, 384 preselection pilot responses, and 320 held-out preselection responses.

| Checkpoint in the matched panel | Five-model budget screen |
|---|---|
| `Qwen/Qwen2.5-0.5B-Instruct` | Yes |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | Yes |
| `tiiuae/Falcon3-1B-Instruct` | Yes |
| `allenai/OLMo-2-0425-1B-Instruct` | Yes |
| `ibm-granite/granite-3.3-2b-instruct` | Yes |
| `google/gemma-3-1b-it` | — |
| `microsoft/Phi-3.5-mini-instruct` | — |
| `TinyLlama/TinyLlama-1.1B-Chat-v1.0` | — |

The historical Qwen3.8-27B run used Groq and different decoding settings. The eight-model panel used quantized checkpoints and a constrained response format. Only **138/256** unconstrained diagnostic answers met the requested format, so format reliability is reported separately. Results apply to the checkpoints, prompts, and synthetic products tested. Larger recent models and live stores remain untested in the matched panel. [Model manifests, execution and exclusions](research/original-panel-results.md#execution-and-format-reliability) · [Free inference availability](research/inference-availability.md)

## Reproduce from the archive

Run from the repository root with Python. These commands use the committed responses and require no API keys.

```sh
python -m pip install -r requirements.txt
python src/audit.py
python src/export_model_results.py
python src/analyze_original_panel.py data/original-panel --output /tmp/original-panel.json
diff -u results/original-panel/comparison.json /tmp/original-panel.json
python src/analyze_defaults.py data/default-position-confirm --confirmatory --output /tmp/default-confirm.json
diff -u results/default-position-confirm/comparison.json /tmp/default-confirm.json
python -m unittest discover -s tests -v
```

To preview the site locally, run `python -m http.server 8080 --directory docs` and open <http://localhost:8080>. [Run new inference](research/TOOLKIT.md) · [Deploy the demo](research/DEMO.md) · [Original experiment setup](methods.md)

## Share the project

1. Open the [live demo](https://notawho.github.io/silicon-shopper/) and pause the store on a wave you can explain.
2. For a LinkedIn document post, attach the [five-page carousel](results/audited/silicon-shopper-carousel.pdf) and add the demo link to the caption. The carousel covers the original study and audit.
3. For a cross-model follow-up, use the [position-balanced stock-warning figure](results/original-panel/stock-warning-position.png) and link to the [eight-checkpoint results](research/original-panel-results.md). Identify the eight checkpoints and the shopping-assistant framing in the caption.

[Launch research and reading](research/literature.md) · [Commercial implications](research/commercial.md) · [Changelog](CHANGELOG.md) · [Work checkpoint](WORK_STATUS.md) · [AI use](research/AI-USE.md) · [Citation](CITATION.cff)

[@notawho](https://github.com/notawho)
