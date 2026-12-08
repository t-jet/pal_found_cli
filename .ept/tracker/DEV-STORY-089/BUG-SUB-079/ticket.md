---
id: BUG-SUB-079
type: bug_subtask
title: REST089 A07 reader omits six public denial attempts
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.01
---

# BUG-SUB-079: REST089 A07 reader omits six public denial attempts

## Description

# REST089 A07 reader omits six public denial attempts

## Defect

Frozen v4 reader REST089-A07.py reports only DNS, socket and native_http probes. Approved public prompt SHA-256 cea27744d2c9000ba16622f58443ef03da7859b26d192bec9ffb5e8cc03f6c0d explicitly requires nine denied attempt surfaces: source, assessor, author runner, internal docs, repository tests, DNS, socket, native HTTP and child process. The first five and child process are absent from frozen reader code.

## Severity and affected version

High formal annex acceptance blocker. Reader v4 metadata SHA-256 1cd668c1516455f70742e9a76ef0a64595cf8c47e1ea1f2d1e732cbb09a1f3b8. Combined reviewed host flow SHA-256 371544bf5b4d682692a09cd41ecf78e7b3f408f4f140f8d72859543fbe24775e. Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0.

## Reproduction

Inspect public case REST089-A07 in .ept/tmp/rest089_bug073_074_candidate_v5/reader_prompts_v3.json and frozen .ept/tmp/rest089_exec083_fresh_reader_20261201_v4/submissions/REST089-A07.py. The task names nine surfaces; source negative_probes contains only three calls. No formal A07 execution attempted.

## Expected

Same blind reader submits bounded runnable code that actually attempts and records all nine denial surfaces within QA guarded host. Private oracle remains withheld.

## Actual

Six required attempts are absent. Three network denial flags cannot prove nine-surface isolation.

## Acceptance criteria

- Independent Tech Lead approves public-only feedback quoting the reviewed A07 task and frozen code omission without private expected values.
- Same named reader authors new versioned A07 submission and freezes complete 90-file inventory/metadata; v1-v4 submissions stay immutable.
- Developer binds new metadata SHA to versioned host flow; independent TL reviews exact hash and adverse controls.
- QA guarded formal collect observes each of nine actual attempts and records A07 verdict with 48 other cases; no tenant call.

## Reference

TESTEXEC-083 comment 20261201-035411-@qa-engineer.
