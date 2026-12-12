Subject: Exact integrated test gate correction plan
Created: 2026-12-12T17:11:27
Updated: 2026-12-12T17:11:27
---
## HOLD reproduced by independent review
Tech Lead BUG-SUB-106 comment 20261212-170927 rechecked exact integrated 1386f901: 4,024-page/221-URL scan and both tree digests pass, but tests/test_offline_url_inventory.py has two failures. The count test compares a sparse Counter to an explicit unreviewed:0 key. The Widget source test still asserts unreviewed/blocking rows after QA approved optional provenance in comment 20261212-165123 and fresh 2/2 reader review.

## Scoped successor
I will leave reviewed 1386f901 immutable and create a descendant candidate in a separate worktree. Audit JSON will omit the zero-count category so existing Counter equality remains exact. The focused URL inventory test will require the exact two pinned Widget URLs, scoped QA reviewer/comment/reason, optional nonblocking disposition and explicit missing-evidence negative controls. Historical row identities, guide bytes, 4,024-page/221-URL digests and pending overall acceptance will remain unchanged. I will run the entire focused URL inventory test file plus applicable guards and request independent QA and Tech Lead re-review before any status move.
