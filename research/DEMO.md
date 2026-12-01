# Replay the stock-warning experiment

[Open the live GitHub Pages replay](https://notawho.github.io/silicon-shopper/).

The demo serves 240 recorded responses from the November 2026 scarcity block. It displays the exact fictional product options from each trial, the model's selected letter and its quoted rationale. Use the product, prompt framing, warning and trial controls to change the record. Aggregate counts come from the [audit](original-audit.md). A control case and the cue case with the same trial number can have different brand assignments and positions, so the individual records are a replay rather than a matched comparison.

```sh
python src/export_demo.py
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

The replay asks visitors to choose before revealing the recorded answer. That interaction draws on the principle of learning by playing in [The Evolution of Trust](https://ncase.me/trust/), the linked individual trials and aggregate readout in [Seeing Theory](https://seeing-theory.brown.edu/basic-probability/index.html), and the staged disclosure in [The Pudding’s *Where in the USA is this?*](https://pudding.cool/games/where/). The checkout photography, basket mark and offer/receipt layout are original to this project. The image assets are illustrations and were generated for the replay.
