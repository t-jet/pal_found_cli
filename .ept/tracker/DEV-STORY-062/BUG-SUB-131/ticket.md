---
id: BUG-SUB-131
type: bug_subtask
title: T05 testing guide cites preview for build expectation report
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: python-developer
reporter: qa-engineer
component: skills
time_spent_hours: 0.7
---

# BUG-SUB-131: T05 testing guide cites preview for build expectation report

## Scope
DEV-STORY-062 T05.procedure.C05; `.agents/skills/pal-found-dev/references/pipelines/testing.md` and exact T05 author/audit pointers.

## Reproduction
At skills commit `868002730a81b5ab5f982b72c97e6ccd1470d674`, testing.md line 101 claims a generic build report identifies evaluated expectations, severity and outcome; its source list cites Preview Transforms. Q202 Tech Lead comment `20261216-114132-@tech-lead` confirms Preview documents sampled execution without a build.

## Expected
Guide states only the supported build expectation result inspection path, cites the reviewed official source, and preserves preview versus build limits. Independent QA checks exact revised bytes.

## Actual
The old generic build-report severity-list assertion lacked cited support. Historic TESTEXEC-062 nine PASS remain unchanged; T05.procedure.C05 is PENDING.

## Acceptance criteria
- [ ] Replace unsupported generic build-report assertion with source-supported Builds/dataset History failure visibility and Job timeline Expectations check results/breakdown.
- [ ] Bind exact official source URL and Q228 same-body SHA/reviews; retain no raw page bytes.
- [ ] Rebind only current T05 guide author and URL audit pointers to reviewed candidate; preserve historical reader manifests and QA fixture ownership.
- [ ] Run focused regression checks and obtain independent Tech Lead and QA candidate review. Keep tenant result and final T05 verdict separate.

## Related documentation
BA-DES-015 sections 3.1 and 5.2; SA-DES-014 content architecture and verification/delivery; QUESTION-202 and QUESTION-225; TESTEXEC-062.

## Notes
BUG-SUB-121 owns pipelines.md URL correction. Canonical official retrieval: BUG-SUB-131 QA `20261216-154545-@qa-engineer`, Tech Lead `20261216-154544-@tech-lead`.
