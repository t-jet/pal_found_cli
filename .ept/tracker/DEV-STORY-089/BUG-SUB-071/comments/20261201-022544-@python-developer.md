Subject: Developer reproduction and fix plan
Created: 2026-12-01T02:25:44
Updated: 2026-12-01T02:25:44
---
## 2026-12-01 developer plan

- Reproduced from frozen 2bf10959 observation: A07-A09 public staged reads raise PermissionError because annex READER points to the original case tree. Public staged root is .ept/tmp/rest089_exec083_stage_20261123/reader_only/reader/. Windows, Python 3.11.9, SDK 1.101.0.
- Bind the annex allowance to that exact staged root and its frozen file hashes in a new .ept/tmp candidate. Keep private, unlisted, write, child process, and network denials. Verify current host controls and leave formal collect to QA.
