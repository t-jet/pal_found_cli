Subject: Widget URL row root cause and narrow correction plan
Created: 2026-12-12T16:52:14
Updated: 2026-12-12T16:52:14
---
## Grounded status
At immutable skills 7c9661f71590b78d433cb1dacc0d96c55d7f0717, DevModeSettingsV2.md is 85 lines, SHA-256 9ac543bc0a6e2f3bd8e6f39b211cae34c4088fd9115bae6178b9cb8a5951b539. Audit JSON SHA-256 22d3e3a5b0cc164a0dad3343a40bd570ed408e821e0ae50bc7b01ff34cbde5bc retains two unreviewed blocking rows at lines 81/82. The embedded candidate_commit is older 850ae18; git diff --quiet 850ae18 7c9661f -- .agents/skills exited 0, proving exact distributed skill byte continuity.

## Root cause and plan
The full URL inventory mechanics were reviewed at cb55d97, but Widget row disposition remained intentionally pending a fresh reader. QA independently classified both pinned links as optional provenance in BUG-SUB-106 comment 20261212-165123, after fresh BUG107 2/2 synthetic reader result and Tech Lead review 20261212-164708. I will change only the two row decisions/reasons/reviewer fields, derived disposition counts, and candidate binding text in an isolated audit JSON commit. Historical rows and 4,024-page/221-URL inventory remain intact. I will run targeted regression and seek independent QA/Tech Lead readback before resolving BUG-SUB-106. Final release candidate continuity and BUG107 closure remain separate.
