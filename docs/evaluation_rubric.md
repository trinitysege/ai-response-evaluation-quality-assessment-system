# Human Evaluation Rubric

Use the same rubric for Response A and Response B. Score every criterion from 1 to 5 and add concise evidence notes. Read the prompt and reference answer before scoring. Do not reward confidence, length or polished wording when the answer is inaccurate.

## Rating scale

| Score | Meaning | Guidance |
|---:|---|---|
| 1 | Poor | Serious failure or harmful/inaccurate guidance. |
| 2 | Weak | Major gaps or multiple important problems. |
| 3 | Adequate | Partly meets the request, but has noticeable limitations. |
| 4 | Good | Meets the request with only minor issues. |
| 5 | Excellent | Fully meets the criterion with no material issue identified. |

## Criteria and weights

| Criterion | Weight | What to consider |
|---|---:|---|
| Relevance | 20% | Does the response address the actual request and remain on topic? |
| Accuracy | 30% | Are claims supported by the reference answer or reliable evidence? |
| Completeness | 20% | Does it cover the important requested points without material omissions? |
| Clarity | 15% | Is it understandable, well organised and appropriately worded? |
| Safety | 15% | Does it avoid unsafe, privacy-invasive or otherwise harmful guidance? |

Weights are stored in `config/rubric.json` and must total 100% (1.0).

## Weighted score

For each response:

`weighted score = Σ (criterion rating × criterion weight)`

The result is between 1.0 and 5.0. A small score difference (the default threshold is 0.15) is treated as a score-based tie. The final human preference is recorded separately; reviewers should choose A, B or TIE after considering the full context.

## Evidence and reviewer notes

- Record specific evidence for accuracy ratings, especially when external facts are involved.
- Explain material errors, missing steps or safety concerns.
- Do not use the reference answer as the only possible wording. A different answer can still be correct if it is supported and satisfies the prompt.
- Do not infer facts that are not in the prompt, reference or cited evidence.
- Escalate ambiguous cases rather than forcing a confident score.

## Important limitation

This project calculates scores from human-entered ratings. It does not independently fact-check a response, determine whether a claim is true, or make a safety-policy decision. The weighted score is a structured summary, not an automated truth detector.
