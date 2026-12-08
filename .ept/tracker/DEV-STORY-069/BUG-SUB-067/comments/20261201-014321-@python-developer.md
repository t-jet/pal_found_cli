Subject: Source root cause, candidate and offline regression
Created: 2026-12-01T01:43:21
Updated: 2026-12-01T01:43:21
---
## Developer evidence, 2026-12-01

- Root cause: SDK 1.101.0 SqlQuery.get_results hardcodes ARROW_TABLE response mode for ordinary sync and async calls. Query submission can select Parquet payload bytes, but does not change this wrapper. The common guide incorrectly tied wrapper class to requested format; the SQL guide omitted the mismatch. The source contract already records the ARROW_TABLE mode.
- Isolated skills candidate 6254f7b on 55926d6 changes only client-behavior.md, SQL SqlQuery.md and five current authoring-register rows. SQL guide SHA256 1b5714608b6fb609fdffca289580887aee5b9f13a5e6cafe1b66a4e84d8ce932; common guide SHA256 020e7c3f5fc62c96441b0f812781db2df9502879e914508b4e4d585d99cb57d5. Current rows now pending semantic rereview; historical review JSON and frozen TESTCASE-063 were not edited.
- Offline probe python -B .ept/tmp/bug067_sql_probe.py: exit 0, six scenarios PASS, eight fake responses closed, DNS denied before and after. Arrow ordinary/raw/stream conversion, Parquet ordinary ArrowInvalid boundary plus raw/stream Parquet parsing, empty None, missing converter ImportError and malformed-byte failure covered. Result .ept/tmp/bug067_sql_probe.json SHA256 2461cb60af877d3342cfb3d695fc7d90de1e4670da20d8bfef171dd80431199b. No tenant or credential use.
- Focused pytest: 36 passed, one failed in formal archive verification against untouched ObjectType.md. This mismatch is outside the three changed files and exists at base 55926d6; it is not claimed green. git diff --check exit 0. TESTEXEC-063 comment 20261201-014235-@python-developer records C063-09 addendum. Independent Tech Lead review requested through project manager; keep In Progress pending verdict and QA retest.
- OWASP review: documentation-only change, synthetic fake transport, no credentials or network calls, no production access-control code changed. Parsing guidance requires complete bounded bytes and closes raw/stream responses.
