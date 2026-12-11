---
id: BUG-SUB-113
type: bug_subtask
title: Widget OSDK API prerequisite ignores scoped token mode
status: Closed
created: 2026-12-11
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.3
---

# BUG-SUB-113: Widget OSDK API prerequisite ignores scoped token mode

## Description

Severity: Medium. Priority: High because FEATURE-015 final source review is pending. Affected skills candidate: `dfe79613344cd7fc985b3074a501b1cc054e6a0b`.

The [widget integration guide](../../pal_found_cli_skills/.agents/skills/pal-found-dev/references/widgets/integration.md) at SHA-256 `fa601011839dbcc045d96a2266bcb9d21d5368dca76e83147ef3c97f750fee2c`, lines 16-19, states Ontology API enablement by an Information Security Officer or authorized unscoped-role holder as a universal OSDK prerequisite. The related distribution guide at SHA-256 `deffcf6fe4387c7eb8af72bd048d1336bf1e7841a126256a998cde8c8d21a497`, lines 17-18 and 38-41, likewise requires manual destination API enablement without a token-mode condition. QA fixture `expected.json` v5, commit `907733c34da408245eb1b67ecf71463790f84510`, SHA-256 `1cae78acd5ba0fc211e1a198d55de0173fb3b921a839dd07a7c547a7834521b9`, claim `T24.prerequisites_access.C04`, repeats the overstatement.

## Steps to reproduce

1. Read exact `integration.md` lines 16-19 and `distribution.md` lines 17-18, 38-41 at the hashes above.
2. GET `https://www.palantir.com/docs/foundry/custom-widgets/use-osdk` with `Accept: text/html`, `Accept-Language: en`, `Accept-Encoding: identity`, `User-Agent: FEATURE-015-QA-source-review/1.0`, timeout 25 seconds. The transient decoded `response.content` was parsed and discarded. Result: HTTP 200, no redirects, 224505 bytes, SHA-256 `8000af796eca0a10bff3ce9248682475110a6868ed647b54f28b2e552712c39c`, ETag `0761bb22c630a431a5234a6a923d9633`, Last-Modified `2026-12-10 21:52:14 GMT`.
3. Compare the official `Enable Ontology APIs` section with `Scoped token mode [Beta]`. The scoped mode, when available and selected in SDK Token mode, needs no additional approval.

## Expected and actual

Expected: Both guides distinguish the unscoped flow requiring ISO or authorized role enablement from optional scoped token mode [Beta] requiring no additional approval when available and selected. User resource permissions still apply. Actual: Both guides and QA claim C04 state the unscoped enablement requirement universally. This can block a valid scoped route or direct unnecessary approval. No live tenant availability was verified; defect concerns documented meaning.

## Acceptance Criteria

- [ ] `integration.md` conditions Ontology API enablement on the unscoped OSDK route and describes the scoped token [Beta] availability and selection limit.
- [ ] `distribution.md` conditions destination setup on token mode; user resource permission requirement stays clear.
- [ ] Developer records new exact page hashes, source comparison, and focused navigation checks; independent review confirms corrected meaning.
- [ ] QA revises C04 separately, rebinds exact guide/fixture bytes, and keeps formal Q202 and TESTCASE-065 verdicts PENDING until final fresh source review and independent concurrence.

## Related Documentation

- `.ept/docs/document_index.md` FEATURE-015 documents; `pal-found-dev/references/widgets/integration.md` and `distribution.md` at candidate `dfe7961`.
- Official `https://www.palantir.com/docs/foundry/custom-widgets/use-osdk`, decoded-body SHA-256 above.
- QUESTION-202 Architect comment `20261211-173053-@architect`; DEV-STORY-066 comment `20261211-173101-@architect`; QA same-byte comment `20261211-172953-@qa-engineer`.
- Linked TESTCASE-065 and prior TESTEXEC-069. Earlier TESTCASE-069/TESTEXEC-069 closed for original offline scope only.

## Notes

Developer owns guide wording. QA owns fixture C04 and focused retest. Existing unscoped route, beta availability limit, and user permissions must remain accurate.
