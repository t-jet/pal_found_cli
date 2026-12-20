---
id: DESIGN-086
type: design
title: Design Advanced Python transforms and Spark metadata
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: tech-lead
reporter: tech-lead
estimated_hours: 4
time_spent_hours: 1.5
---

# DESIGN-086: Advanced Python transforms and Spark metadata design

## Scope
Define two independent guide leaves for T39 and T41 under pal-found-dev/references/pipelines/. T39 covers DataFusion and cuDF, container workflow and schemaless file processing. T41 covers Spark output column metadata. DEV-086 owns shared pipelines.md navigation; DEV-087 must not edit it.

## Acceptance criteria
- Name exact files, public examples, prerequisites, failure recovery and source limits for N03, N04, N05 and N07.
- Specify synthetic offline checks without claiming live tenant, GPU, container publication or enrolled execution.
- Confirm 8-point one-sprint estimate or split T39 and T41 before Development.
- Obtain independent design review, document developer and QA handoffs, and record effort.

## References
FEATURE-015; DEV-STORY-095; BA-DES-015; SA-DES-014; WORK-042/043/044; parent docs PR #16.
