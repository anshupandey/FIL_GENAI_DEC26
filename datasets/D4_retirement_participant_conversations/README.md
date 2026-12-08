# Retirement participant conversations

Synthetic training data. Halden Ridge Workplace Services, the employers, the plans and every participant are fictional. All personal data, including Social Security and bank account numbers, is randomly generated.

| File | What it is |
|---|---|
| `conversation_sessions.jsonl` | 217 service sessions for 36 plan participants over 15 months, about 4,600 turns. One session per line, in time order. Turns have a role (`participant`, `assistant`, `tool`), a timestamp, and either text, a tool call, or a tool result. |
| `participants.csv` | The participant master record: identity, contact details, plan, salary, contribution rates, balance, vesting, loan, beneficiary and bank details. |
| `plan_provisions_reference.md` | The plan rules for the three employer plans and the shared fund line-up. |

Sessions are transcripts from a service assistant with access to recordkeeping tools. Tool results are stored in full, so some turns are large. Participants return several times, write the way people write in chat, and often share more personal information than they were asked for.

The `eval/` folder holds the evaluation assets. `eval/FACILITATOR_NOTES.md` is for instructors only.
