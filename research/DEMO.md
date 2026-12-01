# Replay the stock-warning experiment

The demo serves 240 recorded responses from the November 2026 scarcity block. It displays the exact fictional product options from each trial, the model's selected letter and its quoted rationale. Use the product, prompt framing, warning and trial controls to change the record. Aggregate counts come from the [audit](original-audit.md). A control case and the cue case with the same trial number can have different brand assignments and positions, so the individual records are a replay rather than a matched comparison.

```sh
python src/export_demo.py
python -m http.server 8080 --directory docs
```

Open <http://localhost:8080>. The page performs no model inference and asks for no sign-in, keys or personal data.

To publish on GitHub Pages, open the original repository's Settings → Pages. Choose **Deploy from a branch**, select **main** and **/docs**, and save. GitHub will display the public URL when its deployment finishes. The page uses relative asset paths and needs no build step. [GitHub Pages deployment guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Figures

Download the [five-slide carousel](../results/audited/silicon-shopper-carousel.pdf) or use the separate charts for [stock warnings](../results/audited/scarcity.png), [decoy effects](../results/audited/decoy.png), [anchors](../results/audited/anchoring.png) and [ratings](../results/audited/social_proof.png). The [social preview](../results/audited/social-preview.png) is 1,200 × 630 pixels and can be uploaded as a repository social-preview image through the GitHub settings. Regenerate the charts from `results/audit.json` with `python src/plot_audit.py`.
