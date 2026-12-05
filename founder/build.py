"""Build the portable workbench with its verified example responses."""
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
records = folder / "runs" / "47322269880"
if not records.exists():
    records = folder
runs = [json.loads((records / f"{model}-rehearsal.json").read_text()) for model in ("phi", "mistral")]
brief = json.loads((folder / "brief.json").read_text())
if any(run["brief"] != brief for run in runs):
    raise ValueError("Archived predictions do not match this example.")

def inline(value):
    return json.dumps(value).replace("<", r"\u003c")

page = (folder / "template.html").read_text()
for marker, content in {
    "<!--FIELD_KIT-->": (folder / "kit.html").read_text(),
    "/*BRIEF*/null": inline(brief),
    "/*RUNS*/[]": inline(runs),
    "/*FIELD_CODE*/": (folder / "field-kit.js").read_text() + "\n" + (folder / "field-ui.js").read_text(),
}.items():
    if page.count(marker) != 1:
        raise ValueError(f"Expected one {marker}")
    page = page.replace(marker, content)
(folder / "launch-rehearsal.html").write_text(page)
