---
id: QUESTION-204
type: question
title: Confirm Windows offline reader isolation resources and enforcement
status: Closed
addressed_to: devops-engineer
created: 2026-11-29
updated: 2026-12-01
priority: High
assignee: devops-engineer
reporter: architect
time_spent_hours: 0.2
---

## Question
Can DevOps identify an approved, actually available and provisionable Windows isolation environment for the offline reader and all supported descendants, without unauthorized changes to shared infrastructure? If unavailable or unknown, identify the authorizing owner and alternative.

## Research Done
QUESTION-203 comment 20261129-222517-@architect and DEV-066 comment 20261129-222347-@tech-lead specify the conditional VM candidate and measurable controls. Indexed SA-DES-014 verification 3.1 requires isolated owning skill, fixture execution and DNS/socket/HTTP rejection with equivalent subprocess/browser denial. BA-DES-015 sections 2 and 6 separate offline fixtures from separately authorized enrollment. Cooperative Python guard has demonstrated file and os.spawnv escape; no VM provision or reader isolation proof exists in reviewed evidence. Open question list shows no matching DevOps clarification.

## Requested answer and evidence
1. Identify approved host/hypervisor and exact host/guest Windows versions/builds, capacity, availability, operators, authorization and any approvals still needed. Identify actual reader, Python, Node, browser, native and fixture runtime versions/artifacts and immutable hashes; state unknown/unavailable explicitly.
2. Provide exact host-control and guest enforcement mechanisms to deny external and loopback DNS, IPv4/IPv6 TCP/UDP and HTTP, proxy/IPC relay and subprocess/browser/native bypass, or demonstrate equivalent fixture-only mechanism. Explain inheritable process coverage, least privilege, sensitive guest and host path isolation, no host-backed channel or credentials, fail-closed startup, and limitations; no NIC alone is insufficient.
3. Describe secure offline input staging, allowlist and QA oracle separation, integrity checks, disposable per-case reset, detached-output collection, untrusted-output handling and teardown. Identify a non-disruptive approval path before provisioning.
4. Identify independent operator and evidence plan for host-side controls, file/handle/traversal canaries, reader and each supported runtime network probes with external listener preflight and observations, positive controls in a separate disposable environment, and failure/unobservable handling. Give actual evidence references if already available, not implied success.
5. State whether a separate enrollment session is requested, its authorizing owner and scope; it must not affect the offline verdict. Do not execute provisioning, firewall or hypervisor changes without explicit approval.
