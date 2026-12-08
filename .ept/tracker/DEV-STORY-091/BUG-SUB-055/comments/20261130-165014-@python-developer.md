Subject: Root cause and scoped fix plan
Created: 2026-11-30T16:50:14
Updated: 2026-11-30T16:50:14
---
## Root cause and reproduction
- Frozen a5 MediaSet page lists 19 methods only in Procedure table; WidgetSet.get appears only in prose/link. Neither page has operation-specific H1-H6 heading, so C063-02 revision 3 cannot resolve behavior fragments. Exact contracts and links exist.
- Reproduce with the frozen C063-02 route audit: all 20 IDs have zero matching headings; expected one unique bare or Resource.method heading each. SDK 1.101.0, source commit 168d519, offline Markdown only. No application log applies; static audit artifact SHA-256 5ae04482 is linked in TESTCASE-063.
## Plan
- Edit only these two behavior pages in isolated a5 worktree. Put method headings beside existing procedure text; keep contract targets, access limits and examples.
- Add focused 20-ID test for exact unique slug, contract link, and missing/duplicate/wrong-heading/table-only controls. Run domain fixture tests, link checks, Ruff, line limit and diff check. Record before/after hashes and request independent Tech Lead review plus QA retest. No historical accepted IDs share these two pages.
