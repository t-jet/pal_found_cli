Subject: Integrated guide and URL audit candidate for independent review
Created: 2026-12-12T17:06:46
Updated: 2026-12-12T17:06:46
---
## Exact candidate
Isolated branch codex/feature015-widget-branch-audit at commit 1386f901d476ebb2e62469b574fea1d5c567c531, tree b3bd5465925404c1c58d9f9d7e04d48970f886b7. Parent chain: 7c9661f, reviewed BUG122 guide fix 875a4c02, reviewed Widget URL audit correction cherry-pick 0f9c380, and audit reanchor 1386f90. Whole diff from 7c9661f has exactly two files: branching/git.md plus five reviewed lines, and maintainer/offline-knowledge-audit.json. Guide SHA-256 8f4dfd5b248374142461090df4f5987f90f287fb810bf7166491602070461da3 is byte-identical to reviewed 875a4c02; audit SHA-256 26e05c7be8b666232918fc278920e05d91cbc4f54b13af3d0cb077dca5cf9f80.

## Reanchor and verification
Reviewed-policy full scan found exact 4,024 Markdown pages and 221 raw URL rows. All 221 path, line, URL and context fields match current bytes after only two Branching links moved from lines 66/67 to 71/72. New source-tree SHA-256 8245e561800eaed349b9d1dd768d50346bd391412f030cd5bcb9dec2fa49725b; scanner-tree SHA-256 3f1e5fdce42f8b37cca7ea0207536a1fbda0c674b735a1af30f3f54876b36903. Widget row decisions from QA comment 20261212-165123 remain 212 optional provenance/0 unreviewed. Branching file current hash and 72 lines are bound; prior whole-page PASS is kept in review_history, current verdict UNCERTAIN until T27 reader review. Independent counts 145 PASS/47 UNCERTAIN. Top-level historical inventory and prior audit fields unchanged. Six targeted URL audit and negative-guard tests passed; scoped diff --check passed; worktree clean.

## Review boundary
Request independent QA and Tech Lead exact-commit readback. BUG106 stays In Progress; global release candidate, T27, BUG107 closure, live effect and whole-feature acceptance remain pending.
