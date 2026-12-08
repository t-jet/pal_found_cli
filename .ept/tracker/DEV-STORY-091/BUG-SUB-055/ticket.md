---
id: BUG-SUB-055
type: bug_subtask
title: 'REST Media sets and widgets: 20 missing behavior anchors'
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.25
---

# BUG-SUB-055: REST Media sets and widgets: 20 missing behavior anchors

## Description

## Defect
At frozen isolated candidate `a5a5d4bd0f990095e5b8aad639cd9590e1d13e26` (SDK 1.101.0; source commit `168d51910570b6966afa2320333ab36f6a3f7ccf`), 20 owned operations on 2 behavior page(s) lack any operation-specific Markdown heading. Their exact contract links work; this is a behavior-anchor gap under FEATURE-015 REST authoring contract and TESTCASE-063 C063-02. Severity High: blocks exact operation navigation and common REST acceptance.

## Reproduce
1. Run `python .ept/tmp/qa063/audit_case063_routes.py` in the workspace at the frozen candidate. It exits 0 after writing per-ID static findings to `.ept/tmp/qa063/case063_route_audit.json` (SHA-256 `5ae04482060614fa220e07834303787c8c066bedebae5e1ed4f874b749132c42`).
2. For every ID below, open its listed behavior page and search H1-H6 heading text for either the bare method or `Resource.method`. Both are absent. Follow the page's local link to the exact per-operation contract; the contract exists.
3. Compare C063-02 revision 3 expectation in TESTCASE-063: one unique operation-specific behavior heading and a resolving Markdown fragment per ID.

## Exact affected IDs and frozen page bytes
- `references/rest/v2/media_sets/MediaSet.md` SHA-256 `7accfd8894186746cba4104c5cae0218d3c366038c0af115aa1c5a7fb592d94f`: `v2.media_sets.MediaSet.abort`, `v2.media_sets.MediaSet.calculate`, `v2.media_sets.MediaSet.clear`, `v2.media_sets.MediaSet.commit`, `v2.media_sets.MediaSet.create`, `v2.media_sets.MediaSet.get`, `v2.media_sets.MediaSet.get_result`, `v2.media_sets.MediaSet.get_rid_by_path`, `v2.media_sets.MediaSet.get_status`, `v2.media_sets.MediaSet.info`, `v2.media_sets.MediaSet.metadata`, `v2.media_sets.MediaSet.read`, `v2.media_sets.MediaSet.read_original`, `v2.media_sets.MediaSet.reference`, `v2.media_sets.MediaSet.register`, `v2.media_sets.MediaSet.retrieve`, `v2.media_sets.MediaSet.transform`, `v2.media_sets.MediaSet.upload`, `v2.media_sets.MediaSet.upload_media`.
- `references/rest/v2/widgets/WidgetSet.md` SHA-256 `6edcc508ad7ed8ca36cbbec37a9e2397102ca194989e2099f58b6fb6e7948ad4`: `v2.widgets.WidgetSet.get`.

## Expected and actual
Expected: each listed ID has exactly one unique operation-specific heading (`method` or `Resource.method`) and a working behavior-page fragment, with existing prose, examples and contract link retained. Actual: 0 such headings for each listed ID; the contract link resolves, so this is not a missing contract or missing guide.

## Formal evidence impact
This story has no historically accepted operations on these changed pages; retain prior source and page evidence for unchanged material.

## Verification and scope
Domain owner adds meaningful headings without rewriting accepted prose; rerun per-ID anchor audit and local link checks. QA reviews changed page bytes, reader behavior and all accepted IDs sharing a changed page. Discovery is TESTCASE-063 static case-readiness audit and independent Tech Lead disposition `20261130-161430-@tech-lead`; TESTEXEC-063 has not begun. No live tenant/network call or credential is involved.

## Acceptance Criteria

- [ ] Every listed ID has exactly one unique bare `method` or `Resource.method` heading and a resolving behavior-page fragment.
- [ ] Existing contract links, meaningful procedure prose, examples and source restrictions remain accurate.
- [ ] Independent QA reruns all affected IDs, checks reader navigation, and rebinds/reviews every historically accepted operation sharing changed page bytes.

## Related Documentation

- `.ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md`
- `.ept/docs/deliverables/development/FEATURE-015-rest-operation-partitions.json`
- TESTCASE-063 C063-02 revision 3 and Tech Lead disposition `20261130-161430-@tech-lead`.

## Notes

- Preserve historical formal reports; do not count this static defect discovery as TESTEXEC-063 execution or release sign-off.
