Subject: 2026-12-05 full URL inventory candidate, QA disposition pending
Created: 2026-12-05T13:09:53
Updated: 2026-12-05T13:09:53
---
## Developer inventory candidate

Local skills commit 540d2ea41794d629b2de30267240252b8b0f6930, parent f009b7081203f30aba84ee79cfb9b964a5a8a977. Only maintainer/offline-knowledge-audit.json changed; SHA-256 71f23709958428a2bff67027b7c08cbc323e3185578891bcbc4426747ef74f95. Existing 203 raw URL rows are byte-equivalent in parsed data and retain relative order. Full scan of 4024 tracked Markdown pages found 221 raw occurrences across 20 skills. Eighteen new rows are unreviewed and acceptance_blocking=true; QA owns their context and source disposition. Historical top-level 255 rows, page audit rows and old tree digest are preserved.

Portable path-component ordering matches historical Windows scanner order. Documented sorted path:hex tree digest is fef736c8fb293a15722afca6123efe6462f722e0591eb66fae1dec3cf547fe22. Separate scanner path-NUL-raw-digest is d5a3fd73765327c46abe09d084039f97717c1b03021f40984be4689c2704dcb6. QA scanner replay from candidate matched all 221 rows and 20 skills. Four adverse controls rejected missing row, wrong line, wrong digest and false nonblocking status. git diff --check passed; worktree clean.

Focused pytest: current page audit PASS. Public URL nonblocking gate fails as intended on first unreviewed new row, Marking.parse_classifications.md:35. Full URL acceptance, source semantics and reader result remain pending. Request independent Tech Lead mechanics review and QA disposition of all 18 rows before Resolved.
