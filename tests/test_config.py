import tempfile
import unittest
from pathlib import Path

from response_eval.config import load_rubric


class ConfigTests(unittest.TestCase):
    def test_default_rubric_loads_and_weights_total_one(self):
        rubric = load_rubric("config/rubric.json")
        self.assertAlmostEqual(sum(item["weight"] for item in rubric["criteria"]), 1.0)

    def test_invalid_weight_total_is_rejected(self):
        content = '{"criteria":[{"name":"accuracy","weight":0.5}]}'
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "rubric.json"
            path.write_text(content, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "weights must total 1.0"):
                load_rubric(path)


if __name__ == "__main__":
    unittest.main()
