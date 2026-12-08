---
id: BUG-SUB-052
type: bug_subtask
title: 'REST Functions: 11 missing behavior anchors'
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.08
---

# BUG-SUB-052: REST Functions: 11 missing behavior anchors

## Description

## Defect
At frozen isolated candidate `a5a5d4bd0f990095e5b8aad639cd9590e1d13e26` (SDK 1.101.0; source commit `168d51910570b6966afa2320333ab36f6a3f7ccf`), 11 owned operations on 4 behavior page(s) lack any operation-specific Markdown heading. Their exact contract links work; this is a behavior-anchor gap under FEATURE-015 REST authoring contract and TESTCASE-063 C063-02. Severity High: blocks exact operation navigation and common REST acceptance.

## Reproduce
1. Run `python .ept/tmp/qa063/audit_case063_routes.py` in the workspace at the frozen candidate. It exits 0 after writing per-ID static findings to `.ept/tmp/qa063/case063_route_audit.json` (SHA-256 `5ae04482060614fa220e07834303787c8c066bedebae5e1ed4f874b749132c42`).
2. For every ID below, open its listed behavior page and search H1-H6 heading text for either the bare method or `Resource.method`. Both are absent. Follow the page's local link to the exact per-operation contract; the contract exists.
3. Compare C063-02 revision 3 expectation in TESTCASE-063: one unique operation-specific behavior heading and a resolving Markdown fragment per ID.

## Exact affected IDs and frozen page bytes
- `references/rest/v2/functions/Execution.md` SHA-256 `8cc42415c928a72600387a44ddfb0f1a88b29c26745c2417dd6657bd1630f5d8`: `v2.functions.Execution.cancel`, `v2.functions.Execution.get_result`.
- `references/rest/v2/functions/Query.md` SHA-256 `7465fbf96a845def83e30b6099ce4f609bbe70221afb56eb236ca682b0122f69`: `v2.functions.Query.execute`, `v2.functions.Query.execute_async`, `v2.functions.Query.get`, `v2.functions.Query.get_by_rid`, `v2.functions.Query.get_by_rid_batch`, `v2.functions.Query.streaming_execute`, `v2.functions.Query.streaming_execute_events`.
- `references/rest/v2/functions/ValueType.md` SHA-256 `d66867f0e0745c6460a84663b54f57dffde7348e9a2c4d6c7d1b1873c2ad6127`: `v2.functions.ValueType.get`.
- `references/rest/v2/functions/VersionId.md` SHA-256 `73718df5f9ed202ff88ac4f4501f06606e9195600036525d3bf6ae546ebf2571`: `v2.functions.VersionId.get`.

## Expected and actual
Expected: each listed ID has exactly one unique operation-specific heading (`method` or `Resource.method`) and a working behavior-page fragment, with existing prose, examples and contract link retained. Actual: 0 such headings for each listed ID; the contract link resolves, so this is not a missing contract or missing guide.

## Formal evidence impact
This story has 11 historically accepted operations on 4 changed behavior page(s): `v2.functions.Execution.cancel`, `v2.functions.Execution.get_result`, `v2.functions.Query.execute`, `v2.functions.Query.execute_async`, `v2.functions.Query.get`, `v2.functions.Query.get_by_rid`, `v2.functions.Query.get_by_rid_batch`, `v2.functions.Query.streaming_execute`, `v2.functions.Query.streaming_execute_events`, `v2.functions.ValueType.get`, `v2.functions.VersionId.get`. Preserve prior formal reports; after any page edit, independently re-review changed semantics and rebind page hashes for all listed accepted IDs, including those with existing headings.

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
