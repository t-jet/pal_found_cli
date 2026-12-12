---
id: BUG-SUB-123
type: bug_subtask
title: Build guide clarification leaves six authoring register hashes stale
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.1
---

# BUG-SUB-123: Build guide clarification leaves six authoring register hashes stale

## Description
Reviewed Build guide changed at skills candidate 98c8bc6289009b0353753af6f8a8ebe33f36765c. Six Build operation rows in maintainer/rest-domain-authoring-register.json still store the older behavior_sha256, so independent candidate asset verification fails.

## Expected and actual
Current Build.md SHA-256: 9857d2e15003fa3fed512b64a382ad9b5c3fc265eb2de466500ad441e916fcd4. Six register rows store ad26f97daf4f9b9a117c28f343794e5eb710e0967d85072976985d4541b64499. Formal adapter exits 1 with Changed candidate asset: Build.md.

## Acceptance criteria
- [ ] Rebind behavior_sha256 for exactly Build.cancel, Build.create, Build.get, Build.get_batch, Build.jobs and Build.search to reviewed current guide bytes.
- [ ] Preserve operation IDs, all 419 unrelated rows, example/source/doc hashes, prior accepted reports, reader answers and scores.
- [ ] Record exact developer diff and source provenance; independent reviewer confirms guide and six-row pointer scope.
- [ ] QA verifies six behavior pointers equal current Git blob and all six examples still match; targeted formal adapter passes this specific asset check.
- [ ] Keep register candidate_sha 60ff700 feature-wide release anchor as a separate review gate. No formal 425 or G7 credit from pointer repair.

## Related documentation
.ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md; .ept/docs/document_index.md; TESTEXEC-063 comments 20261212-190958-@tech-lead, 20261212-191320-@architect and 20261212-201635-@python-developer; DEV-065 comment 20261212-201625-@python-developer.

## Notes
Affected candidate 98c8bc6; SDK 1.101.0. Exact reproduction and environment details in BUG-SUB-123 comment 20261212-201824-@qa-engineer. Severity High because formal candidate asset continuity fails.
