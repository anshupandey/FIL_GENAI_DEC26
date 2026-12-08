# Withdrawal and payment events

Synthetic training data. Halden Ridge Brokerage Services and every client, payee, bank and employee are fictional.

| File | What it is |
|---|---|
| `webhook_events.jsonl` | About 3,300 webhook deliveries from the Money Movement platform between 9 and 20 November 2026, in the order received. Each line has the receive time, the HTTP headers and the raw body as a string. |
| `payments_ledger.db` | SQLite snapshot taken before the first event: accounts and available cash, beneficiaries, the approver register, and five months of earlier requests, approvals and ledger entries. |
| `disbursement_approval_policy.md` | The approval and release standard: intake rules, required checks, approval levels, cut-off times and ledger treatment. |
| `webhook_config.json` | Signing scheme, timestamp tolerance, the two signing secrets and their validity windows, payload versions and fee table. |

Bodies come from two producers: the current platform (schema 2.0) and a legacy gateway (version 1) that uses different field names and sends amounts in cents. The stream is a raw capture and includes whatever a webhook endpoint sees in production.

The `eval/` folder holds the evaluation assets. `eval/FACILITATOR_NOTES.md` and `eval/reference_processor.py` are for instructors only.
