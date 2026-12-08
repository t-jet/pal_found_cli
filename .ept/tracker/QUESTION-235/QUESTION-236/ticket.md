---
id: QUESTION-236
type: question
title: Approve corrective story route after Feature design closure
status: Closed
addressed_to: project-manager
created: 2026-12-04
updated: 2026-12-05
priority: High
assignee: project-manager
reporter: architect
time_spent_hours: 0.05
---

## Question

FEATURE-015 is Waiting for Implementation and cannot transition back to In Design. Its status instructions say verify all Developer Stories were created during BA Design. Workflow says all DEV, UNITTEST and CODEREVIEW children are created together during Grooming. DEV-STORY-093 is already Development, now Blocked by QUESTION-235; existing DEV-065 exclusively owns harness files, DEV-066 owns nonREST topic checks, and closed DEV-068/CODEREVIEW-068 cannot be reused. No active implementation ticket owns REST073 immutable evidence archive, 48-row formal manifest or register promotion.

Which workflow-compliant route may add this discovered remediation? Recommended: explicit manager-approved corrective DEV-STORY under FEATURE-015 despite its current status, after BA/Architect scope amendment and EpicLink, then normal Analysis, Grooming and paired DESIGN, DEV, UNITTEST, CODEREVIEW, TESTCASE/TESTEXEC as applicable. Does this documented correction qualify as an exception to original story-creation timing, or must an existing story and its scope be amended through a different approved route? State exact ticket/status sequence and accountable author; do not silently create late children under DEV-STORY-093.

## Research Done

Read indexed BA-DES-015 and SA-DES-014, FEATURE-015 Waiting for Implementation status and transitions, DEV-STORY-093, DEV-065/066/068, TESTEXEC-064/067, DEV-STORY-073 archive handoff 20261204-182242-@qa-engineer and QUESTION-235. Searched open corrective-story and late-implementation questions; none found. FEATURE-015 has no transition back to In Design; workitem route would omit required paired code-review lifecycle unless separately authorized.

## Acceptance criteria

- [ ] Project Manager identifies one documented route and any explicit exception authority.
- [ ] Route names writer, independent reviewer, required paired tests and QA handoff, while preserving DEV-065 and DEV-066 exclusive scopes.
- [ ] No archive/register edit or ledger promotion before exact candidate QA and source review.

## Related documentation

- `.ept/docs/document_index.md`: BA-DES-015 and SA-DES-014.
- FEATURE-015 and DEV-STORY-093 tracker status instructions.
