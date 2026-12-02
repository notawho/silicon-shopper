"""Record the complete fee-display pilot on the verified local inference server."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import random
import time

from fee_display_panel import cases
from run_original_panel import fetch_json


def run():
    key = os.environ["CHECKPOINT"]
    base = Path("runs/original-panel")
    lock = json.loads((base / f"{key}-lock.json").read_text())
    schedule = list(cases())
    random.Random(20271202).shuffle(schedule)
    assert len(schedule) == len({tuple(row["id"]) for row in schedule}) == 288
    def request(case):
        payload = {"model": key, "messages": [{"role": "user", "content": case["prompt"]}],
                   "seed": 2027, "temperature": 0, "max_tokens": 12,
                   "grammar": 'root ::= [ABN]', "cache_prompt": True}
        attempts = []
        for attempt in range(3):
            try:
                result = fetch_json("http://127.0.0.1:8081/v1/chat/completions", payload)
                assert result["model"] == key
                reply = result["choices"][0]["message"]["content"]
                return dict(case, raw=reply, usage=result["usage"], errors=attempts)
            except Exception as exc:
                attempts.append(str(exc))
                time.sleep(2 ** attempt)
        return dict(case, raw=None, errors=attempts)
    with (base / f"{key}-fee.jsonl").open("w") as stream, ThreadPoolExecutor(max_workers=6) as pool:
        print(json.dumps(dict(lock, run=os.environ["GITHUB_RUN_ID"], commit=os.environ["GITHUB_SHA"],
                              temperature=0, grammar="A/B/N", seed=2027, token_cap=12)),file=stream)
        for row in pool.map(request, schedule):
            print(json.dumps(row, ensure_ascii=False),file=stream,flush=True)


if __name__ == "__main__":
    run()
