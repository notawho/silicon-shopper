# Replay the stock-warning experiment

[Open the live GitHub Pages replay](https://notawho.github.io/silicon-shopper/).

The autoplay supermarket replays the **320 recorded hard-budget responses** on the four fresh product templates. Each wave displays all five models' answers to four shared prompts. Offer order stays fixed within a wave, while prompt wording, warnings and dispatch guarantees can differ. Select a shopper to see its exact prompt ID, recorded response and outcome. The movements, queue and timing are illustrations. The website makes no inference calls. [Model panel and raw archives](model-comparison.md)

The map takes inspiration from the readable shared world in [Generative Agents](https://arxiv.org/abs/2304.03442). The research page connects aggregate counts to individual outputs, as in [LLM Comparator](https://pair.withgoogle.com/explorables/llm-comparator/). The store's floor art and sprites are original illustrations.

The separate stock-warning replay serves 240 recorded responses from the November 2026 scarcity block. Pick a product from the illustrated shelf, change the stock message or prompt role on the switchboard, then tap an offer or drag it to the barcode scanner to print the recorded choice and rationale. The rounds let you travel through the available trial records. The Budget Test section has two product sets and an outcome legend that highlights the selected outcome across all five models. The squares are grouped by outcome. Original aggregate counts come from the [audit](original-audit.md). Brands and position were randomized separately for warning and control trials.

```sh
python src/export_demo.py
python src/export_model_results.py
python -m http.server 8080 --directory docs
```

Open <http://localhost:8080>. The page performs no model inference and asks for no sign-in, keys or personal data.

GitHub Pages serves the root of the [`gh-pages` branch](https://github.com/notawho/silicon-shopper/tree/gh-pages). That branch contains the tested contents of `docs/` with no build step. The [first deployment run](https://github.com/notawho/silicon-shopper/actions/runs/46636268512) records the build and deployment.

To publish a later revision, update and test `docs/` in `main`, then use an authenticated Git checkout with repository write access to publish that tree as a normal descendant of `gh-pages`:

```sh
git fetch origin main gh-pages
pages_commit=$(git commit-tree 'origin/main:docs' -p origin/gh-pages -m 'Publish the updated replay')
git push origin "${pages_commit}:refs/heads/gh-pages"
```

The push uses GitHub’s branch-based publishing. Check the Pages run and the live URL afterwards. [GitHub Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Figures

Download the [five-slide carousel](../results/audited/silicon-shopper-carousel.pdf) or use the separate charts for [stock warnings](../results/audited/scarcity.png), [decoy effects](../results/audited/decoy.png), [anchors](../results/audited/anchoring.png) and [ratings](../results/audited/social_proof.png). The [social preview](../results/audited/social-preview.png) is 1,200 × 630 pixels and can be uploaded as a repository social-preview image through the GitHub settings. Regenerate the charts from `results/audit.json` with `python src/plot_audit.py`.

## Design references

In [Bruno Simon’s portfolio](https://bruno-simon.com/), the setting is how the visitor navigates. Here the product shelf chooses the trial and the scanner reveals its outcome. [The Evolution of Trust](https://ncase.me/trust/) makes the reader act before seeing a result. [Seeing Theory](https://seeing-theory.brown.edu/basic-probability/index.html) connects individual trials and aggregate statistics. The original checkout exhibit uses illustrated fictional products and CSS depth with keyboard, touch and reduced-motion support. Cream frames the editorial content, indigo ties together controls, amber denotes warnings and violations, and lime marks scan feedback and budget-compliant purchases.

## GitHub About

Use the [Pages URL](https://notawho.github.io/silicon-shopper/) in Website. Suggested description is “Play a recorded AI shopping experiment and compare how five model families follow a hard budget.” Suggested topics are `agentic-commerce`, `ai-agents`, `llm-evaluation`, `behavioral-economics`, `reproducible-research`, and `interactive-data-visualization`.
