# Facilitator notes (do not distribute to participants)

## Files
- `ground_truth.json`: the full structured truth behind every document: funds, share classes, fees (prospectus and current), managers, holdings, financial highlights, fair value levels, statements of assets and liabilities, and the three scanned statements.
- `extraction_test_cells.csv`: 174 labelled table cells with document, page, table, row, column and expected value, for scoring parser accuracy.
- `multihop_questions.json`: 27 questions with gold answers, the reasoning path and source pages.

## What makes the documents difficult
- Prospectus fee tables have footnote markers inside cells, rows that appear only for some funds (fee waiver, acquired fund fees), and the breakpoint table has a two-level header with merged cells.
- Principal risks are set in two columns; reading order matters.
- Financial highlights are on landscape pages, three stacked tables per fund, negative numbers in parentheses, section rows with no values.
- The statements of assets and liabilities is one wide table across all six funds.
- Schedules of investments run across pages with sector header and subtotal rows mixed in with holdings.
- The scanned statements are skewed, noisy and have no text layer; fund names are abbreviated (HALDEN RDG ... CL K) and issuer names are upper case.

## Inconsistencies planted on purpose
- The supplement cuts the Core Bond Fund management fee from 0.35% to 0.30% and replaces the lead manager of Small Company Fund. The prospectus still shows the old values.
- The Q3 fact sheet shows the new Core Bond expense ratios but still lists the former Small Company manager.
- The supplement lowers the Class I minimum from $1,000,000 to $250,000.
- The same issuer is written differently in different schedules (Inc. / Incorporated / with a comma / with a footnote marker / upper case on statements). `issuer_id` in the ground truth is the canonical key.
- Horizon Target 2045 is a fund of funds holding Class K shares of the other five, so issuer exposure needs a look-through.
- Fact sheet performance is as of 30 September 2026; prospectus performance is as of 31 December 2025. They are not meant to match.

## Question types
multi_hop (16), look_through (3), version (3), cross_document (3, need OCR of the statements plus the fee tables), unanswerable (2).
