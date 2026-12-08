# Compliance policy and controls corpus

Synthetic training data. Halden Ridge Financial Group is a fictional firm and all people named are invented. Regulatory summaries are illustrative and must not be used as a legal reference.

`raw/` is a copy of the compliance shared drive and intranet exports for four business lines (Brokerage Services, Workplace Retirement, Asset Management, Wealth Advisory) and the enterprise compliance function. It holds 117 files in five formats: Word, PDF, Markdown, HTML and plain text.

Document types: policies, operating procedures, control standards, regulatory digests, compliance bulletins, FAQs, desk aids, committee minutes, and a handful of unrelated files.

- `document_register.csv`: export from the policy management system. One row per registered document, with owner, classification, audience groups, version, status and file path.
- `controls_register.csv`: the key controls inventory, with the obligation, process, owner, system, frequency and last test result for each control.
- `users.csv`: sample users and their entitlement groups.

The drive has not been tidied. File naming is inconsistent, archived and draft versions sit alongside current ones, and the register is not fully in step with the files.

The `eval/` folder holds the evaluation assets for the retrieval notebooks. `eval/FACILITATOR_NOTES.md` is for instructors only.
