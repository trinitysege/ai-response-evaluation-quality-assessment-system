"""Calculate weighted scores from human-entered rubric ratings."""

from __future__ import annotations

from typing import Any


def weighted_score(row: dict[str, str], response: str, criteria: list[dict[str, Any]]) -> float:
    """Calculate a 1-to-5 weighted score for response A or B."""
    prefix = response.lower()
    total = 0.0
    for criterion in criteria:
        name = criterion["name"]
        total += int(row[f"{prefix}_{name}"]) * float(criterion["weight"])
    return round(total, 3)


def score_winner(score_a: float, score_b: float, tie_threshold: float = 0.15) -> str:
    """Return A, B or TIE using the configured small-margin threshold."""
    difference = score_a - score_b
    if abs(difference) <= tie_threshold:
        return "TIE"
    return "A" if difference > 0 else "B"
