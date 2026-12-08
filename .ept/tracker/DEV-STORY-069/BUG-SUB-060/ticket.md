---
id: BUG-SUB-060
type: bug_subtask
title: S3 connection model conflates Python omission with downstream defaults
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: Medium
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.2
---

# BUG-SUB-060: S3 connection model conflates Python omission with downstream defaults

## Description

## Defect

Severity: Medium. Affected b9 candidate page, also byte-identical in local si5 distributed tree. Frozen `foundry-platform-sdk==1.101.0`. QA reference: TESTCASE-065 independent semantic partition 2 and answered QUESTION-220, Tech Lead comment `20261130-193836-@tech-lead`.

## Reproduce

1. Read `.agents/skills/pal-found-dev/references/rest/models/v2/connectivity/models/S3ConnectionConfiguration.md`, SHA-256 `e559bdc65fa5ffa6071934fe21bb795dc3d6dbc263206b3c65e5586223c0e2a5`.
2. Its top prose says omitted timeout, connection and retry fields use the `SDK source defaults shown in the field table`. The table and exact source have Pydantic `default=None` for max_connections, connection_timeout_millis, socket_timeout_millis and max_error_retry.
3. Compare frozen `foundry_sdk/v2/connectivity/models.py` SHA-256 `b587c5d464af6aaf30cbc52be2bc2a6dacca06105f2ad414a5415e3b43faf59b`, docstrings at lines 1533–1558, and SDK `exclude_none=True` conversion. The numeric 50/10000/50000/3 values are documented downstream AWS SDK defaults when unspecified, not Python field defaults.

## Expected and actual

Expected: local model prose distinguishes Python `None`/wire omission from SDK-documented downstream AWS defaults, without claiming fixed deployed connector behavior. SA-DES-014 §2.2 and DEV-STORY-069 require exact omission/default/nullable meaning.

Actual: first paragraph conflates these layers. A reader can treat `None` as a Python numeric default or infer that the table's `default None` conflicts with the later AWS values.

## Fix and QA verification

Core069 developer corrects only authored top prose, preserving field table and frozen source quote. Tech Lead's QUESTION-220 answer supplies recommended wording and explicit runtime limit. QA rechecks source meaning, serialization, changed page hash and independent semantic row. No live connector behavior was tested.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
