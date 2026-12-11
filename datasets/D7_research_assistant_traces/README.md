# Research assistant traces and ratings

Synthetic training data. Every company, executive, analyst and firm is fictional.

Research Desk is an internal agent that answers equity analysts' questions about covered companies. It has four tools: `get_financials`, `search_transcript`, `list_companies` and `calculator`. This pack contains its knowledge sources and a capture of its production runs.

| File | What it is |
|---|---|
| `company_financials.csv` | Reported quarterly financials for 24 companies in six sectors, Q4 2024 to Q3 2026 (192 rows): income statement lines, EPS, cash flow, segment revenue, buybacks, headcount and the revenue guidance range given the quarter before. |
| `earnings_call_transcripts.jsonl` | 96 earnings call transcripts (the four most recent quarters for each company): operator, prepared remarks and analyst Q&A, one speaker segment per entry. |
| `agent_traces.jsonl` | 640 agent runs over four weeks from two agent versions. Each trace has the question, the final answer, status, latency, tokens, cost, analyst feedback and a span tree (agent, LLM and tool spans with OpenTelemetry-style GenAI attributes, tool arguments and results). |

All amounts are in USD millions except per-share figures.

The `eval/` folder holds the evaluation assets. `eval/FACILITATOR_NOTES.md` is for instructors only.
