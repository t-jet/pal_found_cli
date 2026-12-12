---
id: BUG-SUB-127
type: bug_subtask
title: Attachment sizeBytes guide conflates wire string and decoded integer
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.05
---

## Defect

At skills candidate `26489cd6f4ada4e4cdb2c7b8d64684b1bf250112`, `.agents/skills/pal-found-dev/references/rest/v2/ontologies/Attachment.md` around lines 69–71 describes `sizeBytes` as a string in the decoded response model. SDK 1.101.0 declares `AttachmentV2.size_bytes: SizeBytes`; `SizeBytes` resolves to an integer Python value and serializes as a string in JSON. The local guide conflates wire JSON with the decoded Python attribute.

Severity: Medium. Scope: `v2.ontologies.Attachment.get` typed result guidance in DEV-STORY-083. Reported from fresh TESTEXEC-065 independent reader trial; historical TESTEXEC-081 remains unchanged.

## Reproduction

1. Read the candidate `Attachment.md` worked example and linked `AttachmentV2.md`, `SizeBytes.md`, and `Long.md` model pages. Compare the prose with SDK 1.101.0 type definitions.
2. Freeze the role-neutral reader output from `.ept/tmp/rest083_attachment_get_264_packet_v1/public/output/attachment_get.py`, SHA-256 `735af6f3727d38d7b0a14c3a81f915bd0195176f70a84e1817b52228290a3e9b`.
3. Under `D:/app/Python/python.exe`, run `-B .ept/tmp/rest083_attachment_get_qa_execute_frozen.py` with fake HTTP transport and socket/DNS denial. This diagnostic exited 1 at `assert attachment.size_bytes == "1"`; execution report SHA-256 `b227f4497e61a064049bff5c8f250f9c48a7f8a01dd56638b7b0ee055953352f`, stderr SHA-256 `48f66cfaf5c6feed400f11b09ec09cf9e25b1c58534c73e09b205bbba5229ef6`.

## Expected and actual

Expected guide: wire `"sizeBytes":"1"` is valid JSON; after SDK decoding, `attachment.size_bytes` is integer `1`. A reader can check the typed value without treating metadata as content bytes.

Actual guide: calls the field a string in the response model. The fresh reader made the string assertion and its code failed before the transport-error branch. The reader's own Python also lacked `httpx` and SDK 1.101.0; that environment block is separate from this wording defect.

## Acceptance criteria

- Correct only the Attachment guide wording to distinguish wire/JSON serialization from decoded Python type; keep valid synthetic fixture and linked model contract intact.
- Rehash the four current `maintainer/rest-domain-authoring-register.json` Attachment behavior rows (`get`, `read`, `upload`, `upload_with_rid`) to the corrected shared guide bytes. Keep historical manifests/reviews immutable; the contract register is path-only for this edit.
- Bind corrected page hash and exact SDK 1.101.0 source/type proof; obtain independent technical review and focused QA readback.
- Preserve frozen reader answer and diagnostic as a failed historical attempt. A later fresh public-only reader trial, if run, receives corrected candidate bytes and a separate private score; no PASS transfer.

## References

TESTEXEC-065 comments `20261212-225801-@qa-engineer` and `20261212-230003-@tech-lead`; DEV-065 comment `20261212-230015-@tech-lead`. No formal 25-operation or G7 credit follows from this defect ticket.
