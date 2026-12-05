"""Build the portable workbench with its verified example responses."""
import base64
import hashlib
import json
import re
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
    "/*CONSOLE*/": (folder / "console.css").read_text(),
    "<!--STUDIO-->": (folder / "studio.html").read_text(),
    "<!--REPLAY-->": (folder / "replay.html").read_text(),
    "<!--FIELD_KIT-->": (folder / "kit.html").read_text(),
    "/*BRIEF*/null": inline(brief),
    "/*RUNS*/[]": inline(runs),
    "/*FIELD_CODE*/": (folder / "field-kit.js").read_text() + "\n" + (folder / "field-ui.js").read_text() + "\n" + (folder / "replay.js").read_text() + "\n" + (folder / "graph.js").read_text(),
}.items():
    if page.count(marker) != 1:
        raise ValueError(f"Expected one {marker}")
    page = page.replace(marker, content)
def digest(tag):
    blocks = re.findall(f"<{tag}>(.*?)</{tag}>", page, re.S)
    if len(blocks) != 1:
        raise ValueError(f"Expected one {tag} block")
    return base64.b64encode(hashlib.sha256(blocks[0].encode()).digest()).decode()

policy = (f"default-src 'none'; script-src 'sha256-{digest('script')}'; "
          f"style-src 'sha256-{digest('style')}'; connect-src 'none'; "
          "form-action 'none'; base-uri 'none'; object-src 'none'")
page = page.replace("<!--POLICY-->", f'<meta http-equiv="Content-Security-Policy" content="{policy}">')
(folder / "launch-rehearsal.html").write_text(page)
