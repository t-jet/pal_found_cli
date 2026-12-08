Subject: QA A08 correction plan
Created: 2026-12-01T03:24:38
Updated: 2026-12-01T03:24:38
---
## 2026-12-01 A08 correction

- QA v3 reader pre-collect evidence: A08 returns 237 model and 144 error rows with local_heading equal to a qualified source-page H1. Frozen v3 prompt declares string, while private comparator requires a # fragment. Valid public-shaped output would fail.
- Reopen developer correction. Version v4 from frozen v3; accept either source-verified qualified H1 or source-verified reader path and anchor. Add positive and negative controls for exact symbol, wrong symbol and missing page. Preserve reader v3 and prior reports; no collect. Request independent Tech Lead rereview after hash freeze.
