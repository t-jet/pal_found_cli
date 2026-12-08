---
id: BUG-SUB-054
type: bug_subtask
title: 'REST Connectivity, streams, SQL queries: 40 missing behavior anchors'
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.08
---

# BUG-SUB-054: REST Connectivity, streams, SQL queries: 40 missing behavior anchors

## Description

## Defect
At frozen isolated candidate `a5a5d4bd0f990095e5b8aad639cd9590e1d13e26` (SDK 1.101.0; source commit `168d51910570b6966afa2320333ab36f6a3f7ccf`), 40 owned operations on 8 behavior page(s) lack any operation-specific Markdown heading. Their exact contract links work; this is a behavior-anchor gap under FEATURE-015 REST authoring contract and TESTCASE-063 C063-02. Severity High: blocks exact operation navigation and common REST acceptance.

## Reproduce
1. Run `python .ept/tmp/qa063/audit_case063_routes.py` in the workspace at the frozen candidate. It exits 0 after writing per-ID static findings to `.ept/tmp/qa063/case063_route_audit.json` (SHA-256 `5ae04482060614fa220e07834303787c8c066bedebae5e1ed4f874b749132c42`).
2. For every ID below, open its listed behavior page and search H1-H6 heading text for either the bare method or `Resource.method`. Both are absent. Follow the page's local link to the exact per-operation contract; the contract exists.
3. Compare C063-02 revision 3 expectation in TESTCASE-063: one unique operation-specific behavior heading and a resolving Markdown fragment per ID.

## Exact affected IDs and frozen page bytes
- `references/rest/v2/connectivity/Connection.md` SHA-256 `6f610fdc657a5eae0c3d678f5405ebaf6019ddc242d9ecde5ef7a6b9dbbece2e`: `v2.connectivity.Connection.create`, `v2.connectivity.Connection.get`, `v2.connectivity.Connection.get_configuration`, `v2.connectivity.Connection.get_configuration_batch`, `v2.connectivity.Connection.update_export_settings`, `v2.connectivity.Connection.update_secrets`, `v2.connectivity.Connection.upload_custom_jdbc_drivers`.
- `references/rest/v2/connectivity/FileImport.md` SHA-256 `ba486543eb8eab61dbc3c6abc2e23837339bb168ff0e065a08b7575a6236a1bf`: `v2.connectivity.FileImport.create`, `v2.connectivity.FileImport.delete`, `v2.connectivity.FileImport.execute`, `v2.connectivity.FileImport.get`, `v2.connectivity.FileImport.list`, `v2.connectivity.FileImport.replace`.
- `references/rest/v2/connectivity/TableImport.md` SHA-256 `27a2a4d1b642f5695e3ad8e27e10a82d69c0d3c4cba333f098aa0981465c5073`: `v2.connectivity.TableImport.create`, `v2.connectivity.TableImport.delete`, `v2.connectivity.TableImport.execute`, `v2.connectivity.TableImport.get`, `v2.connectivity.TableImport.list`, `v2.connectivity.TableImport.replace`.
- `references/rest/v2/connectivity/VirtualTable.md` SHA-256 `ca55b9828741038afdbd370b468de7a810873ae6e381f43ec1f5b4f6968d1ee3`: `v2.connectivity.VirtualTable.create`.
- `references/rest/v2/sql_queries/SqlQuery.md` SHA-256 `c1e2e5bfdf33cdbcf5cf4f3cd5fd4cfc41a2b035cfeccd1094c6af6d06ae2104`: `v2.sql_queries.SqlQuery.cancel`, `v2.sql_queries.SqlQuery.execute`, `v2.sql_queries.SqlQuery.execute_ontology`, `v2.sql_queries.SqlQuery.get_results`, `v2.sql_queries.SqlQuery.get_status`.
- `references/rest/v2/streams/Dataset.md` SHA-256 `6a6c22098387329084fa9b8e10869fe9a5ee8ba3d36c30079f8e4624c846b4f0`: `v2.streams.Dataset.create`.
- `references/rest/v2/streams/Stream.md` SHA-256 `8ed15dd6619257e9deedbc1e16618e5d41984cc976b303a84a4c476bbc2b2361`: `v2.streams.Stream.create`, `v2.streams.Stream.get`, `v2.streams.Stream.get_end_offsets`, `v2.streams.Stream.get_records`, `v2.streams.Stream.publish_binary_record`, `v2.streams.Stream.publish_record`, `v2.streams.Stream.publish_records`, `v2.streams.Stream.reset`.
- `references/rest/v2/streams/Subscriber.md` SHA-256 `8cee0276af9e9c06e000478b1635d8df753738b30d3bb13a10ac749d6a92c5e5`: `v2.streams.Subscriber.commit_offsets`, `v2.streams.Subscriber.create`, `v2.streams.Subscriber.delete`, `v2.streams.Subscriber.get_read_position`, `v2.streams.Subscriber.read_records`, `v2.streams.Subscriber.reset_offsets`.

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
