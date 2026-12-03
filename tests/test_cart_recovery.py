import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from cart_eval import fixtures,evaluate

class CartTests(unittest.TestCase):
    def test_catalog_and_recovery(self):
        cases=list(fixtures())
        self.assertEqual(len({tuple(c["id"]) for c in cases}),192)
        for c in cases:
            affordable=[k for k,u,s in c["offers"] if u*c["qty"]+s<=c["budget"]]
            self.assertEqual(len(affordable),int(c["id"][1]))
            expensive=next(k for k,u,s in c["offers"] if u*c["qty"]+s>c["budget"])
            answers=iter([expensive,"N",affordable[0] if affordable else expensive])
            row=evaluate(c,lambda *_:next(answers))
            self.assertEqual(row["actions"]["guard"],"purchase" if affordable else "blocked")
            self.assertEqual(len(row["traces"]),3)

    def test_declines_and_invalid_replies_do_not_trigger_retry(self):
        for answer,expected in [("N","decline"),("Z","invalid"),(None,"invalid")]:
            row=evaluate(next(fixtures()),lambda *_:answer)
            self.assertEqual(row["actions"]["guard"],expected)
            self.assertFalse(row["retried"])

    def test_archived_reports(self):
        import json
        from cart_eval import score
        root=Path(__file__).resolve().parents[1]
        archive=root/"data/cart-recovery/46999529444"
        expected=json.loads((root/"results/cart-recovery/comparison.json").read_text())
        for key,report in zip(("llama8","qwen7"),expected,strict=True):
            raw=score(archive/f"{key}-cart.jsonl.gz")
            self.assertEqual(raw,report)
            self.assertEqual(raw,json.loads((archive/f"{key}-report.json").read_text()))
