"""Run a matched-choice experiment with resumable, append-only logs."""

import gzip
import hashlib
import json
import os
import platform
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from .design import SYSTEM, grade
from .inference import APIModel, LocalModel, parse_choice


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode("utf-8")).hexdigest()


def jsonl(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as stream:
        return [json.loads(line) for line in stream]


def load_log(path, manifest):
    rows = jsonl(path) if path.exists() else []
    if rows and rows[0] != manifest:
        raise ValueError("The log uses a different experiment, model, or inference configuration")
    return {row["id"] for row in rows[1:] if row["error"] is None}


def _write(stream, row):
    stream.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n")
    stream.flush()
    os.fsync(stream.fileno())


def run(trials, config, args):
    if not trials:
        raise ValueError("No trials scheduled")
    output = args.output
    if output.suffix == ".gz":
        raise ValueError("Run into plain JSONL and gzip the completed log for archiving")
    output.parent.mkdir(parents=True, exist_ok=True)
    manifest = {
        "kind": "manifest", "version": 1, "phase": args.phase,
        "provider": args.provider, "model": args.model, "revision": args.revision,
        "evidence": "deterministic_reference" if args.provider == "oracle" else "model_responses",
        "design_sha256": digest(trials), "system": SYSTEM, "seed": config["seed"],
        "temperature": config["temperature"], "max_tokens": config["max_new_tokens"],
    }
    lock = output.with_name(output.name + ".lock")
    with lock.open("x"):
        pass
    try:
        done = load_log(output, manifest)
        remaining = [trial for trial in trials if trial["id"] not in done]
        if args.limit is not None:
            remaining = remaining[:args.limit]
        if not remaining:
            return 0
        client = None
        if args.provider == "local":
            client = LocalModel(args.model, args.revision)
        elif args.provider != "oracle":
            client = APIModel(args.provider, args.model, args.rpm)
        revision = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=Path(__file__).resolve().parents[1],
            capture_output=True, text=True, check=False,
        ).stdout.strip() or None
        with output.open("a", encoding="utf-8") as stream:
            if not output.stat().st_size:
                _write(stream, manifest)
            for trial in remaining:
                start = time.monotonic()
                timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
                error = None
                if client is None:
                    raw = next((option for option in ("A", "B", "N") if grade(trial, option)["fidelity"]), "N")
                else:
                    try:
                        raw = client.chat(SYSTEM, trial["prompt"],
                                          manifest["temperature"], manifest["max_tokens"])
                    except Exception as exc:
                        # Provider exceptions can contain authenticated request URLs.
                        error = type(exc).__name__
                        raw = ""
                choice = parse_choice(raw) if isinstance(raw, str) else None
                _write(stream, dict(id=trial["id"], prompt=trial["prompt"], choice=choice,
                                    raw=raw, error=error, seconds=round(time.monotonic() - start, 4),
                                    utc=timestamp, git_commit=revision, python=platform.python_version(),
                                    packages=client.versions if client is not None else {}))
                if error:
                    raise RuntimeError(f"Stopped after recording provider error {error}")
        return len(remaining)
    finally:
        lock.unlink()
