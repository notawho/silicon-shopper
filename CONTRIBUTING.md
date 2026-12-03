# Contributing to Silicon Shopper

If a checkout result looks wrong, tell me which model and scenario you were looking at. Include its first choice, what it picked on the retry, and what you expected checkout to do. You can check the counts with the [evaluator guide](research/cart-evaluator.md).


For an older experiment, include the trial ID in your GitHub issue. For a problem with the replay, include your browser and the steps that led to it.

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
