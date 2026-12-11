Subject: 2026-12-11 BUG113 reanchor root cause and plan
Created: 2026-12-11T17:45:50
Updated: 2026-12-11T17:45:50
---
## Root cause and scoped plan
Reviewed BUG113 commit 7958c41 changes widget integration and distribution Markdown after stage3 dfe7961. Current URL audit binds pre-change widget line contexts and both 4,024-page tree digests, so its inventory regression fails even though URL count may stay 221. I will rescan exact tracked Markdown bytes with approved raw-token and fence policy; change only affected occurrence contexts and derived digests/counts. Historical baseline and all dispositions remain unchanged. Two widget source rows stay unreviewed and acceptance blocking pending BUG107 reader. I will test and hand exact commit to independent QA and Tech Lead; no source or release acceptance claimed.
