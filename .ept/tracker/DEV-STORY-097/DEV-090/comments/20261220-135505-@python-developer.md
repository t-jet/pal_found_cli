Subject: Source-bound guide candidate and self-review
Created: 2026-12-20T13:55:05
Updated: 2026-12-20T13:55:05
---
## Candidate
- Isolated commit 15af969a98d78b04b2d93f57e5ce3c5ffd9a274b from skills d9878b4. Modified .agents/skills/pal-found-dev/references/pipelines/repositories.md only; guide SHA-256 ECD3E40CD65DC5C2DAEA3B06DDF5E8830C41A1BB4A6B608496256653E0B19E48. Added tests/test_repository_ci_faq_guides.py under UNITTEST-089. No deleted files or shared navigation/audit/index edits.
- Official Custom CI and FAQ URLs and exact response hashes are bound in WORK-045 comments 133130/133148; Architect source review 133327. Guide covers beta ci.additions.yml jobs, source import/permission/export prerequisites, secret-presence check, per-commit Checks and selected FAQ recovery.
## Verification
- Focused guide/skill tests: 12 passed. Topic guard set: 19 passed. Ruff, py_compile and Git diff check passed. Existing Python environment emitted dependency and pytest-asyncio warnings; no tests failed. Shared audit metadata remains integration-owner scope.
## Security and limits
- OWASP review: no credentials embedded, secret value never printed, denied Source access stops, egress/export owner review explicit, no runtime network or tenant action in candidate. Documentation example is synthetic; no live CI/build credit.
