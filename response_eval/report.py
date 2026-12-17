"""Render a readable Markdown summary report."""

from __future__ import annotations

from typing import Any


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# {report['project']} — Evaluation Report",
        "",
        "## Dataset overview",
        f"- Complete reviews analysed: **{report['complete_reviews']}**",
        f"- Incomplete reviews skipped: **{report['incomplete_reviews_skipped']}**",
        f"- Unique tasks reviewed: **{report['unique_tasks_reviewed']}**",
        f"- Unique reviewers: **{report['unique_reviewers']}**",
        "",
        "## Weighted response scores",
        "| Response | Mean weighted score (1–5) |",
        "|---|---:|",
        f"| A | {report['mean_weighted_score_a']:.3f} |",
        f"| B | {report['mean_weighted_score_b']:.3f} |",
        "",
        "## Mean criterion ratings",
        "| Criterion | Response A | Response B |",
        "|---|---:|---:|",
    ]
    for name, values in report["criterion_means"].items():
        lines.append(f"| {name.replace('_', ' ').title()} | {values['A']:.3f} | {values['B']:.3f} |")

    lines.extend([
        "",
        "## Human preference and score comparison",
        f"- Human preference counts: A **{report['human_preferences']['A']}**, B **{report['human_preferences']['B']}**, Tie **{report['human_preferences']['TIE']}**.",
        f"- Score-based outcomes: A **{report['score_based_outcomes']['A']}**, B **{report['score_based_outcomes']['B']}**, Tie **{report['score_based_outcomes']['TIE']}**.",
        f"- Human preference / weighted-score disagreements: **{report['preference_score_disagreements']}** ({report['preference_score_disagreement_rate']:.1%}).",
    ])
    if report["mean_multi_reviewer_preference_consensus"] is not None:
        lines.append(f"- Mean multi-reviewer preference consensus: **{report['mean_multi_reviewer_preference_consensus']:.1%}**.")
    lines.extend([
        "",
        "## Reviewer activity",
        "| Reviewer | Complete reviews |",
        "|---|---:|",
    ])
    for reviewer, count in report["reviewer_review_counts"].items():
        lines.append(f"| {reviewer} | {count} |")
    lines.extend(["", "> **Interpretation:** " + report["interpretation_note"], ""])
    return "\n".join(lines)
