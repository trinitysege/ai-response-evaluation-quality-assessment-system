# Project Walkthrough

## What this project demonstrates

The application supports a repeatable human-in-the-loop workflow for comparing two candidate AI responses to the same prompt. It creates a structured review worksheet, validates reviewer-entered scores, calculates weighted rubric scores, compares those scores with the reviewer's overall preference, and writes summary reports.

## Main workflow

1. Prepare a review worksheet from `data/input/sample_responses.csv`.
2. A human evaluator reads the prompt, reference answer and both responses.
3. The evaluator fills ratings from 1 to 5 for relevance, accuracy, completeness, clarity and safety for both responses.
4. The evaluator records evidence notes, chooses A, B or TIE, and enters a reviewer identifier.
5. Validate the completed worksheet.
6. Analyse the ratings and inspect the CSV, JSON and Markdown reports.

## Commands

```bash
python -m response_eval prepare --input data/input/sample_responses.csv --output data/output/review_template.csv --reviewer-id reviewer_01
python -m response_eval validate --input data/output/review_template.csv
python -m response_eval analyze --input data/input/completed_reviews_sample.csv --output-dir data/output
python -m unittest discover -s tests -v
```

The sample review file contains fictional, illustrative ratings so the analysis command can be demonstrated immediately. Replace them with genuine evaluations for any real study.

## Interview explanation

"I built a Python-based human-in-the-loop evaluation tool for comparing AI-generated responses. It prepares standardised review sheets, validates rubric ratings, calculates weighted quality scores, compares the calculated scores with a reviewer's overall preference, and generates task-level and dataset-level reports. I included unit tests and a GitHub Actions workflow. The system does not claim to automatically determine truth; factual accuracy and safety are assessed by human reviewers using evidence and documented criteria."
