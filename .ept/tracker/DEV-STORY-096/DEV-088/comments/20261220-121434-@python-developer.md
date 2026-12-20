Subject: T40 candidate and local checks
Created: 2026-12-20T12:14:34
Updated: 2026-12-20T12:14:34
---
## Candidate
- Skills base 6bb3a884; isolated commit c249a019774fbf29fcdedd6eed99cf83f9368ed9, tree fc103c46. Only .agents/skills/pal-found-dev/references/pipelines/virtual-tables.md (SHA-256 E8DDE1D1FFE287E756EF1F059DF2A9B9688E92AE0E2F23B9AF2882C30CFBBF08) and tests/test_virtual_tables_guide.py (SHA-256 0E62A818598E6B8398B7F453C18B8071D13ACB113D92D5DF40BB60A87310D413) added; worktree clean. Shared navigation untouched.
- Six Palantir Virtual Tables pages source common native/pushdown and BigQuery/Ibis, Databricks/Connect, Snowflake/Snowpark branches. Unsupported mixed-source, incremental pushdown and use_external_systems conditions explicit. No live provider result claimed.
- Focused guide, documentation and offline skill gates: 15 passed. Staged diff check passed. Independent CODEREVIEW090 and QA TESTCASE089 pending.
