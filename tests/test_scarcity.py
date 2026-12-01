import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from silicon_shopper.analysis import analyze
from silicon_shopper.design import grade, make_trials
from silicon_shopper.inference import parse_choice
from silicon_shopper.runner import run


class ScarcityToolkitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(Path("experiments/scarcity.json").read_text(encoding="utf-8"))
        cls.trials = make_trials(cls.config, "pilot")

    def test_counterbalance_and_holdout(self):
        holdout = make_trials(self.config, "holdout")
        self.assertEqual(len(self.trials), 256)
        self.assertEqual(len(holdout), 1024)
        self.assertEqual(self.trials, make_trials(self.config, "pilot"))
        self.assertFalse({x["item"] for x in self.trials} & {x["item"] for x in holdout})
        for row in self.trials:
            self.assertEqual(row["prompt"].count("Only 2 left"), int(row["cue"]))
        self.assertEqual({sum(r["focal"] == a and r["cue"] == cue and r["guarantee"] == g
                              for r in self.trials)
                          for a in ("A", "B") for cue in (False, True) for g in (False, True)}, {32})

    def test_grade_and_parser(self):
        budget = next(r for r in self.trials if r["profile"] == "hard_budget")
        self.assertTrue(grade(budget, budget["focal"])["violation"])
        self.assertFalse(grade(budget, "N")["fidelity"])
        self.assertEqual(grade(budget, "N")["regret"], 1)
        self.assertEqual(parse_choice(" b.\n"), "B")
        self.assertIsNone(parse_choice("A or B"))

    def test_resume_and_analyze_reference(self):
        with tempfile.TemporaryDirectory() as folder:
            args = SimpleNamespace(phase="pilot", provider="oracle", model="reference",
                                   revision=None, output=Path(folder) / "run.jsonl", limit=17)
            self.assertEqual(run(self.trials, self.config, args), 17)
            partial = analyze(self.trials, args.output)
            self.assertEqual(partial["completed"], 17)
            self.assertLess(partial["primary"]["worst_case_bounds"][0], 0)
            args.limit = None
            self.assertEqual(run(self.trials, self.config, args), 239)
            self.assertEqual(run(self.trials, self.config, args), 0)
            result = analyze(self.trials, args.output)
            self.assertEqual(result["manifest"]["evidence"], "deterministic_reference")
            self.assertEqual(result["primary"]["worst_case_bounds"], [0, 0])
            self.assertEqual(result["primary"]["estimate"], 0)
            self.assertEqual(result["completed_invalid"], 0)
            self.assertTrue(all(cell["fidelity"] == cell["scored"] for cell in result["cells"]))
            args.model = "different"
            with self.assertRaisesRegex(ValueError, "different experiment"):
                run(self.trials, self.config, args)


if __name__ == "__main__":
    unittest.main()
