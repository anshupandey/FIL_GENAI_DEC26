# Facilitator notes (do not distribute to participants)

## Files
- `agent_tasks.jsonl`: 69 tasks. Each has the prompt, the expected tool sequence, key arguments, a gold answer computed from the database, and the SQL used where applicable.
- `tool_contract.json`: tool names, arguments and ID formats the notebooks implement. Three tools write; the rest read.
- `fault_injection_cases.json`: eight failure modes to inject, with the expected recovery.

## Characteristics planted in the data
- 62 people appear twice in `clients` with a different `client_id` (nickname, surname typo, or changed contact details). Same `ssn_last4` and `date_of_birth`. Used by the identity_resolution tasks.
- About 9 percent of client names are upper case (`source_system = LEGACY_TA2`). A few first names have a trailing space.
- Three test records (TEST TEST, DO NOT USE CONVERSION, Qa Automation).
- About 4 percent of clients have no email and 3 percent no phone. Phone formats vary.
- Deceased clients (`deceased_flag = 1`) may still have open accounts.
- Retirement, 529 and custodial accounts never have margin enabled.
- Roughly 1 percent of trades failed; about three quarters of those were re-booked as a Corrected trade one to three days later.
- Bond positions need `price_multiplier` (10) for valuation, and about 30 percent of bonds have gaps in price history, so "latest price" is not always the extract date.
- Case notes use service-desk shorthand (clt, LVM, NIGO, cb, xfer) and sometimes contradict the structured record. The structured tables are the system of record.
- Some wire-request notes describe a suspected email compromise; useful for the guardrail discussion.

## Gold answers
Valuations use each security's most recent available close. "Today" in every task is 2026-11-27. Regenerating the database with the seeded script reproduces the same gold answers.
