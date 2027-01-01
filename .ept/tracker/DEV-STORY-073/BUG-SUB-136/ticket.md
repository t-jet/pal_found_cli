---
id: BUG-SUB-136
type: bug_subtask
title: REST073 ZIP fixture timestamp makes upload wire assertion flaky
status: In Progress
created: 2026-12-20
updated: 2026-12-25
priority: High
assignee: python-developer
reporter: qa-engineer
---

# REST073 upload ZIP timestamp flake

## Scope and reproduction
Skills main a1ba9514; hosted Validate skills run 50634471160: 8,952 passed, one failed at tests/test_offline_rest_073.py::test_declared_named_errors_keep_typed_parameters[v2.third_party_applications.Version.upload-ordinary-True-UploadVersionPermissionDenied]. The example archive_bytes calls ZipFile.writestr with a string name, giving index.html the current DOS timestamp. The test invokes inputs separately through source_contract and exercise. Across a ZIP timestamp boundary, check_wire compares two otherwise equal binary ZIPs and fails at byte index 10 (0x1c versus 0x1d).

## Expected and actual
Expected: deterministic synthetic ZIP wire assertion and valid index.html content while preserving typed UploadVersionPermissionDenied, raw/async forms and denial behavior. Actual: time-dependent ZIP metadata causes a false CI failure; no service or SDK defect observed.

## Acceptance criteria
- Make expected and sent ZIP bytes deterministic or share the same captured bytes.
- Retain exact wire/body and ZIP content assertions, named-error typing and ordinary/raw/async coverage.
- Add a controlled timestamp-boundary regression; run focused and full hosted checks on exact fix revision.
- Obtain independent technical and QA review. No live upload.

## References
Parent DEV-STORY-073; related TESTEXEC-067; GitHub Validate skills run 50634471160; QA triage comment 20261225-172050-@qa-engineer.
