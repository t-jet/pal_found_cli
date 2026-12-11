---
id: QUESTION-208
type: question
title: Approve reviewed scanner candidate route or defer at fixed expiry
status: Closed
addressed_to: project-owner
created: 2026-11-30
updated: 2026-12-11
priority: High
assignee: project-owner
reporter: architect
due_date: 2026-12-01
time_spent_hours: 0.0106
---

## Decision requested
By 2026-12-01 UTC, does the Project Owner authorize DevOps to prepare a separately reviewed pip-audit 2.10.1 candidate and allocate independent security and compatibility QA reviewers, subject to source-owner approval and the acceptance controls in QUESTION-207 comment 20261130-100356-@architect? Alternatively, direct deferral and a release hold when existing exceptions expire 2026-12-02 00:00 UTC. Name the accountable delivery owner and reviewers or explicitly assign their selection. Approval is not a waiver, exception extension, security-policy change or permission for unreviewed deployment.

## Research done
QUESTION-207 and TASK-025 identify DevOps as task owner. QUESTION-200 and TASK-025 comment 20261123-161316-@devops-engineer record a Windows prototype only; TASK-025 comment 20261130-100106-@devops-engineer establishes incompatible Safety and patched filelock metadata, not current Ubuntu CI acceptance. Reviewed indexed WORK-007 release-pin plan, BUG-051 and local CI security controls. QUESTION-198 requires root approval before edits. Project Owner is the stakeholder for architectural approvals per .ept/resources/available_resources.md.

## Acceptance criteria
- Record explicit approve/decline/defer decision and accountable delivery owner by 2026-12-01 UTC.
- If approved, identify source authorization, independent security and compatibility reviewers and acceptance of all controls in QUESTION-207 comment 20261130-100356-@architect; reviewed execution requires separate permission and evidence.
- If not approved or fix cannot pass by 2026-12-02 00:00 UTC, maintain failing security gate and release hold; no extension, waiver, suppressed findings or narrowed scan.

## Parent blocker
QUESTION-207 prior status In Progress; owner authorization blocks a complete decision. No code, installations, pushes, infrastructure or security policy changes are requested in this ticket.
