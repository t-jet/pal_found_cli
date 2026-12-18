---
id: DEVOPS-050
type: devops
title: Publish bounded Compute 065 pilot on dedicated skills ref
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: devops-engineer
reporter: devops-engineer
time_spent_hours: 0.6
---

# Publish bounded Compute 065 pilot on dedicated skills ref

## Scope and owner decision
Project Owner approved option 1 in QUESTION-251 comment 20261216-151752-@project-manager after the 068 parent pin was verified. This ticket owns only DEV-STORY-065. DEVOPS-047 retains integrated G1-G7 release.

## Acceptance criteria
- Publish only reviewed skills candidate becf1e0e5443281adc3c97da5972c5d77082a911, tree 1df7745fb8bd4e0befa78c26e53c1685dab7a57d, direct child of protected 868002730a81b5ab5f982b72c97e6ccd1470d674. Exact four-path diff: three approved 0be15a6 Compute QA archive blobs and one feature015/release-compute-065 CI push filter. Nine Compute guide and example assets remain byte-identical.
- Bind independent exact-tree QA/source synthetic C01-C08 evidence and reviewed WORK-030/031/032 criteria. Claim no live tenant effect or broader G1-G7 acceptance.
- Normal no-force push to protected feature015/release-compute-065 ref only after independent preflight; verify remote exact SHA and stable reachability. Existing full Validate skills push run must pass at exact remote SHA.
- Parent PR combines three reviewed release amendments, reviewed document index and exact validated gitlink from 8680027. User merges. Read back parent main pin and smoke validation.
- Record UTC time, target, SHA, CI run/jobs, smoke output and rollback. Rollback target 8680027 via normal reviewed parent PR. Stop on mismatch.

## Deliverables and documentation
Dedicated skills ref and CI run; reviewed three-doc-plus-index-and-gitlink parent PR and post-merge readback; deployment and rollback evidence in ticket comments. Related docs: BA-DES-015, SA-DES-014, FEATURE-015 QA procedure and WORK-030/031/032 amendments.
