---
id: BUG-SUB-117
type: bug_subtask
title: Ontology upload records mislabel required file and filename inputs
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: architect
time_spent_hours: 0.0006
---

# BUG-SUB-117: Ontology upload records mislabel required file and filename inputs

## Defect

At audited skills candidate `938780e0703da48fc6dc0a2bb0ea4bc69df3fce1`, `pal-found-ontologies/references/attachment.md` lists `--body-file` and `--filename` as optional on lines 30 and 41. Its SHA-256 is `22fed324badbea0d2f705c288990f086b12b9a2547e7081cf0ec15c63cf18a2e`. Line 30 of `media-reference-property.md`, SHA-256 `22fe605932aed44f1599c9e2c2685b9c1881e462b815548d604ee94e689adff6`, also lists `--body-file` as optional. The shared input guide already identifies these required values.

## Reproduction and source

In the pinned Ontology CLI, `_read_binary_body` raises `ValueError` without `body_file`. For both attachment uploads, `_invoke` raises `ValueError` without `filename` and supplies the body byte length and `application/octet-stream` when their flags are omitted. Frozen Foundry Platform SDK 1.101.0 also requires attachment filenames. CLI parsing alone can accept missing flags. A stubbed invocation verifies the guards without uploading to a tenant.

## Acceptance criteria

- [ ] All three binary upload records require `--body-file`. Both attachment records also require `--filename`.
- [ ] Attachment content flags remain optional, media upload keeps its ignored-content-header behavior, and the examples and navigation resolve.
- [ ] Independent reviewers verify exact final guide and audit bytes. Prior reviews remain bound to their original bytes.

## Related documentation

- FEATURE-012 owns the earlier operation-contract scope. BUG-023 addressed related required-input gaps.
- DEV-STORY-061 owns the current audit. TESTEXEC-061 tracks reader acceptance.
