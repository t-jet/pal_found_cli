Subject: Two-page token-mode fix ready for independent review
Created: 2026-12-11T17:41:23
Updated: 2026-12-11T17:41:23
---
## Implementation
Exact stage3 parent dfe79613344cd7fc985b3074a501b1cc054e6a0b; isolated clean commit 7958c41a048eeb85710cece0f01b7db8d5504325. Only widget integration.md and distribution.md changed. Integration now conditions administrator enablement on the unscoped route; scoped token mode [Beta] needs no additional approval only when available and selected. Distribution checks destination token mode, preserves unscoped setup persistence, and requires user resource permissions in either mode. Source comparison: official use-osdk same-byte response SHA-256 8000af796eca0a10bff3ce9248682475110a6868ed647b54f28b2e552712c39c; Architect source ruling Q202 20261211-173053. New integration page SHA-256 96c5f337d8d6263fa2d1d308e899ecfae1f36832c50d5dbf18e0990a9ff86f6e; distribution SHA-256 522cfa33f1beb4cd745d076bcf06dd21c6e88b5a9e5b659aff443b9b49a86589.
## Verification and limits
python -m pytest -q tests/test_skill_documentation.py tests/test_offline_skill_gate.py: 12 passed. Six required headings and local links verified for both pages. git diff HEAD^ HEAD --check passed; clean worktree. tests/test_offline_url_inventory.py: 3 passed, 2 failed as expected because modified page line contexts and whole-tree digests need a separately owned URL audit reanchor. QA expected.json unchanged. No live tenant run or final source PASS.
## Security self-review and handoff
OWASP Top 10: documentation-only change adds no executable code, credentials, token material, network request, or access-control bypass; it keeps runtime user permissions explicit. Request independent Tech Lead/Architect review against exact commit and QA focused C04 retest/rebind. Keep BUG113 In Progress until review and audit dependency are reconciled.
