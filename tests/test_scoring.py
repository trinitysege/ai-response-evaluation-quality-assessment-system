import unittest

from response_eval.scoring import score_winner, weighted_score


class ScoringTests(unittest.TestCase):
    def test_weighted_score(self):
        criteria = [{"name": "accuracy", "weight": 0.6}, {"name": "clarity", "weight": 0.4}]
        row = {"a_accuracy": "5", "a_clarity": "3"}
        self.assertEqual(weighted_score(row, "A", criteria), 4.2)

    def test_score_winner_and_tie(self):
        self.assertEqual(score_winner(4.5, 4.0), "A")
        self.assertEqual(score_winner(3.8, 4.2), "B")
        self.assertEqual(score_winner(4.0, 4.1), "TIE")


if __name__ == "__main__":
    unittest.main()
