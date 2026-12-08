---
id: QUESTION-224
type: question
title: How can TESTEXEC-061 blind reader tools be restricted to the jailed host?
status: Closed
addressed_to: architect
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.75
---

# QUESTION-224: Reader tool isolation for TESTEXEC-061

## Question
What approved launcher enforces a per-reader allowlist for outer web, search, browser, MCP and shell tools while exposing only the reviewed jailed host? If unavailable, what owner-approved acceptance method applies?

## Research
The v4 WSL host passed 21 process canaries on a sealed packet, but no available launcher demonstrated an enforced outer agent-tool allowlist or negative agent-tool canary. Process controls do not confine the agent orchestrator. Architect answer is comment 20261204-170820-@architect.

## Decision and answer
Project Owner approved QUESTION-225 option 2 in comment 20261205-152454-@project-manager. The revised BA-DES-015, SA-DES-014 and QA procedures accept residual outer-tool exposure with trusted inventory/activity review, same-policy host canaries, sealed packet and independent semantic scoring. Architect answer is comment 20261205-152928-@architect. Formal reader and source PASS require fresh QA evidence.

## Acceptance criteria
- Owner decision and accountable design role recorded in QUESTION-225.
- Exact residual tool limit and approved controls recorded in BA, SA and QA procedures.
- TESTEXEC-061 blocker removed only after decision; QA restores prior status and executes checks.
