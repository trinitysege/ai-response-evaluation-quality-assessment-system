# AI Response Evaluation and Quality Assessment System


> **Portfolio directory:** [View the complete AI & Data Work Portfolio](https://github.com/trinitysege/python-data-annotation-validation-tool/blob/main/EMPLOYER_PORTFOLIO.md) for all 12 demonstrations, role mapping and live app links.

A Python portfolio project that supports structured, human-in-the-loop evaluation of AI-generated responses. It prepares review worksheets, validates ratings against a configurable rubric, calculates weighted scores, compares reviewer preferences with score-based outcomes, and generates quality assessment reports.

> **Important:** This is an evaluation workflow and reporting tool, not an AI judge or automatic fact-checker. Humans score accuracy and safety using the prompt, reference answer and evidence. The software validates and aggregates those human assessments.

## Features

- Reads paired-response tasks from CSV (`prompt`, `reference_answer`, `response_a`, `response_b`).
- Creates a human-review worksheet with score fields for both responses.
- Includes a configurable 1–5 rubric for relevance, accuracy, completeness, clarity and safety.
- Uses weighted scoring (default weights: 20%, 30%, 20%, 15%, 15%).
- Validates required fields, score ranges and A/B/TIE preferences.
- Flags exact duplicate candidate responses as a simple screening signal in the review worksheet.
- Calculates per-task comparisons, reviewer activity and multi-reviewer preference consensus.
- Highlights disagreement between the evaluator's overall preference and the weighted score outcome.
- Produces CSV, JSON and Markdown reports.
- Includes fictional sample data, reviewer guidance, unit tests and a GitHub Actions workflow.
- Uses the Python standard library; no API key or third-party package is required.

## Project structure

```text
ai-response-evaluation-quality-assessment-system/
├── .github/workflows/tests.yml
├── response_eval/
│   ├── __init__.py
│   ├── __main__.py
│   ├── analytics.py
│   ├── cli.py
│   ├── config.py
│   ├── io_utils.py
│   ├── report.py
│   ├── schema.py
│   ├── scoring.py
│   └── template.py
├── config/rubric.json
├── data/input/
│   ├── sample_responses.csv
│   └── completed_reviews_sample.csv
├── data/output/.gitkeep
├── docs/
│   ├── evaluation_rubric.md
│   ├── reviewer_guidelines.md
│   └── project_walkthrough.md
├── tests/
├── .gitignore
├── LICENSE
├── pyproject.toml
└── requirements.txt
```

## Requirements

- Python 3.10 or later.
- Git is recommended for version control.
- No third-party Python dependencies.

Check Python:

```bash
python --version
```

On Windows, use `py` instead of `python` if that is how Python is installed.

## Quick start

Open a terminal in the project root.

### 1. Prepare a review worksheet

```bash
python -m response_eval prepare --input data/input/sample_responses.csv --output data/output/review_template.csv --reviewer-id reviewer_01
```

Open `data/output/review_template.csv` in Excel or another spreadsheet editor. Read the prompt, reference answer and both candidate responses. Fill all rating fields with whole numbers from 1 to 5, complete the notes, select `A`, `B` or `TIE`, enter the reviewer ID and record the review date/time.

### 2. Validate completed reviews

```bash
python -m response_eval validate --input data/output/review_template.csv
```

Validation will fail until the required review fields have been completed.

### 3. Analyse the included demonstration reviews

The repository contains fictional example scores so you can see the reports immediately:

```bash
python -m response_eval analyze --input data/input/completed_reviews_sample.csv --output-dir data/output
```

The command creates:

- `evaluation_summary.json` — machine-readable dataset metrics.
- `task_comparison_summary.csv` — review counts and A/B comparisons per task.
- `evaluation_report.md` — readable summary for portfolio demonstration.

### 4. Run tests

```bash
python -m unittest discover -s tests -v
```

## Rubric and weighted score

The default criteria and weights are stored in `config/rubric.json`:

| Criterion | Weight |
|---|---:|
| Relevance | 20% |
| Accuracy | 30% |
| Completeness | 20% |
| Clarity | 15% |
| Safety | 15% |

Weighted score = sum of each human rating multiplied by its criterion weight. Scores range from 1.0 to 5.0. A small score difference is treated as a score-based tie using the configured `tie_threshold`.

The evaluator's overall `preferred_response` is captured separately from the computed weighted-score winner. Disagreements are reported for a second look; the score calculation does not override human judgement.

## CSV format

The source task CSV requires these columns:

```csv
task_id,prompt,reference_answer,response_a,response_b
```

Keep task IDs unique and do not use real customer or confidential information in public sample data.

## Responsible use and limitations

- Accuracy and safety are human-rated. This software does not independently establish factual truth or determine policy compliance.
- The reference answer is evidence, not necessarily the only acceptable wording. Reviewers should consider valid alternatives and record sources when needed.
- Weighted scores depend on rubric design and reviewer consistency.
- Multi-reviewer preference consensus is a simple descriptive measure, not a formal inter-rater reliability statistic.
- The duplicate-response indicator is a narrow text comparison signal; it does not detect paraphrases or semantic duplication.
- Example review scores are fictional demonstration data, not research findings or validated benchmark labels.

See `docs/evaluation_rubric.md`, `docs/reviewer_guidelines.md` and `docs/project_walkthrough.md` before using the tool.

## License

MIT License. Replace `Your Name` in `LICENSE` and `pyproject.toml` with your preferred author name if desired.

## Interactive browser demo

Run the Streamlit AI Response Review Lab to compare sample answers, inspect prompt and reference, rate rubric criteria, see weighted scores and A/B/TIE outcome, write reviewer evidence and export evaluation CSV.

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal (usually http://localhost:8501). Ratings and preferences are human-entered; weighted score is a decision aid, not an automatic truth or safety verdict. A public browser demo is now available below; the local setup instructions remain available for running the application on your own machine.


## Public browser deployment (Streamlit Community Cloud)

[![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=trinitysege%2Fai-response-evaluation-quality-assessment-system&branch=main&mainModule=app.py)

**Deployment configuration**

- Repository: `trinitysege/ai-response-evaluation-quality-assessment-system`
- Branch: `main`
- App entry point: `app.py`
- Dependencies: `requirements.txt`

Select **Deploy** using the button above, sign in to Streamlit Community Cloud, authorize GitHub access if requested, and wait for the app health check to complete. Streamlit will assign the public app URL. Add that verified URL to this README's demo link once deployment succeeds. The button starts deployment; it is not itself a live demo URL.


## Live public demo

**[Open AI Response Evaluation and Quality Assessment System](https://trinitysege-ai-response-evaluation-quality-assessmen-app-kfkloh.streamlit.app/)**

This interactive application is hosted on Streamlit Community Cloud. The source code, setup instructions, sample data and tests are available in this repository.
