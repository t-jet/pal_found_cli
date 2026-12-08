---
id: BUG-SUB-064
type: bug_subtask
title: Functions Query guide promises prerelease default and omits preview/OAuth requirements
status: Resolved
created: 2026-12-01
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.5
---

# BUG-SUB-064: Functions Query guide version, preview, and OAuth guidance

## Scope
DEV-STORY-061 standalone Functions guide and its knowledge audit, A11. Preserve frozen SDK 1.101.0 CLI syntax.

## Reproduction
At skills commit 55926d6c752c3b69b7481946ca518991347f6028, read `.agents/skills/pal-found-functions/SKILL.md` lines 21-23, `references/query.md` lines 7-9, 18-20, 51-53, and `references/inputs.md` lines 12-14. They claim omitted `--version` uses latest published version and may return prerelease; preview is phrased as optional; third-party OAuth scopes are absent. No tenant call was made.

## Expected behavior
Follow QUESTION-222 architect answer 20261201-002641. Use frozen SDK 1.101.0 CLI options. Do not promise an omitted-version result; use explicit `--version` for reproducible examples and tell readers to verify deployed endpoint policy when omission matters. Explain `preview=true` requirement for execute/get/stream through SDK `--preview`; third-party OAuth uses `api:functions-execute` for execute/stream and `api:functions-read` for get. Keep CLI operation changes in FEATURE-012 ownership.

## Actual behavior
Current guide promises a prerelease/default outcome, treats preview as conditional, and omits those scope boundaries. This conflicts with architect-reviewed current official API and can misdirect offline tasks.

## Evidence
Affected page SHA-256: SKILL.md 7c2471233bcecedec912e4b7bb90cfaa74657899e9688fbdc7bd04aba89ddec7; query.md 5efbd2d76c17620f5ec5dc0bf70de0dec5a48a0084b4c146f90ce050750bbaef; inputs.md dbe0fb68e0e3c67fedc3da7891479486d3a1d7a501028b675eea5a703de8c95a. Frozen SDK query.py SHA-256 5242d695ca2cc7ae2ea0afccc814bece3f3d77bea98a5c11beb53ec2e4dedcde. Historical whole-page PASS remains bound to old bytes; current source conflict needs correction and fresh review.

## Acceptance criteria
- [ ] Correct SKILL.md, query.md, and inputs.md with architect-approved version, preview, and OAuth boundaries.
- [ ] Reconcile owning audit entries and affected examples while preserving source and byte provenance.
- [ ] Obtain independent source/semantic review of revised page; QA rechecks A11 six dimensions.

## Related documentation
DEV-STORY-061; TESTCASE-065; QUESTION-202; QUESTION-222; `.ept/docs/deliverables/business_design/BA-DES-015-offline-development-knowledge.md`; `.ept/docs/deliverables/architecture/SA-DES-014*` via document index.

## Severity and version
High. Skills 55926d6, frozen SDK 1.101.0.
