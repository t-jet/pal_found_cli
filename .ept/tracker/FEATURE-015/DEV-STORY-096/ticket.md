---
id: DEV-STORY-096
type: dev_story
title: Document Transforms Virtual Tables and provider pushdown offline
status: Closed
feature_request: FEATURE-015
epic: EPIC-015
created: 2026-12-16
updated: 2026-12-20
priority: High
resolution: Done
assignee: python-developer
reporter: ba
component: skills
story_points: 8
release_notes: Local Transforms Virtual Table authoring and BigQuery, Databricks and Snowflake pushdown decisions with source-bound offline checks.
---

# Transforms Virtual Tables and provider pushdown

## Business outcome
Reader chooses native or compatible provider pushdown for virtual-table transforms and diagnoses source, output-location and provider limits from local guidance.

## Scope and trace
T40; owner FEATURE-015 comment 20261216-164745; BR-015-15, AC-015-15, BD-015-68, QA N06 with separately scored BigQuery, Databricks and Snowflake branches. Sources: six official transforms-python/tables-* pages. T37 REST Virtual Table operation contracts remain separate.

## Acceptance criteria
- Local guide covers transforms-tables, TableInput/TableOutput, native versus pushdown choice, source import/export/egress and immutable output location.
- Pushdown rejects mixed-source and unsupported incremental cases; provider examples distinguish BigQuery/Ibis, Databricks/Connect and Snowflake/Snowpark.
- Independent source and role-neutral QA scores common choice/negative cases and all three provider branches on exact candidate bytes. A fake source is not live warehouse execution.

## Planning
Candidate 8 points. Grooming confirms one-sprint capacity; split common table/API authoring from provider pushdown into linked stories if sources or fixtures exceed a sprint. Create required DESIGN, DEV, UNITTEST, CODEREVIEW, TESTCASE, TESTEXEC and DEVOPS subtasks. DEV-STORY-062 pilot scope stays frozen.
