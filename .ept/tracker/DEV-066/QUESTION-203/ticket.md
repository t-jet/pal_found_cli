---
id: QUESTION-203
type: question
title: Approve and provision Windows offline reader isolation boundary
status: Closed
addressed_to: architect
created: 2026-11-29
updated: 2026-12-01
priority: High
assignee: architect
reporter: tech-lead
time_spent_hours: 0.25
---

# QUESTION-203: Approve and provision Windows offline reader isolation boundary

## Description

## Question
Approve a concrete, provisionable Windows reader and descendant isolation boundary, or specify an equivalent design. Identify devops-engineer as provisioning owner, supported host/guest/runtime versions, exact enforcement and evidence, and any separate enrollment exception authorization. No semantic run is authorized until provisioned controls pass.

## Research done
SA-DES-014 verification-and-delivery 3.1 requires isolated owning skill, fake transport, DNS/socket/HTTP rejection and equivalent subprocess/browser denial. BA-DES-015 sections 3 and 6 distinguish offline fixtures from separately authorized enrollment. DEV-066 comment 20261129-222156-@python-developer and QUESTION-202 comment 20261129-222145-@python-developer report outside-file and os.spawnv escape from cooperative guard. QUESTION-202 is independent QA review, not a DEV-066 blocker. No matching child question found.

## Decision requested
Review the candidate VM/provisioning and measurable controls in the Tech Lead decision comment on DEV-066. Confirm whether supported Windows VM/hypervisor resources and runtime artifacts exist, security boundaries and operators, fail-closed startup, capture and teardown, and how all Python/Node/native/browser descendants are constrained. Explicitly approve or replace the design; do not infer availability or approval. Keep QA prompts and expected decisions independent and unopened by DEV until QA freeze and approval.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
