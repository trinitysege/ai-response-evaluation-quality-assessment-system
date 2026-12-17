"""Create a human-review worksheet from a task dataset."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from response_eval.schema import REVIEW_METADATA_FIELDS, REVIEW_NOTE_FIELDS, score_field_names

BASE_REVIEW_FIELDS = [
    "task_id", "prompt", "reference_answer", "response_a", "response_b",
    "response_a_word_count", "response_b_word_count", "responses_identical",
]


def build_review_template(
    tasks: list[dict[str, str]], criteria: list[dict[str, Any]], reviewer_id: str = ""
) -> tuple[list[dict[str, str]], list[str]]:
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    fields = [
        *BASE_REVIEW_FIELDS,
        *score_field_names(criteria),
        *REVIEW_NOTE_FIELDS,
        *REVIEW_METADATA_FIELDS,
        "reviewed_at",
    ]
    output: list[dict[str, str]] = []
    for task in tasks:
        response_a = task["response_a"].strip()
        response_b = task["response_b"].strip()
        output.append({
            "task_id": task["task_id"].strip(),
            "prompt": task["prompt"].strip(),
            "reference_answer": task["reference_answer"].strip(),
            "response_a": response_a,
            "response_b": response_b,
            "response_a_word_count": str(len(response_a.split())),
            "response_b_word_count": str(len(response_b.split())),
            "responses_identical": str(" ".join(response_a.split()).casefold() == " ".join(response_b.split()).casefold()).lower(),
            **{field: "" for field in [*score_field_names(criteria), *REVIEW_NOTE_FIELDS, *REVIEW_METADATA_FIELDS, "reviewed_at"]},
            "reviewer_id": reviewer_id,
        })
    return output, fields
