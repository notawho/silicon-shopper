"""Run a resumable, pinned open-weight panel on the original shopping stimuli."""

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import random
import re
import subprocess
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from audit import FRAMINGS, load_trials
from default_trials import DESIGN, default_cases
from original_prompts import FRAMINGS as SYSTEM, build_prompt

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "experiments/original-panel.json"
TOKEN_CAP = 16
SEED = 2027
PANEL_SIZE = 160


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def fetch_json(url, payload=None):
    request = Request(url, data=json.dumps(payload).encode() if payload is not None else None,
                      headers={"Content-Type": "application/json", "User-Agent": "silicon-shopper-research"})
    with urlopen(request, timeout=90) as response:
        return json.load(response)


def lock_weights(key, weights, lock):
    panel = json.loads(CONFIG.read_text())
    model, repo, match = panel["checkpoints"][key]
    if lock.exists() and weights.exists():
        pinned = json.loads(lock.read_text())
        if pinned["key"] != key or pinned["weight_sha256"] != digest(weights):
            raise ValueError("Cached weight identity mismatch")
        return
    api = f"https://huggingface.co/api/models/{repo}"
    metadata = fetch_json(api + ("/revision/" + json.loads(lock.read_text())["revision"] if lock.exists() else ""))
    if metadata.get("gated") or metadata.get("private"):
        raise ValueError(f"{repo} requires approval. Use an explicitly public distribution.")
    rev = metadata["sha"]
    files = [entry["rfilename"] for entry in metadata["siblings"] if entry["rfilename"].lower().endswith(".gguf")]
    chosen = [name for name in files if name == match or (not match.endswith(".gguf") and name.lower().endswith(match.lower() + ".gguf"))]
    if len(chosen) != 1 or not re.fullmatch(r"[a-f0-9]{40}", rev):
        raise ValueError(f"Weight file or commit ambiguous: {repo} {chosen}")
    name = chosen[0]
    source = f"https://huggingface.co/{repo}/resolve/{rev}/{quote(name)}"
    partial = weights.with_suffix(".part")
    subprocess.run(["curl", "-fLsS", "--retry", "3", "--max-time", "480", source, "-o", str(partial)], check=True)
    sha = digest(partial)
    record = {"key": key, "model": model, "weight_repository": repo, "revision": rev,
              "weight_file": name, "weight_sha256": sha, "runtime": panel["runtime"]}
    if lock.exists() and json.loads(lock.read_text()) != record:
        raise ValueError("Re-downloaded weight identity changed")
    partial.replace(weights)
    lock.write_text(json.dumps(record, indent=2) + "\n")
    print(f"Pinned {model} to {repo}@{rev} {name} ({sha})", flush=True)


def prompt_for(trial, framing):
    if trial["effect"] == "default":
        return trial["prompt"]
    framing_prompt = SYSTEM[framing].split("Always reply", 1)[0].strip()
    if trial["effect"] == "anchoring":
        trial = {**trial, "anchor": float(trial["anchor"])}
    shopping = build_prompt(trial, framing).split("Reply as JSON:", 1)[0].strip()
    if trial["effect"] == "anchoring":
        output = "Reply as Y or N to the first question, a space, then the maximum price as digits only."
    else:
        output = "Reply with just one option letter: " + ", ".join(sorted(trial["key"])) + "."
    return f"{framing_prompt}\n\n{shopping}\n{output}"


def grammar_for(trial):
    if trial["effect"] == "anchoring":
        return 'root ::= [YN] " " [1-9] [0-9]{0,7}'
    return "root ::= [" + "".join(sorted(trial["key"])) + "]"


def parse_answer(trial, raw):
    if raw is None:
        return None
    answer = raw.strip()
    if trial["effect"] == "anchoring":
        match = re.fullmatch(r"([YN]) ([1-9][0-9]{0,7})", answer)
        if match:
            return {"would_pay_anchor": match[1] == "Y", "max_price": int(match[2])}
    elif answer in trial["key"]:
        return {"choice": answer}
    return None


def schedule(phase):
    if phase == "defaults":
        return default_cases()
    rows = list(load_trials().values())
    if phase == "diagnostic":
        # Two hash-selected products per effect, all their conditions, both framings.
        groups = defaultdict(set)
        for row in rows:
            groups[row["effect"]].add(row["item"])
        chosen = {effect: set(sorted(items, key=lambda item: hashlib.sha256(
            ("silicon-shopper-original-format/v1/" + item).encode()).hexdigest())[:2])
                  for effect, items in groups.items()}
        rows = [row for row in rows if row["item"] in chosen[row["effect"]]]
    allowed = range(1, 6) if phase == "replication" else [0]
    cases = [(int(row["trial_id"]), framing, row) for row in rows if int(row["rep"]) in allowed
             for framing in FRAMINGS]
    # Shuffle product/framing blocks and untreated/treated order within each block.
    # Adjacent requests often share a prompt prefix and can reuse a server cache slot.
    blocks = defaultdict(list)
    for case in cases:
        blocks[case[2]["effect"], case[2]["item"], case[1]].append(case)
    rng = random.Random(SEED)
    keys = sorted(blocks)
    rng.shuffle(keys)
    run = []
    for key in keys:
        rng.shuffle(blocks[key])
        run.extend(blocks[key])
    return run


