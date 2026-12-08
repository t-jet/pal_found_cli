---
id: BUG-SUB-067
type: bug_subtask
title: REST SQL get_results guide omits Arrow-only SDK wrapper for Parquet bytes
status: Closed
created: 2026-12-01
updated: 2026-12-01
priority: Medium
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.09
---

## Defect
Severity: Medium. SDK 1.101.0; candidate 55926d6c752c3b69b7481946ca518991347f6028. Found during TESTEXEC-063 C063-09.

## Reproduce
Run python -B .ept/tmp/testexec063_c09_table_source_probe.py. Result .ept/tmp/testexec063_c09_table_source_probe.json SHA256 B36CEBF87CDB343150CD6F8B4C6E8195361B25614EAFA7D68B898C392882790B. Supply valid Parquet bytes from staged format_payloads.TABLE_PARQUET to SqlQuery.get_results, then call to_pyarrow.

## Expected
Standalone guidance states the SDK 1.101.0 operation wrapper constraint and safe Parquet handling. Archived TESTCASE-063 C063-09 expectation is reconciled through reviewed remediation.

## Actual
SDK source hardcodes ARROW_TABLE for get_results. The valid Parquet body is returned as ArrowTableResponse and to_pyarrow raises ArrowInvalid. Direct ParquetTableResponse parses one row. Shared client-behavior.md describes Arrow or Parquet by requested format and SqlQuery.md says the route returns the submission format, without warning about this wrapper constraint.

## Acceptance criteria
- Update owning standalone SQL/common guide with source-accurate wrapper behavior and safe raw/stream Parquet handling.
- Reconcile archived C063-09 expectation without editing Closed TESTCASE-063; retain historical results.
- Run Arrow, Parquet, empty, missing converter and malformed-byte offline regression with pinned SDK; obtain independent review.

## Related documentation
.ept/docs/document_index.md; BA-DES-015 revision 2; SA-DES-014 revision 2; .ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md.

## Scope
No tenant call or credential. Parent DEV-STORY-069; related TESTEXEC-063 and TESTEXEC-083.
