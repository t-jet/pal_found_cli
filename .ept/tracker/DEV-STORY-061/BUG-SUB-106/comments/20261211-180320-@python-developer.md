Subject: 2026-12-11 current-page audit hash gap reproduced
Created: 2026-12-11T18:03:20
Updated: 2026-12-11T18:03:20
---
## Reproduction and root cause
On clean e215bf7, test_offline_knowledge_audit_tracks_current_local_pages fails at widget distribution.md: recorded deffcf6f versus current 522cfa33. Exhaustive comparison of all 192 non-REST audit file rows finds exactly two stale current-page bindings: distribution deffcf6f/86 lines versus 522cfa33/91, and integration fa601011/89 versus 96c5f337/94. BUG113 changed both guides; prior BUG106 fix rebound URL occurrences and tree digests but omitted files[] current-page hashes and lengths. Existing accepted review_evidence refers to historical page bytes and must stay as history, not be relabeled as independent review of new bytes. I will rebind only those two current rows, preserve historical reviews, mark current semantic review pending, and rerun full audit guards.
