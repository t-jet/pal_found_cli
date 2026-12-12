Subject: F075-11 Build guide URL audit reanchor candidate
Created: 2026-12-12T19:16:32
Updated: 2026-12-12T19:16:32
---
### Scoped audit correction for independent QA
- Source-reviewed Build.md commit 958fcde22f3bfe1831a9ceb46207fb72b029c48d (Tech Lead 20261212-190958, Architect 20261212-191320) remains byte-identical, SHA-256 9857d2e15003fa3fed512b64a382ad9b5c3fc265eb2de466500ad441e916fcd4.
- Isolated descendant 98c8bc6289009b0353753af6f8a8ebe33f36765c, tree 1a20dd1bd89ff0071d47c7d06f09a30060cdc0cf, changes only maintainer/offline-knowledge-audit.json SHA-256 c6b7a4879661521a5e8d0e62a407754a76ea0659f0bab42b0c11a6af2c3fd850. Build.md has no individual row in the 192 non-REST page audit, so only complete URL-tree metadata was rebound. Prior historical snapshot and all 221 occurrence/disposition rows retained.
- Recomputed 4,024 Markdown pages and 221 exact raw URLs. Source tree SHA-256 50fee71323b1c828a0efc3885ee11c4171b18b78e14e900ddc750ba742ae467b; scanner tree SHA-256 ff61a1a3db0aef0fa2484b6772c00e7ee3eac70e71b2287752d9a7b003a54e56. Focused URL/audit checks: 17 passed, 16 deselected; diff check PASS.
- Await independent exact-commit QA and Tech Lead readback. Historical F075-11 attempts remain failed; fresh reader, 14-operation acceptance and G7 remain pending.
