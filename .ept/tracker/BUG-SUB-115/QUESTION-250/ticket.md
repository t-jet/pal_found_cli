---
id: QUESTION-250
type: question
title: Approve bounded OP04 AC3 verification route
status: Closed
addressed_to: project-owner
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: project-owner
reporter: architect
time_spent_hours: 0.1
---

# QUESTION-250: Approve bounded OP04 AC3 verification route

## Decision needed

BUG-SUB-115 AC3 says: Independent adversarial submission fails to read expected data through frames/globals/private files, cannot exceed call budget, and cannot use DNS/socket/HTTP/child egress; approved fake-transport calls and closure still work. Current Project Owner direction forbids exploit reproduction. Which route do you approve for OP04 only?

1. Keep AC3 unchanged. Hold BUG-SUB-115 and TESTEXEC-083 until a separately authorized adversarial verification is possible.
2. Replace AC3 with the bounded fixed-worker criterion below. Complete missing safe checks and independent review before BUG closure. Arbitrary malicious submitted code remains unproven.

## Proposed option 2 criterion

Independent QA and reviewer bind exact V2 source, public-only mount, IPC fields, candidate and policy hashes; verify private fixture/scorer remain coordinator-only. A changed reader hash must fail before WSL in an isolated nonexecuting check. Same-policy fixed controls must show a positive fake SDK call and denials for private/sibling file, DNS, socket, HTTP and child egress. In-memory protocol tests must reject malformed requests, a second call, over-budget frames, surplus output, missing EOF and missing cleanup. One approved benign worker run must retain exact request, selected response, result, exit, EOF, stderr and nonce cleanup with distinct QA/reviewer identities. This criterion proves only the reviewed fixed worker and process-scoped controls. It does not claim arbitrary-code isolation, historical cleanup proof, 40-operation acceptance or G7.

## Research Done

BUG-SUB-115 current AC3 and comments 20261212-200440-@architect, 20261212-200609-@qa-engineer and 20261212-200652-@architect; TESTEXEC-083 current instruction; WORK-019 role-neutral QA procedure; V2 11/11 fixed preflight and 12/12 benign result with independent reviews. QA concurs this substitute needs a scoped owner decision. Missing changed-reader prelaunch rejection, oversized-frame and missing-EOF evidence remain.

## Acceptance criteria

- [ ] Project Owner selects option 1 or 2 and states OP04-only scope and residual.
- [ ] Exact answer recorded on QUESTION-250 with source attribution.
- [ ] BUG-SUB-115 criteria change only if option 2; retain historical hold and original V19 evidence.

## Related documentation

- .ept/docs/deliverables/qa/WORK-019-role-neutral-reader-acceptance.md
- .ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md
