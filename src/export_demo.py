"""Export recorded choices for the static replay page."""

import json
from pathlib import Path

from audit import load_archive, summarize

ROOT = Path(__file__).resolve().parents[1]


def main():
    rows, accounting = load_archive()
    results = summarize(rows)
    records = []
    for row in rows:
        if row["effect"] != "scarcity" or row["outcome"] is None:
            continue
        options = row["options"].splitlines()
        records.append(dict(item=row["item"], condition=row["condition"], framing=row["framing"],
                            rep=int(row["rep"]), options=options, trial=row["trial_id"],
                            choice=next(k for k, v in row["key"].items() if v == row["outcome"]),
                            focal=next(k for k, v in row["key"].items() if v == "cued"),
                            reason=row["parsed"].get("reason", "")))
    payload = {
        "model": accounting["labels"][0][1],
        "results": [r for r in results if r["effect"] == "scarcity"],
        "records": records,
    }
    (ROOT / "docs/replay-data.json").write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8",
    )


if __name__ == "__main__":
    main()
