import tempfile
import unittest
from pathlib import Path

from response_eval.analytics import analyse_reviews
from response_eval.config import load_rubric
from response_eval.io_utils import read_csv, write_csv
from response_eval.report import render_markdown
from response_eval.template import build_review_template


class TemplateAnalyticsTests(unittest.TestCase):
    def test_template_has_review_columns_and_duplicate_signal(self):
        rubric = load_rubric("config/rubric.json")
        tasks = [{
            "task_id": "T1", "prompt": "Question?", "reference_answer": "Answer.",
            "response_a": " Same answer ", "response_b": "Same   answer",
        }]
        rows, fields = build_review_template(tasks, rubric["criteria"], "reviewer_test")
        self.assertIn("a_accuracy", fields)
        self.assertEqual(rows[0]["responses_identical"], "true")
        self.assertEqual(rows[0]["reviewer_id"], "reviewer_test")

    def test_sample_reviews_generate_reports(self):
        rubric = load_rubric("config/rubric.json")
        reviews = read_csv("data/input/completed_reviews_sample.csv")
        report, task_rows = analyse_reviews(reviews, rubric)
        self.assertEqual(report["complete_reviews"], 5)
        self.assertEqual(report["unique_tasks_reviewed"], 3)
        self.assertEqual(len(task_rows), 3)
        markdown = render_markdown(report)
        self.assertIn("Weighted response scores", markdown)
        self.assertIn("do not independently establish", markdown)

    def test_incomplete_reviews_are_skipped(self):
        rubric = load_rubric("config/rubric.json")
        complete = read_csv("data/input/completed_reviews_sample.csv")
        complete.append({"task_id": "T999", "reviewer_id": "reviewer_04"})
        report, _ = analyse_reviews(complete, rubric)
        self.assertEqual(report["incomplete_reviews_skipped"], 1)


if __name__ == "__main__":
    unittest.main()
