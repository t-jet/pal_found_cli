Subject: Root cause and scoped ObjectType anchor plan
Created: 2026-11-30T16:27:58
Updated: 2026-11-30T16:27:58
---
## Root cause and fix plan
- Frozen skills commit a5a5d4b renders ObjectType behavior as one operation table. Eight exact contract links resolve, but no H1-H6 heading names any affected method. Reproduced by reading the frozen page and BUG-SUB-051 per-ID list; this is an anchor gap, not an SDK contract omission.
- Replace only the eight operation table rows with eight method headings and source-equivalent link/procedure text. Keep prerequisites, examples, checks, recovery and access boundary unchanged. Verify each slug is unique and resolves to its exact contract.
- Add a focused eight-ID anchor/link guard; run domain tests, local-link checks, lint and diff checks in an isolated worktree. Record old and new page hashes. Historical F079 accepted evidence binds the old page hash, so release transfer needs independent QA rebind and review.
