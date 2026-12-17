"""Aggregate reviewer assessments into task and dataset metrics."""

from __future__ import annotations

from collections import Counter, defaultdict
from statistics import mean
from typing import Any

from response_eval.scoring import score_winner, weighted_score


def analyse_reviews(
    records: list[dict[str, str]], rubric: dict[str, Any]
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    criteria = rubric["criteria"]
    complete: list[dict[str, str]] = []
    incomplete_count = 0
    score_fields = [f"{r}_{c['name']}" for r in ("a", "b") for c in criteria]

    for row in records:
        if any(not (row.get(field) or "").strip() for field in ["task_id", "reviewer_id", "preferred_response", *score_fields]):
            incomplete_count += 1
            continue
        complete.append(row)

    if not complete:
        raise ValueError("No complete reviews found. Fill the score, preference and reviewer fields first.")

    criterion_means: dict[str, dict[str, float]] = {}
    for criterion in criteria:
        name = criterion["name"]
        criterion_means[name] = {
            response.upper(): round(mean(int(row[f"{response}_{name}"]) for row in complete), 3)
            for response in ("a", "b")
        }

    by_task: dict[str, list[dict[str, Any]]] = defaultdict(list)
    preference_counts = Counter()
    disagreement_count = 0
    scored_winners = Counter()
    reviewer_counts = Counter()

    for row in complete:
        task_id = row["task_id"].strip()
        score_a = weighted_score(row, "A", criteria)
        score_b = weighted_score(row, "B", criteria)
        calculated_winner = score_winner(score_a, score_b, float(rubric.get("tie_threshold", 0.15)))
        preference = row["preferred_response"].strip().upper()
        preference_counts[preference] += 1
        scored_winners[calculated_winner] += 1
        if preference != calculated_winner:
            disagreement_count += 1
        reviewer_counts[row["reviewer_id"].strip()] += 1
        by_task[task_id].append({
            "reviewer_id": row["reviewer_id"].strip(),
            "score_a": score_a,
            "score_b": score_b,
            "score_winner": calculated_winner,
            "preferred_response": preference,
        })

    task_rows: list[dict[str, Any]] = []
    consensus_values: list[float] = []
    for task_id, reviews in sorted(by_task.items()):
        task_preferences = Counter(review["preferred_response"] for review in reviews)
        consensus = round(max(task_preferences.values()) / len(reviews), 3) if len(reviews) > 1 else None
        if consensus is not None:
            consensus_values.append(consensus)
        task_rows.append({
            "task_id": task_id,
            "review_count": len(reviews),
            "mean_weighted_score_a": round(mean(review["score_a"] for review in reviews), 3),
            "mean_weighted_score_b": round(mean(review["score_b"] for review in reviews), 3),
            "human_preference_a": task_preferences["A"],
            "human_preference_b": task_preferences["B"],
            "human_preference_tie": task_preferences["TIE"],
            "reviewer_preference_consensus": consensus,
        })

    report = {
        "project": rubric.get("project_name", "AI Response Evaluation"),
        "complete_reviews": len(complete),
        "incomplete_reviews_skipped": incomplete_count,
        "unique_tasks_reviewed": len(by_task),
        "unique_reviewers": len(reviewer_counts),
        "mean_weighted_score_a": round(mean(weighted_score(row, "A", criteria) for row in complete), 3),
        "mean_weighted_score_b": round(mean(weighted_score(row, "B", criteria) for row in complete), 3),
        "criterion_means": criterion_means,
        "human_preferences": {key: preference_counts[key] for key in ("A", "B", "TIE")},
        "score_based_outcomes": {key: scored_winners[key] for key in ("A", "B", "TIE")},
        "preference_score_disagreements": disagreement_count,
        "preference_score_disagreement_rate": round(disagreement_count / len(complete), 3),
        "mean_multi_reviewer_preference_consensus": round(mean(consensus_values), 3) if consensus_values else None,
        "reviewer_review_counts": dict(sorted(reviewer_counts.items())),
        "interpretation_note": "Scores and preferences are human-entered assessments. Weighted scores summarise the rubric; they do not independently establish factual correctness or safety.",
    }
    return report, task_rows