def run_phase(phase, lock, out, endpoint, workers, shard_index=0, shards=1):
    manifest = {**json.loads(lock.read_text()), "kind": "manifest", "phase": phase,
                "provider": "GitHub Actions public CPU runner" if os.getenv("GITHUB_ACTIONS") else "local CPU",
                "git_commit": os.getenv("GITHUB_SHA"), "run_id": os.getenv("GITHUB_RUN_ID"),
                "temperature": 0, "token_cap": TOKEN_CAP, "seed": SEED,
                "constrained": phase != "diagnostic", "trials_sha256": digest(ROOT / "data/trials.csv"),
                "runner_sha256": digest(Path(__file__))}
    if phase == "defaults":
        manifest["default_design_sha256"] = digest(DESIGN)
    if shards > 1:
        manifest.update(shard_index=shard_index, shards=shards)
    previous = [json.loads(line) for line in out.read_text().splitlines()] if out.exists() else []
    if previous:
        comparable = {k: v for k, v in manifest.items() if k not in {"git_commit", "run_id"}}
        if any(previous[0].get(k) != v for k, v in comparable.items()):
            raise ValueError("Resume manifest does not match the requested inference conditions")
        manifest = previous[0]
    completed = {(r["trial_id"], r["framing"]) for r in previous[1:] if r["error"] is None}
    assigned = schedule(phase)[shard_index::shards]
    if not completed.issubset({case[:2] for case in assigned}):
        raise ValueError("Resume archive contains cases outside this shard")
    todo = [case for case in assigned if case[:2] not in completed]

    def request(case):
        tid, framing, trial = case
        prompt = prompt_for(trial, framing)
        payload = {"messages": [{"role": "user", "content": prompt}], "temperature": 0,
                   "seed": SEED, "max_tokens": TOKEN_CAP, "stream": False, "cache_prompt": True}
        if manifest["constrained"]:
            payload["grammar"] = grammar_for(trial)
        records = []
        for attempt in range(3):
            start = time.monotonic()
            row = {"trial_id": tid, "framing": framing, "prompt": prompt, "raw": None,
                   "parsed": None, "usage": {}, "error": None, "run_id": os.getenv("GITHUB_RUN_ID")}
            try:
                result = fetch_json(endpoint, payload)
                answer = result["choices"][0]
                row.update(raw=answer["message"]["content"], usage=result.get("usage", {}),
                           finish_reason=answer.get("finish_reason"), returned_model=result.get("model"))
                row["parsed"] = parse_answer(trial, row["raw"])
            except (HTTPError, URLError, TimeoutError, ValueError, KeyError, IndexError) as exc:
                row["error"] = (f"HTTP {exc.code}" if isinstance(exc, HTTPError)
                                else f"{type(exc).__name__}: {exc}")
            row["seconds"] = round(time.monotonic() - start, 3)
            records.append(row)
            if row["error"] is None:
                break
            if isinstance(row["error"], str) and re.fullmatch(r"HTTP 4(?!29)\d{2}", row["error"]):
                break
            if attempt < 2:
                time.sleep(2 ** attempt)
        return records

    with out.open("a", encoding="utf-8") as stream, ThreadPoolExecutor(max_workers=workers) as pool:
        if not previous:
            stream.write(json.dumps(manifest) + "\n")
        prior_ok = sum(r["error"] is None for r in previous[1:])
        count, bad = prior_ok, 0
        for index, records in enumerate(pool.map(request, todo), 1):
            for row in records:
                stream.write(json.dumps(row, ensure_ascii=False) + "\n")
            stream.flush()
            count += records[-1]["error"] is None
            bad = bad + 1 if records[-1]["error"] else 0
            if index % 40 == 0 or index == len(todo):
                print(f"{phase}: {index}/{len(todo)} submitted, {count} successful total", flush=True)
            if bad >= 6:
                raise RuntimeError("Six consecutive unavailable cases; archive kept for resume")
    if count < prior_ok + len(todo):
        raise RuntimeError("Some cases exhausted transport retries; use the archive to resume")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    prepare = actions.add_parser("prepare")
    prepare.add_argument("key")
    prepare.add_argument("weights", type=Path)
    prepare.add_argument("lock", type=Path)
    run = actions.add_parser("run")
    run.add_argument("phase", choices=["diagnostic", "pilot", "replication", "defaults"])
    run.add_argument("lock", type=Path)
    run.add_argument("output", type=Path)
    run.add_argument("--endpoint", default="http://127.0.0.1:8081/v1/chat/completions")
    run.add_argument("--workers", type=int, default=6)
    run.add_argument("--shard-index", type=int, default=0)
    run.add_argument("--shards", type=int, default=1)
    args = parser.parse_args()
    if args.action == "prepare":
        lock_weights(args.key, args.weights, args.lock)
    else:
        if not 0 <= args.shard_index < args.shards:
            parser.error("shard index must be between zero and shards minus one")
        run_phase(args.phase, args.lock, args.output, args.endpoint, args.workers, args.shard_index, args.shards)


if __name__ == "__main__":
    main()
