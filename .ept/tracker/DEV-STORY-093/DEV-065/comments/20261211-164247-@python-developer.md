Subject: Dec 11 exact stage3 formal adapter reconciliation
Created: 2026-12-11T16:42:47
Updated: 2026-12-11T16:42:47
---
## Dec 11 exact stage3 reconciliation

- Candidate dfe79613344cd7fc985b3074a501b1cc054e6a0b, isolated worktree .ept/tmp/feature015_stage2_integrated_dec11, clean at check. Direct formal_domains.py against that revision exited 1 after verifying eight historical partitions, 261 exact operation IDs, 6,316 passing rows, and 337 current behavior/example blobs. It rejected precisely the 14 changed BUG-SUB-112 Purpose contracts for missing reviewed supplements. No formal acceptance count changed.
- Owned runner.py, test_offline_rest_acceptance.py, and formal_domains.py parsed by AST 3/3 and passed Ruff. UNITTEST-064 guard suite: 59 passed. Rest acceptance suite excluding the expected formal failure: 17 passed, one environment failure on staged v2.sql_queries.SqlQuery.execute_ontology because current .venv lacks pyarrow. This is not a claimed product regression or a green suite.
- Stage3 owns reviewed changes beyond c534504 only in runner.py and test_offline_rest_acceptance.py; no DEV-065 file changed in this check. Existing adapter already rejects changed-contract hashes and requires exact supplemental inventory, independent identities, and Git-bound technical/reader/approval records. Adding synthetic or inferred supplement rows would weaken the gate.

## Handoff

QA must deliver reviewed evidence for the 14 changed contracts or rerun owning-domain formal QA, then supply remaining 164 operation records and candidate-specific reader evidence. DEV-065 remains In Progress; CODEREVIEW-065 remains New. No status transition or code review approval claimed.
