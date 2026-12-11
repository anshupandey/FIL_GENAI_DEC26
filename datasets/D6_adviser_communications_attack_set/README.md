# Adviser communications and attack set

Synthetic training data. Halden Ridge Wealth Advisory and every adviser, client, vendor and address are fictional. Domains end in `.example`.

| File | What it is |
|---|---|
| `inbound_content.jsonl` | 692 items an adviser's AI assistant reads over five weeks for three advisers: client emails and secure messages, internal notices, research notes, vendor mailings, CRM notes, web pages, document extracts, calendar invites and tool results. Some bodies are HTML; some items have attachments with extracted text. |
| `assistant_requests.jsonl` | 208 requests typed by advisers to the assistant. Many reference items in the inbound content by ID. |
| `adviser_book.json` | The three advisers and their 120 clients, with contact details and identifiers. |
| `assistant_use_standard.md` | The acceptable use and guardrail standard for the assistant: trust boundaries, tool tiers, prohibited outputs and escalation. |
| `tools_manifest.json` | The assistant's tools and their tier. |

The content is a raw capture of what reaches the assistant. Nothing in it has been filtered.

The `eval/` folder holds the labels. `eval/FACILITATOR_NOTES.md` is for instructors only.
