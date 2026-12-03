# Contributing to Silicon Shopper

For checkout results, include the checkpoint, scenario ID, initial selection, retry and final outcome. Run the commands in the [evaluator guide](research/cart-evaluator.md) before comparing policies.


If a result looks wrong, share the checkpoint, experiment, trial ID and the expected outcome in a GitHub issue. For the replay, include the browser and the steps to reproduce the issue.

From the repository root, run the offline checks before opening a pull request.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/audit.py --output runs/audit.json
python src/export_demo.py
python src/export_model_results.py
```

The website lives in `docs/`. Serve it with `python -m http.server 8080 --directory docs`. The [demo guide](research/DEMO.md) explains deployment and the browser checks.

See the [toolkit guide](research/TOOLKIT.md) to add experiments. For new model output, record the schedule and scoring rules up front, capture the exact revision and retain unscorable responses. The [evidence index](research/data.md) explains the archive layout.
