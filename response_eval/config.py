"""Load and validate the evaluation rubric configuration."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DEFAULT_RUBRIC_PATH = Path("config/rubric.json")


def load_rubric(path: str | Path = DEFAULT_RUBRIC_PATH) -> dict[str, Any]:
    """Load a rubric JSON file and validate its criteria and weights."""
    rubric_path = Path(path)
    try:
        rubric = json.loads(rubric_path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"Rubric file not found: {rubric_path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Rubric file contains invalid JSON: {exc}") from exc

    criteria = rubric.get("criteria")
    if not isinstance(criteria, list) or not criteria:
        raise ValueError("Rubric must contain a non-empty 'criteria' list.")

    names: set[str] = set()
    total_weight = 0.0
    for criterion in criteria:
        name = str(criterion.get("name", "")).strip()
        if not name:
            raise ValueError("Every rubric criterion must have a name.")
        if name in names:
            raise ValueError(f"Duplicate rubric criterion: {name}")
        names.add(name)
        try:
            weight = float(criterion["weight"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Criterion '{name}' must have a numeric weight.") from exc
        if weight < 0:
            raise ValueError(f"Criterion '{name}' cannot have a negative weight.")
        total_weight += weight

    if abs(total_weight - 1.0) > 1e-6:
        raise ValueError(f"Rubric weights must total 1.0; received {total_weight:.4f}.")

    scale = rubric.get("scale", {})
    if scale.get("min", 1) != 1 or scale.get("max", 5) != 5:
        raise ValueError("This version expects a 1-to-5 rating scale.")
    return rubric
