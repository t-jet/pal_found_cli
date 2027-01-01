---
id: UNITTEST-092
type: unittest
title: 'DEV-STORY-067: Verify supplemental plugin and JDBC guide decisions'
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: python-developer
reporter: tech-lead
estimated_hours: 2
time_spent_hours: 0.1
---

# Supplemental T31/T33 guide verification

## Scope
Add focused offline checks for DEV-093 guide content and links without live plugin or JDBC access. Verify two layouts, permission matrix, denied prerequisites and prior accepted branching/security guidance.

## Acceptance criteria
- Synthetic allowed and denied role/layout examples resolve to documented guide sections.
- Existing focused guide fixtures and link checks pass on exact candidate.
- Tests make no network or tenant calls; log exact command, counts, candidate and changed guide hashes.

## Documentation
DEV-STORY-067 BA/QA amendment comments 20261220-133816/133846; WORK-045 source review; DESIGN-072; TESTCASE-094.
