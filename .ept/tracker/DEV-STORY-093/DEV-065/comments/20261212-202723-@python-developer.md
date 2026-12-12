Subject: Purpose v2 verifier candidate and security self-review
Created: 2026-12-12T20:27:23
Updated: 2026-12-12T20:27:23
---
## Scoped candidate
- Commit 053edd4ab69e4728e0832269129dcaaa35a04891, parent 98c8bc6289009b0353753af6f8a8ebe33f36765c, isolated worktree .ept/tmp/dev065_purpose_v2.
- Modified only tests/fixtures/offline/rest-acceptance/formal_domains.py SHA-256 033BC75F6AEE5F22BC1F054C965CCA6B765C9F9BDFBCBE8133B9992F1F669862 and tests/test_offline_rest_acceptance_guards.py SHA-256 FE772396D6F03D30AB7611EC86C0A431E6331AB97D54DB6075DC3DDA19ADF6D0. Both files verified on disk and Git worktree clean.
- V2 requires exact fourteen IDs, frozen candidate ancestor, full distributed skill tree continuity, Git-bound inventory, artifact hashes, four separate roles plus scorer, SDK synthetic checks, six reader dimensions, independent approval and optional process-scoped controls. V1 branch retained. No QA evidence created or accepted.
## Verification
- Workspace .venv guard suite: 74 passed. Ruff, py_compile and CRLF-aware git diff --check: exit 0. Global 425 acceptance remains pending.
## OWASP self-review
- Git calls use argument arrays without shell interpolation. Revision checked as 40-char hash via ancestry; evidence paths reject traversal, empty segments, colon and NUL. All claimed bytes read from Git and SHA-256 checked. No credentials, network call, or secured tenant operation in verifier. Fail-closed on missing, changed, reused or pending evidence. Independent QA still checks truth of observed results and sanitized publication.
## Open dependency
- BUG-SUB-123 current Build behavior SHA conflicts with frozen REST075 case provenance. Historical/current split awaits Architect ruling; this commit does not edit historical reports or ledger. Independent code review requested. No DEV-065 status change.
