Subject: Reproduction and narrow fix plan
Created: 2026-12-12T16:51:39
Updated: 2026-12-12T16:51:39
---
## Reproduction
At skills 7c9661f, references/branching/git.md SHA cec93413 covers a configured no-rejections block in lines 39-47. Full distributed skill search found no group-only rejection rule. Official branch-settings response SHA 90e42725 and Architect TESTEXEC-072 comment 20261212-164848 confirm that another group member approval can supersede a rejection when group approval alone is required; Require no rejections changes that outcome. No runtime application log exists for this documentation gap; exact guide bytes, source digest and tracker review are reproduction evidence.

## Fix plan
Add one conditional paragraph near existing review-policy example. Preserve configured no-rejections outcome and repository-access requirement. Validate one-file diff, local links and guide size at isolated 7c9661f worktree. Commit exact guide bytes, request independent Architect or Tech Lead and QA readback, then keep T27 packet/reader on hold until QA freezes corrected candidate. BUG106 owner retains audit JSON ownership; any URL reanchor follows separately.
