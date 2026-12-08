# Brokerage service operations extract

Synthetic training data. Halden Ridge Financial Group is a fictional firm; every client, employee, account, security and counterparty is invented.

`brokerage_ops.db` is a SQLite extract of the retail brokerage servicing platform, taken at close of business 2026-11-27. Trading history starts 2025-06-02.

| Table | Rows (approx.) | Notes |
|---|---|---|
| clients | 4,200 | One row per client record. `source_system` shows where the record was created. |
| accounts | 7,200 | `account_id` is 3 digits, hyphen, 6 digits. `restriction_code` is set when status is Restricted or Frozen. |
| securities | 426 | Equities, ETFs, mutual funds, corporate bonds, one money market fund. Bonds are quoted per 100 of face value: use `price_multiplier`. |
| prices | 159,000 | Daily close by security. Some bonds do not price every day. |
| trades | 104,000 | `status` is Settled, Pending, Cancelled, Failed or Corrected. A Corrected row points to the failed trade it replaces through `corrects_trade_id`. |
| positions | 22,500 | Holdings as of the extract date. |
| cash_transactions | 26,000 | Deposits, withdrawals, wires, dividends, fees. Negative amounts are debits. |
| margin_calls | 1,150 | |
| transfers | 1,750 | ACATS transfers in and out. |
| service_cases, case_notes | 8,300 / 19,000 | Notes are free text as typed by service staff. |
| branches, employees | 28 / 340 | |

Timestamps are US Eastern, stored as text. Dates are ISO format. Equity and ETF trades settle on trade date plus one business day.

This is an operational extract and has not been cleansed. Expect the things a real servicing database has: records migrated from an older platform, incomplete contact details, the same person registered more than once, test records, and closed accounts with small residual balances.

The `eval/` folder holds the evaluation assets for the agent notebooks. `eval/FACILITATOR_NOTES.md` is for instructors only.
