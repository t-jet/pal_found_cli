---
id: DEV-093
type: development
title: 'DEV-STORY-067: Add plugin and JDBC permission decision guidance'
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: python-developer
reporter: tech-lead
estimated_hours: 4
time_spent_hours: 0.003
---

# Supplemental T31/T33 security guide amendment

## Scope
On reviewed skills candidate, edit only references/security/platform.md and references/security/compute-branches.md. Explain two official plugin/JDBC project layouts and effective plugin, agent and user role decisions for T31/T33. Architect source verdict WORK-045 20261220-133327 and disjoint ownership 133658; BA amendment DEV-STORY-067 133816; QA review 133846. Preserve all prior branching/security facts and historical accepted bytes in archived candidate.

## Acceptance criteria
- A supplied project layout and role matrix leads to source-supported allowed or denied path with explicit prerequisites.
- Plugin Viewer can view/download and add to agent only with agent Editor; plugin Editor can delete only when unassigned; Owner inherits Editor.
- Missing agent Editor, absent plugin Viewer, assigned-plugin deletion and unavailable enrollment yield bounded stop/recovery guidance.
- No installation, JDBC connection, agent permission or tenant success claimed from offline guidance.
- Changed exact guide bytes, source citations, local links and focused tests receive independent Architect review. Shared nav/audit remain DEV-STORY-070/061 owned.

## Documentation
BA-DES-015 section 8.6; WORK-045 official source retrieval and review; WORK-019 test procedure; DESIGN-072 historical design; TESTCASE-094/TESTEXEC-093.
