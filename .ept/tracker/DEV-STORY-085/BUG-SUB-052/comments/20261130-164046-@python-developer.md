Subject: Baseline reproduction, root cause, and fix plan
Created: 2026-11-30T16:40:46
Updated: 2026-11-30T16:40:46
---
## Baseline reproduction and root cause
- Frozen skills a5a5d4b, SDK 1.101.0. Four page SHA-256 values match ticket: Execution 8cc42415, Query 7465fbf9, ValueType d66867f0, VersionId 73718df5.
- Heading scan of all four pages exited 0 and found only generic concept, procedure, result, and access headings. It found zero headings for the eleven owned operation IDs. Existing table or prose rows link the exact contract.
- Cause: operation guidance sits in tables and prose; behavior pages never give those operations their own Markdown headings or fragments.
## Fix plan
1. Preserve source-backed prose and contract links while adding one unique method heading per owned operation in the four pages.
2. Add focused checks for missing, duplicate, wrong-method, and table-only anchors; show baseline failure and corrected pass.
3. Run Functions domain suite, local link and 300-line checks, Ruff and diff check. Record old/new page hashes and hold eleven historical formal results for scoped QA rebind. Request independent Tech Lead review.
- No network or tenant call. Work stays in isolated a5 worktree under .ept/tmp.
