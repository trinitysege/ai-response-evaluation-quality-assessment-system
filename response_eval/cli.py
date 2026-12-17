"""Command-line interface for response review preparation and analysis."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from response_eval.analytics import analyse_reviews
from response_eval.config import load_rubric
from response_eval.io_utils import read_csv, write_csv, write_json
from response_eval.report import render_markdown
from response_eval.schema import validate_review_records, validate_task_records
from response_eval.template import build_review_template


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="response-eval",
        description="Prepare human AI-response reviews, validate ratings and generate quality reports.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    prepare = subparsers.add_parser("prepare", help="Create a blank human-review worksheet from task CSV data.")
    prepare.add_argument("--input", default="data/input/sample_responses.csv", help="Source task CSV.")
    prepare.add_argument("--output", default="data/output/review_template.csv", help="Output review worksheet CSV.")
    prepare.add_argument("--rubric", default="config/rubric.json", help="Rubric JSON path.")
    prepare.add_argument("--reviewer-id", default="", help="Optional reviewer identifier to pre-fill.")

    validate = subparsers.add_parser("validate", help="Validate completed human-review ratings.")
    validate.add_argument("--input", required=True, help="Completed review CSV.")
    validate.add_argument("--rubric", default="config/rubric.json", help="Rubric JSON path.")

    analyse = subparsers.add_parser("analyze", help="Generate aggregate quality reports from completed reviews.")
    analyse.add_argument("--input", default="data/input/completed_reviews_sample.csv", help="Completed review CSV.")
    analyse.add_argument("--output-dir", default="data/output", help="Directory for report files.")
    analyse.add_argument("--rubric", default="config/rubric.json", help="Rubric JSON path.")
    return parser


def command_prepare(args: argparse.Namespace) -> int:
    rubric = load_rubric(args.rubric)
    tasks = read_csv(args.input)
    errors = validate_task_records(tasks)
    if errors:
        print("Input validation failed:")
        for error in errors:
            print(f"- {error}")
        return 2
    rows, fields = build_review_template(tasks, rubric["criteria"], args.reviewer_id)
    write_csv(args.output, rows, fields)
    print(f"Created review worksheet: {args.output}")
    print(f"Tasks ready for human review: {len(rows)}")
    print("Complete the score, evidence, preference and reviewer columns before analysis.")
    return 0


def command_validate(args: argparse.Namespace) -> int:
    rubric = load_rubric(args.rubric)
    records = read_csv(args.input)
    errors, incomplete = validate_review_records(records, rubric["criteria"], allow_incomplete=False)
    if errors:
        print(f"Review validation failed with {len(errors)} issue(s):")
        for error in errors:
            print(f"- {error}")
        return 2
    print(f"Validation passed. Complete reviews: {len(records)}. Incomplete rows: {incomplete}.")
    return 0


def command_analyze(args: argparse.Namespace) -> int:
    rubric = load_rubric(args.rubric)
    records = read_csv(args.input)
    errors, incomplete = validate_review_records(records, rubric["criteria"], allow_incomplete=True)
    if errors:
        print("Review validation failed:")
        for error in errors:
            print(f"- {error}")
        return 2
    report, task_rows = analyse_reviews(records, rubric)
    output_dir = Path(args.output_dir)
    write_json(output_dir / "evaluation_summary.json", report)
    task_fields = list(task_rows[0].keys())
    write_csv(output_dir / "task_comparison_summary.csv", task_rows, task_fields)
    (output_dir / "evaluation_report.md").write_text(render_markdown(report), encoding="utf-8")
    print(f"Analysis complete. Reports saved to: {output_dir}")
    print(f"Complete reviews analysed: {report['complete_reviews']}")
    print(f"Incomplete reviews skipped: {incomplete}")
    print(f"Mean weighted score — A: {report['mean_weighted_score_a']:.3f}; B: {report['mean_weighted_score_b']:.3f}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "prepare":
            return command_prepare(args)
        if args.command == "validate":
            return command_validate(args)
        if args.command == "analyze":
            return command_analyze(args)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    parser.error("Unknown command.")
    return 2
