---
id: WORK-043
type: workitem
title: Design offline QA acceptance for added Python transform and Virtual Tables workflows
status: Closed
created: 2026-12-16
updated: 2026-12-20
priority: High
assignee: qa-engineer
reporter: qa-engineer
estimated_hours: 4.0
time_spent_hours: 2.0
---

## Scope
Owner FEATURE-015 comments `20261216-164415`, `164719`, and `164745` add twelve official source pages: two Python library workflows, advanced compute, bring a container, file processing, six Virtual Tables pages, and Spark output column metadata. Define source-bound offline synthetic acceptance and role-neutral reader cases after BA/SA topic mapping.

## Acceptance criteria
- Map each approved workflow to exact local guide, source, public task, fixture, negative case, expected artifact and score evidence.
- Cover provider/runtime boundaries, no public internet and no implied live tenant, external provider or image publication.
- Reconcile topic denominator and story ownership with BA/SA, update QA deliverable under `.ept/docs/deliverables/qa/`, obtain independent review and index update.
- Preserve approved 062/064/074 bounded release scope and prior verdicts.

## Dependencies
Owner scope comments; BA requirements amendment; WORK-042 technical design. No test execution until design approval.
