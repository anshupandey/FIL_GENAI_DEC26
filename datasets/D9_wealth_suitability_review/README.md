# D9: Wealth suitability review

A fictional wealth manager's position data as at 2026-09-30, prepared for its quarterly suitability review. Every firm, client, issuer and instrument is invented.

| File | Rows | What it is | Source system in the story |
|---|---|---|---|
| `clients.csv` | 120 | Clients, their risk profile and adviser | Client relationship system |
| `advisers.csv` | 12 | Advisers and branches | HR extract |
| `accounts.csv` | 228 | Accounts by client | Custody platform |
| `positions.csv` | 1286 | Market value by account and instrument | Custody platform |
| `instruments.csv` | 43 | Instrument master: name, asset class label, risk rating, issuer | Product governance spreadsheet |
| `issuers.csv` | 37 | Issuers and their immediate parent | Credit risk team |
| `fund_holdings.csv` | 45 | What each fund holds, by weight | Fund fact sheets, keyed by hand |
| `suitability_policy.csv` | 4 | Limits by risk profile | Advice policy |
| `product_taxonomy.csv` | 20 | Product types, their other names and how they nest | Product governance |
| `documents/` | 28 | Product fact sheets as text | Product providers |
| `eval/questions.csv` | 24 | Review questions with gold answers, by category | Prepared for the course |
| `eval/gold_triples.csv` | 152 | Facts stated in the fact sheets | Prepared for the course |

Notes
- The sovereign issuer is exempt from the issuer concentration limit.
- Fund holdings are top holdings only; weights do not sum to 100.
- The data contains defects, as real extracts do. Finding them is part of Notebook 2.5.
- `eval/FACILITATOR_NOTES.md` is for instructors and should not be distributed.
