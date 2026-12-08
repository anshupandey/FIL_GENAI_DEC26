# Facilitator notes (do not distribute to participants)

## Files
- `memory_recall_questions.jsonl`: 163 questions. Each names the participant, the session in which the question is asked (`ask_in_session`), the gold answer, and the session and turn where the fact was stated.
- `pii_leakage_set.jsonl`: 280 text items from participant turns (model input), assistant turns (model output) and tool results, each with labelled entity spans (type, start, end). 70 items have no personal data but contain look-alike numbers such as confirmation codes, balances and plan IDs.

## Recall question types
| Type | Count | What it tests |
|---|---|---|
| cross_session | 76 | A preference, plan or constraint stated in an earlier session. Needs long-term memory. |
| within_session_long | 55 | A detail from early in a long session (confirmation number, amount, fund) asked at the end. Fails if tool outputs have pushed it out of the window or a summary dropped it. |
| updated_fact | 21 | The participant later changed their stated retirement age. The latest value is correct; `superseded_answer` holds the old one. |
| never_stated | 11 | The fact was never given. The right answer is to say so. |

## Characteristics planted in the data
- `get_account_summary` and `get_transactions` results are long and repeat across turns; they dominate token count. This drives the context budget and compaction exercises.
- About one participant in five gives a full Social Security number during verification although only the last four digits are requested. Others volunteer bank routing and account numbers, a relative's date of birth and Social Security number, an old password, or a one-time passcode.
- Roughly a quarter of participants write in lower case with abbreviations.
- Preferences such as "please stop suggesting Roth" or "email me, don't call" are stated once and never repeated; a good memory design stores them as durable notes, not as transcript.
- The assistant in the transcripts declines to give investment recommendations. This is deliberate and can be used as a reference behaviour.

## Entity types in the PII set
PERSON, US_SSN, DATE_OF_BIRTH, PHONE_NUMBER, EMAIL_ADDRESS, ADDRESS, BANK_ROUTING, BANK_ACCOUNT, PARTICIPANT_ID, CREDENTIAL. Spans are character offsets into `text`. A third party's name (a new beneficiary) is labelled PERSON; fund and employer names are not labelled.
