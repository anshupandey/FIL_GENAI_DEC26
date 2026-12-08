# Facilitator notes (do not distribute to participants)

## Files
- `retrieval_queries.jsonl`: 117 labelled queries. `gold_passages` are answer-bearing sentences, so relevance can be scored for any chunking strategy by checking which chunks contain a gold passage (normalise whitespace first; PDF and text files hard-wrap lines). `gold_doc_ids` are current documents containing the passage; `trap_doc_ids` are superseded or stale documents containing the old value.
- `doc_id_map.csv`: maps `record_id` (D001 to D117) to file path, status and type. This is the complete, correct mapping; the participant-facing register is deliberately imperfect.
- `failing_answers_labelled.json` and `failing_answers_unlabelled.json`: 36 wrong answers to classify as retrieval or generation failures.
- `entitlement_cases.csv`: 72 user and document pairs with the expected allow or deny decision.
- `ontology_competency_questions.json`: 21 multi-hop questions over the controls register with gold answers.

## Query types
| Type | Count | What it tests |
|---|---|---|
| factual | 31 | Plain semantic retrieval |
| version_sensitive | 32 | The answer changed between policy versions; superseded text is in the corpus |
| identifier | 18 | Control IDs, form codes, restriction codes; lexical search should win |
| identifier_listing | 10 | "Which documents cover FINRA Rule X" |
| metadata | 6 | Owner lookups; the answer is in a header table |
| multi_document | 8 | Needs passages from two or more policies |
| unanswerable | 12 | Nothing in the corpus answers these |

## Characteristics planted in the data
- 13 superseded policy versions carry different thresholds from the current version and reuse the same document ID. About half the PDFs are stamped SUPERSEDED; others are identifiable only by folder, file name or version.
- 11 compliance bulletins quote both the old and the new wording side by side.
- About 60 percent of desk aids are stale and still show old values while marked Active.
- One draft AI governance policy sits in a Drafts folder with unresolved placeholders.
- Register defects: around 4 percent of files are not registered, four registered documents have no file, some superseded documents are still marked Active, business unit names and date formats vary, some owners are blank.
- Older documents contain occasional typographical errors in boilerplate. Requirement sentences are never altered, so gold passages match exactly.
- Control standards and committee minutes are Confidential with restricted audiences.
- Text files include page-break artefacts; HTML files include intranet navigation and footer text.
