Subject: 2026-12-04 developer reproduction and plan
Created: 2026-12-04T18:53:33
Updated: 2026-12-04T18:53:33
---
## Reproduction and root cause

Current release main 0377ced T30 guide repeats blanket external OSDK exclusion. Reviewed BUG038 guide at 8b97ad0 and descendant 4e6824c supports a bounded Developer Console branch path for compatible TypeScript/npm/Vite 6, 7 or 8 applications. The reviewed correction never entered current main. BUG097 descendant c6181bf fixes only direct datasource branch restriction and preserves the OSDK gap. Static Git comparison reproduces the release defect; no tenant call occurred.

## Fix plan

On isolated c6181bf, reconcile the reviewed OSDK path, prerequisites, branch SDK generation and verification, rebase/retest, and separate production deployment. Keep no installation or folder-copy instructions. Update only T30 guide and its current audit row and URL positions, preserving BUG097 direct datasource guidance and historical review. Run focused tests and hash/scope checks, commit local descendant, then request independent Tech Lead review and fresh full twelve-case QA. Current official Developer Console branching guide confirms TypeScript/npm/Vite support and availability constraints; historical platform revision remains unproven.
