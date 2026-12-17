"""Input and completed-review validation."""

from __future__ import annotations

from collections import Counter
from typing import Any

TASK_REQUIRED_FIELDS = ["task_id", "prompt", "reference_answer", "response_a", "response_b"]
REVIEW_METADATA_FIELDS = ["reviewer_id", "preferred_response", "preference_reason"]
REVIEW_NOTE_FIELDS = ["a_strengths", "a_issues", "a_evidence", "b_strengths", "b_issues", "b_evidence"]


def score_field_names(criteria: list[dict[str, Any]]) -> list[str]:
    return [f"{response.lower()}_{criterion['name']}" for response in ("A", "B") for criterion in criteria]


def validate_task_records(records: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    if not records:
        return ["Input CSV contains no data rows."]

    counts = Counter((row.get("task_id") or "").strip() for row in records)
    for index, row in enumerate(records, start=2):
        for field in TASK_REQUIRED_FIELDS:
            if not (row.get(field) or "").strip():
                errors.append(f"Row {index}: required field '{field}' is blank.")
        task_id = (row.get("task_id") or "").strip()
        if task_id and counts[task_id] > 1:
            errors.append(f"Row {index}: task_id '{task_id}' is duplicated.")
    return errors


def validate_review_records(
    records: list[dict[str, str]], criteria: list[dict[str, Any]], allow_incomplete: bool = False
) -> tuple[list[str], int]:
    """Validate filled review rows; optionally count and skip unfinished rows."""
    errors: list[str] = []
    incomplete = 0
    score_fields = score_field_names(criteria)
    required = ["task_id", "reviewer_id", "preferred_response", *score_fields]
    if not records:
        return ["Review CSV contains no data rows."], 0

    for index, row in enumerate(records, start=2):
        missing = [field for field in required if not (row.get(field) or "").strip()]
        if missing:
            incomplete += 1
            if allow_incomplete:
                continue
            errors.append(f"Row {index}: incomplete review; missing {', '.join(missing)}.")
            continue

        preference = row["preferred_response"].strip().upper()
        if preference not in {"A", "B", "TIE"}:
            errors.append(f"Row {index}: preferred_response must be A, B or TIE.")

        for field in score_fields:
            raw_value = row[field].strip()
            try:
                value = int(raw_value)
            except ValueError:
                errors.append(f"Row {index}: '{field}' must be a whole number from 1 to 5.")
                continue
            if value < 1 or value > 5:
                errors.append(f"Row {index}: '{field}' must be between 1 and 5.")

    return errors, incomplete
