Subject: Comparator correction plan
Created: 2026-12-01T03:03:13
Updated: 2026-12-01T03:03:13
---
## 2026-12-01 plan

- Reproduced v2 OP24 sync ordinary failure in observed JSON: ArrowTableResponse, one GET, expected row, closed response. Source SDK 1.101.0 declares TableResponse base and returns ArrowTableResponse subtype for Arrow payload.
- Copy reviewed revision 7 runner into isolated candidate, accept only source-backed TableResponse family by observed normalized type, retain schema, row, request, status and closure assertions. Add wrong type, wrong table and unclosed response controls.
- Preserve v2 manifest SHA 21e9a587bc402aa0711af41f9291069b481e94ad5eeb0e21442441113d9bee9a; seek independent Tech Lead review before QA retest.
