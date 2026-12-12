---
id: BUG-SUB-115
type: bug_subtask
title: REST089 V19 reader mode exposes QA oracle in shared interpreter
status: Closed
created: 2026-12-11
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 1.7
---

# REST089 V19 reader mode exposes QA oracle in shared interpreter

## Defect

Severity: High. Affected QA host `.ept/tmp/rest089_host_v19_sequence_candidate/native_reader_host_v19.py` SHA-256 `ef9f5473f20595b4b35e3b1ea2739796288acf1d2fb32b1ba62d29586766d92f`. TESTEXEC-083 Architect comment `20261211-185610-@architect` is the independent structural finding. Blocks TESTEXEC-083 (`LINK-02569`) and relates to BUG-SUB-090 (`LINK-02570`).

## Reproduce

Inspect V19 reader-mode call path: it passes QA case JSON containing `sequence` method paths, selected inputs, expected request raw paths/body hashes/statuses and synthetic responses into submitted Python in the same interpreter. A submitted script can inspect caller frames/globals and read that in-memory oracle even if file access guard blocks its path. No adversarial reader-mode execution is claimed yet.

## Expected and actual

Expected: blind submission sees only published public task and permitted reader files. QA expected traces and synthetic response queue stay in separate process, with bounded IPC to a guarded public-only worker. Actual: same-interpreter task handoff exposes private technical oracle through runtime frames. File guard does not hide in-memory objects. Reader dispatch and semantic acceptance are HOLD.

## Acceptance criteria

- [ ] Version separate public-only worker and QA coordinator processes with bounded IPC; worker receives no expected trace, synthetic response queue or private scorer fields.
- [ ] Bind both process hashes, public packet, input/response inventory, request/result/error/closure trace and exact output hashes.
- [ ] Independent QA and reviewer bind exact V2 source, public-only mount, IPC fields, candidate and policy hashes; verify private fixture/scorer remain coordinator-only. A changed reader hash must fail before WSL in an isolated nonexecuting check. Same-policy fixed controls must show a positive fake SDK call and denials for private/sibling file, DNS, socket, HTTP and child egress. In-memory protocol tests must reject malformed requests, a second call, over-budget frames, surplus output, missing EOF and missing cleanup. One approved benign worker run must retain exact request, selected response, result, exit, EOF, stderr and nonce cleanup with distinct QA/reviewer identities. This criterion proves only the reviewed fixed worker and process-scoped controls. It does not claim arbitrary-code isolation, historical cleanup proof, 40-operation acceptance or G7.
- [ ] Tech Lead or Architect reviews exact correction and QA verifies it. Preserve QA-only probe evidence and frozen submissions. Reader dispatch still requires existing Q225 approval and trusted activity capture; no formal acceptance follows from this fix alone.

## Related documentation

- `.ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md`
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md`
- `.ept/docs/deliverables/development/FEATURE-015-rest-operation-partitions.json`
