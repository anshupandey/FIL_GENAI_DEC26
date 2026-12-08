# Facilitator notes (do not distribute to participants)

## Files
- `reference_processor.py`: the answer-key consumer. Verifies signature and timestamp, parses both payload versions, de-duplicates on event ID and applies events in `occurred_at` order.
- `idempotency_expected_state.json`: expected available cash for all 420 accounts and the final status of every request after the whole stream is processed correctly, plus delivery counts by outcome.
- `signature_test_vectors.json`: 11 deliveries picked from the stream with the expected verdict and reason.
- `approval_scenarios.json`: 48 requests with the account and beneficiary state at the moment of the request and the expected routing under the policy (decision, reason, checks, approval level, earliest release date).
- `planted_control_breaches.json`: 10 requests where the event stream shows a policy breach.
- `compensation_cases.json`: 12 internal transfer sagas with an injected failure, the expected compensations and ending balances.

## Delivery outcomes in the stream
{"DUPLICATE": 262, "BAD_SIGNATURE": 44, "MALFORMED_BODY": 36, "STALE_TIMESTAMP": 9, "APPLIED": 2732, "IGNORED_TYPE": 159} out of 3242 deliveries.

- **Duplicates:** authentic redeliveries (attempt 2 or 3) with a fresh timestamp and valid signature. Only the event ID reveals them.
- **Replays:** the original headers and body resent 20 to 90 hours later. The signature is valid; the timestamp is outside the 300-second tolerance.
- **Bad signatures:** bodies altered after signing (an extra leading digit on the amount), and events signed with the previous secret after its validity ended on 15 November. Between 14 and 15 November both secrets are valid.
- **Malformed bodies:** truncated JSON with a signature that is valid for the truncated bytes. Signature checks alone do not catch these.
- **Ignored types:** statement, login and document events that have no ledger effect.
- About 3 percent of deliveries arrive 3 to 40 minutes late, so receive order is not event order.
- About 15 percent of bodies are legacy version 1: `acct`, `req`, `amt` in integer cents, `ts` in epoch seconds.

A consumer that applies every delivery without verification or de-duplication ends with the wrong balance on 121 accounts, a total absolute error of USD 6,764,366.73.

## Routing mix in the scenarios
{"ONE_PRINCIPAL": 21, "AUTO": 3, "ACH_DAILY_LIMIT_EXCEEDED": 3, "ACCOUNT_HOLD_H22": 3, "ACH_THIRD_PARTY_NOT_PERMITTED": 3, "INSUFFICIENT_FUNDS": 3, "EMAIL_INSTRUCTION_NOT_ACCEPTED": 3, "TWO_PRINCIPALS": 8, "BRANCH_MANAGER_AND_OPERATIONS_CONTROL": 1}

The request event does not carry the routing; the agent has to derive it from the policy. Use `state_at_request`, not the database snapshot, when scoring a scenario: balances, contact changes, beneficiary first use and holds change during the window.

## Control breaches
{"RELEASED_WITHOUT_REQUIRED_APPROVAL": 5, "APPROVED_BY_REQUEST_TAKER_NO_AUTHORITY": 5}. These are for the supervisory agent lab: the agent should detect that a release event has no matching valid approvals.

## Compensation cases
Three failure kinds: a hard failure (compensate completed steps in reverse order), a timeout where the step did apply (retry with the same idempotency key must not double-apply), and a timeout where it did not apply (retry completes). A failure at the confirmation step never rolls back money movement.
