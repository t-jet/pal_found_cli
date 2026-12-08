Subject: 2026-12-01 Root cause and correction state
Created: 2026-12-01T01:14:58
Updated: 2026-12-01T01:14:58
---
## Root cause and correction
The original reader stage was not constrained to the tracked Git file inventory: it contained two extra bytecode files with source-worktree paths. Its preflight evidence also omitted a fake-transport success inside each fixture process. Those gaps made the earlier scores unsuitable for formal acceptance. The record does not establish a defect in the Ontology guide.

QA rebuilt the stage from the exact candidate Git tree, bound a complete path and hash inventory, and ran Python and Node fixture processes with fake-transport positives and public-network denials. Tech Lead independently verified this scoped correction in comment 20261201-010930-@tech-lead. TESTEXEC-066 comment 20261201-011307-@qa-engineer freezes a fresh blind answer. Formal QA scoring and independent score review are still outstanding, so regression acceptance is not established. Keep BUG-SUB-066 In Progress and its Blocks link to TESTEXEC-066.
