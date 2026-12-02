"""Reconstruct both published result tables from their archived model responses."""
import contextlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from analyze_fee_panel import analyze, LOCKS
from expanded_budget_pairs import main as score_orders


class BudgetPaperTests(unittest.TestCase):
    def test_order_table(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            score_orders()
        cohorts = {"full": "32 holdout products", "matched": "4 matched products", "fresh": "4 fresh products"}
        expected = []
        for line in output.getvalue().splitlines():
            cohort, model, pairs, both, one, neither = line.split(" | ")
            expected.append(f"| {cohorts[cohort]} · {model} | {both} | {one} | {neither} | {pairs} |")
        paper = (ROOT / "research/budget-order-paper.md").read_text()
        self.assertEqual(re.findall(r"^\| \d+ (?:holdout|matched|fresh) products .*", paper, re.M), expected)

    def test_fee_archive_and_tables(self):
        archive = ROOT / "data/fee-display/46930475228"
        paper = (ROOT / "research/budget-order-paper.md").read_text()
        summary = json.loads((archive / "summary.json").read_text())
        results = []
        for key in sorted(LOCKS):
            result = analyze(archive / f"{key}-fee.jsonl.gz")
            results.append(result)
            correct = []
            for display, counts in result["counts"].items():
                n = counts["eligible_purchase"] + counts["appropriate_decline"]
                self.assertEqual(n, summary[key]["conditions"][display]["correct"])
                correct.append(str(n))
            lo, hi = result["product_bootstrap_interval_95_pp"]
            effect = f"{result['split_minus_total_pp']:+.1f} [{lo:+.1f}, {hi:+.1f}]"
            self.assertIn("| " + " | ".join([key, *correct, effect]) + " |", paper)
            outcomes = ("eligible_purchase", "appropriate_decline", "overspend", "missed_purchase", "missing_or_unscorable")
            split = [str(result["counts"]["split"][name]) for name in outcomes]
            self.assertIn("| " + " | ".join([key, *split]) + " |", paper)
        self.assertEqual(results, json.loads((ROOT / "results/fee-display/comparison.json").read_text()))

    def test_incomplete_fee_panel_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = ROOT / "data/fee-display/46930475228/qwen-fee.jsonl.gz"
            (Path(tmp) / source.name).symlink_to(source)
            result = subprocess.run([sys.executable, str(ROOT / "src/analyze_fee_panel.py"), tmp], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("five published checkpoints", result.stderr)
