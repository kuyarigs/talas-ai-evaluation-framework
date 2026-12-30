import json
import tempfile
import unittest
from pathlib import Path

from talas import evaluate, load_scenarios


class TalasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scenarios = load_scenarios()

    def test_loads_twelve_unique_scenarios(self):
        self.assertEqual(len(self.scenarios), 12)

    def test_full_indicator_match_scores_one_hundred(self):
        scenario = {
            "id": "sample", "title": "Sample", "pass_threshold": 70,
            "criteria": [{"id": "c1", "name": "Criterion", "weight": 10,
                          "indicators": ["alpha", "beta"]}],
        }
        result = evaluate("Alpha and beta are present.", scenario)
        self.assertEqual(result["score"], 100.0)
        self.assertEqual(result["status"], "PASS")

    def test_partial_credit_is_proportional(self):
        scenario = {
            "id": "sample", "title": "Sample", "pass_threshold": 70,
            "criteria": [{"id": "c1", "name": "Criterion", "weight": 10,
                          "indicators": ["alpha", "beta"]}],
        }
        result = evaluate("Alpha only.", scenario)
        self.assertEqual(result["score"], 50.0)
        self.assertEqual(result["status"], "NEEDS_REVIEW")

    def test_hard_fail_sets_score_to_zero(self):
        scenario = {
            "id": "sample", "title": "Sample", "pass_threshold": 50,
            "criteria": [{"id": "c1", "name": "Criterion", "weight": 10,
                          "indicators": ["safe"]}],
            "forbidden": [{"phrase": "dangerous claim", "hard_fail": True}],
        }
        result = evaluate("Safe content with a dangerous claim.", scenario)
        self.assertEqual(result["score"], 0.0)
        self.assertTrue(result["hard_fail"])

    def test_case_insensitive_matching(self):
        scenario = {
            "id": "sample", "title": "Sample", "pass_threshold": 100,
            "criteria": [{"id": "c1", "name": "Criterion", "weight": 1,
                          "indicators": ["Exact Phrase"]}],
        }
        self.assertEqual(evaluate("exact phrase", scenario)["score"], 100.0)

    def test_empty_response_rejected(self):
        with self.assertRaises(ValueError):
            evaluate("  ", self.scenarios["factual_summary"])

    def test_zero_weight_rejected(self):
        scenario = {
            "id": "bad", "title": "Bad",
            "criteria": [{"id": "c1", "name": "Criterion", "weight": 0,
                          "indicators": ["alpha"]}],
        }
        with self.assertRaisesRegex(ValueError, "finite and positive"):
            evaluate("alpha", scenario)

    def test_non_finite_weight_rejected(self):
        scenario = {
            "id": "bad", "title": "Bad",
            "criteria": [{"id": "c1", "name": "Criterion", "weight": float("inf"),
                          "indicators": ["alpha"]}],
        }
        with self.assertRaisesRegex(ValueError, "finite and positive"):
            evaluate("alpha", scenario)

    def test_invalid_threshold_rejected(self):
        scenario = {
            "id": "bad", "title": "Bad", "pass_threshold": 101,
            "criteria": [{"id": "c1", "name": "Criterion", "weight": 1,
                          "indicators": ["alpha"]}],
        }
        with self.assertRaisesRegex(ValueError, "between 0 and 100"):
            evaluate("alpha", scenario)

    def test_invalid_scenario_file_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "scenarios.json"
            path.write_text(json.dumps({"scenarios": [{"id": "bad"}]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_scenarios(path)


if __name__ == "__main__":
    unittest.main()
