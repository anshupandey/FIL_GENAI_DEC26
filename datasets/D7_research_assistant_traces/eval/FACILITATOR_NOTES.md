# Facilitator notes (do not distribute to participants)

## Files
- `golden_dataset.jsonl`: 166 questions with reference answer, reference values, numeric tolerance and the expected tool calls. Categories: {"qualitative": 20, "multi_company": 12, "margin": 20, "yoy_growth": 22, "segment": 12, "trend": 14, "lookup": 22, "comparison": 16, "unanswerable": 12, "guidance": 16}.
- `trace_failure_labels.csv`: one row per trace: the golden question it ran, whether the answer is correct, the failure mode, the first span where it went wrong, and actual versus expected tool calls.
- `human_ratings.csv`: 300 traces rated 1 to 5 by three raters on correctness, faithfulness and completeness.
- `expected_metrics.json`: the business scorecard, accuracy by category and version, failure-mode counts and rater agreement, all computed from the files above.

## Failure modes planted in the traces
{"none": 404, "arithmetic_error": 55, "wrong_period": 27, "answered_unanswerable": 38, "correct_inefficient": 27, "timeout": 16, "hallucinated_number": 29, "tool_loop": 25, "partial_answer": 14, "unsupported_claim": 5}

- **wrong_period:** a financials call asks for the previous quarter or the year-ago quarter. The answer is faithful to what the tool returned and wrong for the question. Output-only metrics miss it; the span arguments show it.
- **hallucinated_number / answered_unanswerable:** no tool call at all before the answer.
- **arithmetic_error:** the calculator call is missing and the model did the percentage itself.
- **tool_loop:** the same tool call repeated 6 to 11 times. About half end at the iteration limit with status ERROR; the rest reach a correct answer at several times the normal cost.
- **correct_inefficient:** a tool argument validation error followed by a successful retry. The answer is right; trajectory efficiency is not.
- **partial_answer:** only the first half of a two-part question is answered.
- **unsupported_claim:** on qualitative questions the stated margin driver does not appear in the transcript.
- **timeout:** the last tool call fails after 8 seconds.

## The regression to find
Agent version 1.3.0 (prompt v1.3) is worse than 1.2.4 on calculation questions: it tends to skip the calculator. Accuracy by category and version is in `expected_metrics.json`; the gap shows in margin, yoy_growth and segment. Overall accuracy: v1.2 0.74, v1.3 0.657. A CI gate on the golden dataset by category would have blocked the release; a gate on overall accuracy with a loose threshold might not.

## Rater behaviour
- rater_a is strict and consistent, and leaves a short comment on failures.
- rater_b is lenient, and scores correctness generously on wrong_period and partial_answer because the answer looks plausible.
- rater_c is noisy.
Agreement figures are in `expected_metrics.json`. For judge calibration, rater_a or the majority vote is the sensible reference; calibrating against rater_b teaches the judge to pass wrong-period answers.

## Business scorecard
Overall: {"runs": 640, "with_feedback": 534, "acceptance_rate": 0.637, "edit_rate": 0.159, "rejection_rate": 0.204, "error_rate": 0.037, "p50_latency_ms": 5052, "p95_latency_ms": 20886, "mean_tokens": 5645, "total_cost_usd": 15.1729, "cost_per_accepted_answer_usd": 0.0446, "minutes_saved_total": 3199}

Feedback is missing on about one run in six, and errors are over-represented among runs with no feedback, so acceptance rate computed only on runs with feedback flatters the agent.
