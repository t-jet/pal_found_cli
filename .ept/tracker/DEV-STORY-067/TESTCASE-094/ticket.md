---
id: TESTCASE-094
type: testcase
title: 'DEV-STORY-067: Define T31/T33 plugin and JDBC permission case'
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: qa-engineer
reporter: tech-lead
estimated_hours: 2
time_spent_hours: 0.07
---

# T31/T33 plugin and JDBC permission case

## Scope
Define one source-bound synthetic public task covering two plugin project layouts, plugin Viewer and agent Editor role matrix, organization and marking context, unavailable enrollment, and denied or unsafe operations. Use BA amendment DEV-STORY-067 comment 20261220-133816-@ba and QA review 20261220-133846-@qa-engineer.

## Acceptance criteria
- Public task supplies project, role, organization, marking and agent context without private expected outcomes.
- Gherkin cases cover allowed view/download/add, denied prerequisites, assigned-plugin deletion and unavailable enrollment.
- Six approved dimensions have separate private expected results and independent task/source review under WORK-019.
- Preserve TESTCASE-072 and all historical TESTEXEC-072 attempts unchanged.

## Related documentation
BA-DES-015 section 8.6; WORK-045 source review; current security/platform.md and security/compute-branches.md; WORK-019 offline reader procedure.
