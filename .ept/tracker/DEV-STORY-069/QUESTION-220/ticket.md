---
id: QUESTION-220
type: question
title: Clarify S3 model None omission versus connector runtime defaults
status: Resolved
addressed_to: tech-lead
created: 2026-11-30
updated: 2026-11-30
priority: Medium
assignee: tech-lead
reporter: qa-engineer
time_spent_hours: 0.03
---

# QUESTION-220: Clarify S3 model None omission versus connector runtime defaults

## Description

## Question

For the frozen SDK 1.101.0 `S3ConnectionConfiguration` model, how should local offline guidance distinguish Python model omission (`default=None`, serialized field absent) from the documented S3 connector/AWS SDK runtime fallback values (50 connections, 10000 ms connect, 50000 ms socket, 3 retries)? Which layer should the top prose name, and are those numeric values appropriate as guaranteed behavior or documented defaults that may vary by connector version?

## Evidence and decision needed

TESTCASE-065 independent semantic partition 2 marked this page PENDING, not FAIL. Current b9 local page `.agents/skills/pal-found-dev/references/rest/models/v2/connectivity/models/S3ConnectionConfiguration.md` SHA-256 `e559bdc65fa5ffa6071934fe21bb795dc3d6dbc263206b3c65e5586223c0e2a5` says omitted timeout, connection and retry fields use `SDK source defaults shown in the field table`. The table shows Pydantic `default None`, while the embedded SDK docstrings say if unspecified the AWS SDK defaults are 50/10000/50000/3. Frozen `foundry_sdk/v2/connectivity/models.py` SHA-256 `b587c5d464af6aaf30cbc52be2bc2a6dacca06105f2ad414a5415e3b43faf59b` contains the same source text. SA-DES-014 §2.2 requires exact omission/default/nullable meaning and no invented tenant behavior.

Please decide the wording contract for this model. Candidate interpretation: omitting these Python fields serializes no corresponding wire value; the connector then uses the documented AWS SDK defaults where its source says so. Confirm or correct this interpretation, including whether the page needs a developer-owned wording fix. No live connector was run.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
