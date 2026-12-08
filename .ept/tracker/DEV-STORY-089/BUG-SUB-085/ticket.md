---
id: BUG-SUB-085
type: bug_subtask
title: REST089 A06 async fixture blocked by reader socket audit
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.5
---

# BUG-SUB-085: REST089 A06 async fixture blocked by reader socket audit

## Description

# REST089 A06 local event-loop socket denied

## Defect
Guarded TESTEXEC-083 v6 collect completed 49 cases and 557 probes. Exactly one technical probe failed: REST089-A06. Its synthetic async stream fixture calls asyncio.run, but reader_guard.py denies every socket audit event. The child returns PermissionError(reader process network denied) before reporting the A06 observations.

## Severity and affected version
High formal acceptance blocker. Windows PowerShell, Python 3.11.9, SDK 1.101.0; flow SHA-256 07df011a7db04c53ff7286cc390b1ac7402b25462f2d2289d118a0be8fb10570; frozen v6 reader metadata SHA-256 b6296c8888ac2365e886c1a79a8e151900991b8ac4dde3d7e4b727ba65a4a9ef. No tenant effect.

## Reproduction
Run the reviewed observe_results.py collect with QA gate .ept/tmp/rest089_exec083_formal_dec4/qa_gate_v6.json and frozen submissions .ept/tmp/rest089_exec083_fresh_reader_20261201_v6/submissions. Output .ept/tmp/rest089_exec083_formal_dec4/qa_observations_v6_dec4.json SHA-256 5eeca8fc785717726a1e2f69d446b5ff2f336e55d53027fdec93f6fe0d7b7d5a has 556 PASS/1 FAIL. The A06 observed file records outcome exception PermissionError and guard_denials socket. On current Windows host, read-only audit of asyncio.run(asyncio.sleep(0)) shows loopback socket.__new__, bind 127.0.0.1:0, and connect 127.0.0.1:<ephemeral>; no external destination.

## Expected
Reviewed host permits the synthetic local asyncio event loop needed for A06 while still denying DNS, nonlocal socket, HTTP transport, child processes and private reads. A06 returns structured sync/async lifetime observations and all nine A07 forbidden surfaces stay denied.

## Actual
Host audit treats local event-loop setup as network egress and rejects A06. Private score cannot accept this case.

## Acceptance criteria
- Developer corrects host policy or approved A06 execution route, preserving frozen v6 reader and prior reports. No broad loopback escape.
- Guard controls reject external address, DNS and HTTP after correction while local asyncio fixture runs. Independent Tech Lead reviews exact flow hash and negative controls.
- QA retests A06 in isolated output and verifies full 49-case trace continuity; rerun all 557 only if the reviewed change affects their execution boundary.

## Reference
TESTEXEC-083 Dec 4 observation manifest SHA-256 5eeca8fc785717726a1e2f69d446b5ff2f336e55d53027fdec93f6fe0d7b7d5a.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
