---
id: BUG-SUB-106
type: bug_subtask
title: Current URL audit inventory lacks full candidate rescan
status: In Progress
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.08
---

# BUG-SUB-106: Current URL audit inventory lacks full candidate rescan

## Severity and candidate
High acceptance evidence defect. Local skills f2c9964ec0973464faf73c305f1b31b9bdbfb50b. DEV-STORY-061 owns maintainer/offline-knowledge-audit.json; TESTEXEC-072 consumes its Branching row. No tenant request.

## Reproduction
On a clean f2c worktree, historical QA scanner .ept/tmp/qa_url_scan_current.py traversed 4024 Markdown files across 20 distributed skills and emitted 221 raw unfenced HTTP token occurrences. It matched 202 stored current_url_audit path/URL/context triples and found 19 new, including one Branching URL and 18 in REST/widget/third-party pages. Separate Developer strict scanner over 192 audit files yielded 198 normalized occurrences versus 202 stored; it strips punctuation and rejects malformed host tokens. These totals use different scope and URL normalization, so 203 after BUG-SUB-105 five-page reanchor cannot be certified as full current inventory. Example drift: applications/osdk.md localhost token punctuation, rest/authentication.md prior row, and new REST/third-party links.

## Expected
Agree and record exact full-tree scanner policy for unfenced Markdown URLs, punctuation, illustrative invalid inputs and source pages. Run it against immutable candidate tracked bytes, reconcile every current_url_audit row, context and derived count, classify all new or changed occurrences, bind exact 4024-path tree digest and independent QA review. Preserve top-level historical url_occurrences, baseline and prior scan digest. Fail closed if policy or row evidence remains unresolved. BUG-SUB-105 owns only five changed guide rows and partial reanchor; sequence edits to same audit file. No whole-tree URL PASS, source semantics or reader acceptance until full verification.
