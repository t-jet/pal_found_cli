Subject: Developer reproduction and fix plan
Created: 2026-12-01T01:37:57
Updated: 2026-12-01T01:37:57
---
## Reproduction and plan, 2026-12-01

- SDK 1.101.0, Python 3.11.9, Windows build 26300; candidate 55926d6c752c3b69b7481946ca518991347f6028. QA synthetic probe command, result SHA and six closed fake HTTP responses are recorded in TESTEXEC-063 comment 20261201-013716-@qa-engineer. No tenant request or application log exists for this local documentation defect; the probe JSON is the execution log.
- Valid Parquet bytes parse through ParquetTableResponse, yet SqlQuery.get_results wraps them as ArrowTableResponse and to_pyarrow raises ArrowInvalid. Expected SQL/common guidance to state the source wrapper and safe raw/stream byte path; actual guides imply submitted format controls the wrapper.
- Edit only SQL and common standalone guides in an isolated candidate worktree. Keep frozen TESTCASE-063 and historical TESTEXEC results intact; add a versioned TESTEXEC addendum for C063-09. Run offline Arrow, Parquet, empty, missing converter and malformed-byte checks, then seek independent Tech Lead review and bind audit metadata to changed page hashes.
- Read document index, approved BA-DES-015 revision 2, SA-DES-014 revision 2 and REST authoring contract. No unresolved design question or incoming blocker found.
