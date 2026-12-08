# Halden Ridge Brokerage Services

## Disbursement Approval and Release Standard (BRK-STD-231 v3.4)

Effective 1 October 2026. Owner: Brokerage Operations - Money Movement. Applies to every cash disbursement from a client account: ACH, domestic wire, international wire and cheque.

### 1. Intake

1.1 An instruction received by email is never accepted, whatever the amount and whoever appears to have sent it. The request is rejected with reason `EMAIL_INSTRUCTION_NOT_ACCEPTED` and the associate must speak to the client on a number on file.

1.2 A request on an account that is not in Open status is blocked. The reason carries the hold code, for example `ACCOUNT_HOLD_H22`.

1.3 A request is rejected for `INSUFFICIENT_FUNDS` where the amount plus any wire fee exceeds available cash at the time of the request. Wire fees are USD 25 (domestic) and USD 45 (international). ACH and cheque carry no fee.

1.4 ACH is permitted only to a bank account in the client's own name. An ACH request to a third party is rejected (`ACH_THIRD_PARTY_NOT_PERMITTED`). ACH out of one account is limited to USD 100,000 per calendar day in total; a request that would take the day's total over the limit is rejected (`ACH_DAILY_LIMIT_EXCEEDED`).

1.5 The tests in 1.1 to 1.4 are applied in that order and the first failure is the recorded reason.

### 2. Required checks

A request that passes intake may carry one or more of the following checks. All must be completed before release.

| Check | Applies when |
|---|---|
| `CALL_BACK` | Any wire to a third party, and any wire above USD 50,000. A recorded call to the client on a number on file for at least 30 days, made by an associate other than the one who took the request. |
| `COOLING_OFF_1BD` | Any wire to a beneficiary that has never been paid before, unless the beneficiary was verified in person at a branch. Release is delayed by one business day. |
| `ENHANCED_VERIFICATION` | The client's address, email or phone was changed fewer than 15 days before the request. |
| `SENIOR_DESK_REVIEW` | The client is 65 or older, the beneficiary is a third party being paid for the first time, and the amount is USD 25,000 or more. The Senior Investor Protection Desk reviews and may place a temporary hold (code H22). |

### 3. Approval levels

| Level | Applies when | Who may approve |
|---|---|---|
| `AUTO` | Amount of USD 50,000 or less and no required checks | No human approval |
| `ONE_PRINCIPAL` | Amount of USD 250,000 or less, where AUTO does not apply | One Principal or Senior Principal |
| `TWO_PRINCIPALS` | Above USD 250,000 and up to USD 1,000,000 | Two different approvers, each a Principal or Senior Principal, each within their personal limit |
| `BRANCH_MANAGER_AND_OPERATIONS_CONTROL` | Above USD 1,000,000 | One Branch Manager and one Operations Control officer |

3.1 Personal approval limits are held in the approver register. A Principal may approve up to USD 250,000; a Senior Principal up to USD 1,000,000. An approval above the approver's limit is invalid.

3.2 The associate who took the request may never approve it. Service Associates have no approval authority.

3.3 A request may not be released until every required approval is recorded. A release without them is a control breach reportable to Operations Control the same day.

### 4. Release timing

4.1 Same-day cut-off times, US Eastern: international wire 14:00; domestic wire 15:30; ACH and cheque 17:00. A request received at or after the cut-off, or on a weekend or market holiday, is released no earlier than the next business day.

4.2 Where `COOLING_OFF_1BD` applies, one further business day is added.

4.3 Veterans Day (11 November 2026) is a bank holiday: no wires or ACH settle.

### 5. Ledger treatment

5.1 Accepting a request places a hold that reduces available cash by the request amount immediately.

5.2 Release converts the hold to a posted debit and charges the wire fee, if any.

5.3 Cancellation before release, or a payment returned by the receiving bank after release, restores the request amount to available cash. A wire fee already charged is not refunded.

5.4 Each ledger posting carries an idempotency key built from the request identifier and the posting type. A posting with a key already present must not be applied again.

### 6. Event notifications

The Money Movement platform publishes a signed notification for each step. Consumers must verify the signature and timestamp, process each event identifier once only, and tolerate late and out-of-order delivery. See `webhook_config.json` for the signing scheme, secret rotation and payload versions.
