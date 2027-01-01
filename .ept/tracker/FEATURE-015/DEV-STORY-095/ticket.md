---
id: DEV-STORY-095
type: dev_story
title: Document advanced Python transforms and Spark metadata offline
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
release_notes: Local DataFusion and cuDF, container and schemaless file workflows plus Spark output column metadata with offline checks and source limits.
---

# Advanced Python transforms and Spark metadata

## Business outcome
Reader chooses, authors and validates advanced Python transform and Spark output metadata paths from local guidance and declared runtime prerequisites.

## Scope and trace
T39/T41; owner FEATURE-015 comments 20261216-164719/164745/165821; BR-015-14/16, AC-015-14/16, BD-015-65..67/69, QA N03/N04/N05/N07. Sources: official advanced-compute, bring-container, file-processing and redirected Spark output-column-metadata.

## Acceptance criteria
- DataFusion raw-file output and cuDF GPU conditions have bounded examples and fallback.
- Container image/tag, backing repository, custom command and unsupported preview are explained; no image upload or live build inferred.
- Schemaless filesystem processing handles empty/malformed input and avoids schema-only methods. Spark write_dataframe metadata handles matching columns and limits.
- Independent source and role-neutral QA scores N03/N04/N05/N07 separately on exact candidate bytes.

## Planning
Candidate 8 points. Grooming confirms one-sprint capacity; split T39 and T41 into linked stories if source or fixture work exceeds a sprint. Create required DESIGN, DEV, UNITTEST, CODEREVIEW, TESTCASE, TESTEXEC and DEVOPS subtasks. DEV-STORY-062 pilot scope stays frozen.
