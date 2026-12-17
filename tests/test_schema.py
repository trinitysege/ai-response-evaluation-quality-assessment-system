import unittest

from response_eval.config import load_rubric
from response_eval.io_utils import read_csv
from response_eval.schema import validate_review_records, validate_task_records


class SchemaTests(unittest.TestCase):
    def test_sample_task_csv_is_valid(self):
        rows = read_csv("data/input/sample_responses.csv")
        self.assertEqual(validate_task_records(rows), [])

    def test_duplicate_task_ids_are_reported(self):
        rows = [
            {"task_id": "X", "prompt": "p", "reference_answer": "r", "response_a": "a", "response_b": "b"},
            {"task_id": "X", "prompt": "p", "reference_answer": "r", "response_a": "a", "response_b": "b"},
        ]
        errors = validate_task_records(rows)
        self.assertTrue(any("duplicated" in error for error in errors))

    def test_invalid_score_is_reported(self):
        rubric = load_rubric("config/rubric.json")
        row = {"task_id": "X", "reviewer_id": "R", "preferred_response": "A"}
        for response in ("a", "b"):
            for criterion in rubric["criteria"]:
                row[f"{response}_{criterion['name']}"] = "5"
        row["a_accuracy"] = "6"
        errors, _ = validate_review_records([row], rubric["criteria"])
        self.assertTrue(any("a_accuracy" in error for error in errors))

    def test_incomplete_rows_can_be_counted(self):
        rubric = load_rubric("config/rubric.json")
        errors, incomplete = validate_review_records([{"task_id": "X"}], rubric["criteria"], allow_incomplete=True)
        self.assertEqual(errors, [])
        self.assertEqual(incomplete, 1)


if __name__ == "__main__":
    unittest.main()
