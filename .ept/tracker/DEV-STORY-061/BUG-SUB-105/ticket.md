---
id: BUG-SUB-105
type: bug_subtask
title: Offline audit falsely accepts changed Branching integration page
status: Closed
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.1
---

# BUG-SUB-105: Offline audit falsely accepts five changed Branching and security guides

## Severity and candidate
High. Local skills f2c9964ec0973464faf73c305f1b31b9bdbfb50b on merged main bb6bbf5d546d7fe6093e5c3e7f48573f931b94cc. DEV-STORY-061 owns shared maintainer/offline-knowledge-audit.json. No tenant request.

## Reproduction and actual
Five changed guide rows under .agents/skills/pal-found-dev still say accepted/PASS and bind old bytes: branching/contexts.md a2d42584/73 vs eb9ab189/78; branching/global.md 3854b2ef/89 vs ae9bbd58/92; branching/integrations.md 65854e4e/71 vs 8a3ec628/133; security/compute-branches.md dff393c7/72 vs d641d92f/79; security/platform.md 68990679/70 vs 453453ee/74. Old audit URL entries have 14 positions for these five pages; current pages have 15. Exact SHA-256 and lines in QA comment 20261205-124817. A separate full-scan diagnostic found current_url_audit lacks unrelated URL rows; its old count plus five-page delta is not a verified whole-tree current count.

## Expected and fix scope
Rebind only five current page rows to exact hashes/lines, mark current verdict UNCERTAIN pending pinned source and independent whole-page review, preserve old PASS in review_history. Reanchor only these five page URL contexts/lines. The resulting 203 stored URL rows, optional provenance 195 and pal-found-dev 137 are partial mixed historical inventory counts, not full current scan. Label this limit explicitly and leave full URL rescan pending for linked sibling BUG-SUB. Preserve unrelated rows, top-level historical url_occurrences (255), baseline and old whole-tree digest as historical. Exact 4024 tracked Markdown tree digest may be independently bound, but does not prove URL inventory completeness. Developer owns correction, focused controls and independent review. Q228 source approval, Q225 reader method and fresh TESTEXEC-072 twelve-case score remain separate. No formal PASS.
