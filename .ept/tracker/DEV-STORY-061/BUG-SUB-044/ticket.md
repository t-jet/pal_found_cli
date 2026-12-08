---
id: BUG-SUB-044
type: bug_subtask
title: Branch context audit hash and URL lines stale after fixture addition
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: Medium
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.65
---

# Branch context audit metadata drift

## Severity and affected version
Medium. Present at skills candidates a5a5d4bd0f990095e5b8aad639cd9590e1d13e26 and f41a8e632be25f7c4dbb0a7e9b6c99ca65e018e9.

## Reproduction
From either pinned worktree run `python -B -m pytest -p no:cacheprovider tests/test_offline_topic_acceptance.py::test_offline_knowledge_audit_tracks_current_local_pages tests/test_offline_topic_acceptance.py::test_all_public_url_contexts_have_nonblocking_local_disposition -q`. Both fail, exit 1.

## Expected and actual
DEV-STORY-061 audit should bind the current reviewed contexts.md page: SHA-256 eb9ab189857363c2dc3c0c522da095eb1ec188b66888c1220b3905288ea2d825, 78 lines, three optional URL contexts at lines 76-78. Audit still binds prior SHA-256 a2d425841cac94c25eb4cd6366e043f30709e665bc11d90bebeb0cf328d1bf0a, 73 lines, URLs at lines 71-73. Commit 6562cd8 added five fixture lines without audit reconciliation.

## Acceptance criteria
- [ ] Independently review changed page against existing review and preserve review history.
- [ ] Update audit file hash, line count, review binding, and all three URL line/context rows.
- [ ] Both focused tests pass at corrected candidate.

## References
DEV-STORY-061 owns the all-skill audit. TESTEXEC-061 is primary test execution; TESTEXEC-072 is linked integration triage. QUESTION-203 isolation hold is separate.
