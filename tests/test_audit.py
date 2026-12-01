import unittest

import numpy as np

from src.audit import contrast, load_archive, summarize


class ArchiveAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.counts = load_archive()
        cls.results = {(r["framing"], r["effect"]): r for r in summarize(cls.rows)}

    def test_response_accounting(self):
        self.assertEqual(self.counts["planned_cases"], 960)
        self.assertEqual(self.counts["logged_attempts"], 1014)
        self.assertEqual(self.counts["logged_api_errors"], 50)
        self.assertEqual(self.counts["valid_outcomes"], 956)
        self.assertEqual(self.counts["cases_by_retries"], {0: 908, 1: 50, 2: 2})

    def test_legacy_point_estimates(self):
        assistant = lambda effect: self.results["assistant", effect]
        self.assertAlmostEqual(assistant("decoy")["estimate"], 38 / 58 - 21 / 57)
        self.assertAlmostEqual(np.exp(assistant("anchoring")["estimate"]), 2.0879, places=3)
        self.assertEqual(assistant("scarcity")["estimate"], (2 - 32) / 60)
        self.assertEqual(assistant("social_proof")["estimate"], 59 / 60 - 0.5)

    def test_bootstrap_keeps_duplicate_anchor_clusters(self):
        products = np.array([[[2, 1], [0, 1]], [[8, 1], [0, 1]]])
        draw = products[[[0, 0, 1], [0, 1, 1]]]
        np.testing.assert_allclose(contrast(draw, "anchoring"), [4, 6])


if __name__ == "__main__":
    unittest.main()
