---
id: BUG-SUB-046
type: bug_subtask
title: Four branch and security pages retain stale audit review and URL bindings
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: Medium
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.5
---

# Four stale branch and security audit rows

## Severity and affected version
Medium, skills candidate 2fe1438b1ed6d089133bb83f6e435560d667dd57. Static audit defect; no runtime error.

## Reproduction
Run `python -B -m pytest -p no:cacheprovider tests/test_offline_topic_acceptance.py::test_offline_knowledge_audit_tracks_current_local_pages tests/test_offline_topic_acceptance.py::test_all_public_url_contexts_have_nonblocking_local_disposition -q` in pinned candidate: 2 FAIL, exit 1. Compare audit file/URL rows with current guide bytes.

## Expected versus actual
Audit must bind current independently reviewed bytes and every optional URL at its actual line. `global.md`: audit 3854b2efbb6f7972059018c5e0aa819156579fdefc48f1f822dd103e4317130f/89 lines, actual ae9bbd587af190e87296c10b0e6f4bcfa6d9062c4a9d3b44e957b86640b51ce3/92, URL rows 88-89 versus 91-92. `integrations.md`: audit 65854e4e747403cc56833fb6d80e5aee80ffd0d0f17c789166e0e272ac19bead/71, actual 8a3ec628ddb87bd21f49461c827817cc926677125df43e9111d259a18b344bdb/133, URL rows 67-71 versus 128-133; Developer Console URL at 131 absent. `compute-branches.md`: audit dff393c7a4cb504c4e5bd0c66ecf818ea9083f8ccc43c04aa29a6414f9c16ee4/72, actual d641d92f628e89ebdd05ee89f670d9759569591b79751c8a29557805def4fb68/79, URLs 70-72 versus 77-79. `platform.md`: audit 68990679bdfb8d29d4582c003699da9f2ca26a33f29f26b56e6c05a8cb84b02b/70, actual 453453ee49b8dd176f9e9eec6b4e32c1a549515abdaf685041721cc240d6d1e7/74, URL 70 versus 74. Prior PASS cannot be carried to changed bytes.

## Acceptance criteria
- [ ] Reconcile four file rows, 11 moved URL rows, and new Developer Console URL; retain review history.
- [ ] Independently review changed pages before claiming current PASS.
- [ ] Both focused audit tests pass at corrected pinned candidate without altering guide meaning.

## References
DEV-STORY-061 audit owner; TESTEXEC-061 and TESTEXEC-072 linked. BUG-SUB-044 covers only contexts.md.
