"""Reassemble disjoint replication shards, retaining the original model response records."""

import argparse
import gzip
import hashlib
import json
from pathlib import Path

from run_original_panel import schedule

CHECKED = ("key", "model", "weight_repository", "revision", "weight_file", "weight_sha256",
           "runtime", "provider", "phase", "git_commit", "run_id", "temperature", "token_cap",
           "seed", "constrained", "trials_sha256", "runner_sha256")


def combine(paths, destination):
    stitched = []
    pins = []
    indices = set()
    manifest = None
    cases = schedule("replication")
    for path in paths:
        data = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
        first, *lines = data.decode().splitlines()
        head = json.loads(first)
        index, shard_count = head["shard_index"], head["shards"]
        if manifest is None:
            manifest = {field: head[field] for field in CHECKED}
        if (index in indices or shard_count != len(paths) or not 0 <= index < shard_count
                or head["phase"] != "replication" or any(head[field] != manifest[field] for field in CHECKED)):
            raise ValueError(f"Invalid or conflicting shard {path}")
        indices.add(index)
        assigned = {case[:2] for case in cases[index::shard_count]}
        observed = set()
        for line in lines:
            row = json.loads(line)
            key = row["trial_id"], row["framing"]
            if key not in assigned or key in observed or row["run_id"] != head["run_id"]:
                raise ValueError(f"Overlapping, out-of-shard or incomplete provenance in {path}: {key}")
            if row["error"] is None:
                observed.add(key)
        if observed != assigned:
            raise ValueError(f"Incomplete shard {path}: {len(observed)}/{len(assigned)} successful")
        pins.append({"index": index, "archive": path.name, "jsonl_sha256": hashlib.sha256(data).hexdigest()})
        stitched.append((index, lines))

    result = {"kind": "manifest", **manifest, "shard_archives": sorted(pins, key=lambda row: row["index"])}
    serialized = "\n".join([json.dumps(result)] + [line for _, lines in sorted(stitched) for line in lines]) + "\n"
    with destination.open("wb") as stream, gzip.GzipFile(filename="", fileobj=stream, mode="wb", mtime=0) as zipped:
        zipped.write(serialized.encode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("shards", nargs="+", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    combine(args.shards, args.output)


if __name__ == "__main__":
    main()
