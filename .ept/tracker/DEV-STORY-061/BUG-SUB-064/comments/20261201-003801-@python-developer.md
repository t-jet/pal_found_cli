Subject: Fix, regression and review handoff
Created: 2026-12-01T00:38:01
Updated: 2026-12-01T00:38:21
---
## Fix
- Skills commit `74709c9` (parent `55926d6`) corrects `pal-found-functions/SKILL.md`, `references/query.md`, and `references/inputs.md`. Omitted `--version` now follows deployed endpoint policy; examples use authorized explicit versions and required `--preview`; execute/stream and get state distinct third-party OAuth scopes and resource access boundary. FEATURE-012 CLI and QA expected results untouched.
- DEV-STORY-061 audit current rows: SKILL SHA-256 `e711e20cd09e7c31ce8fac9daf91af1c2a6794bcaec64548478eb275ba9c6ca7` (67 lines); inputs `7cb6a03b40dcc8c803511492208ec36c3a25f88d394042161f170e12b736460d` (34); query `a1d6092282383ab8373af442452cb8b0552ae27206c4223e4cb7765e34a3aa2f` (58). All three current verdicts UNCERTAIN pending independent source and QA review. Prior review evidence and hashes remain unchanged.
## Verification
- Reproduced old misleading statements at `55926d6`; after fix, targeted search found no old omitted-version or optional-preview promise for execute/get/stream. `git diff --check` passed. `pytest -q tests/test_offline_topic_acceptance.py::test_offline_knowledge_audit_tracks_current_local_pages tests/test_offline_skill_gate.py`: 10 passed. Existing requests compatibility and pytest-asyncio config warnings were visible; none suppressed. No tenant call made.
## Security review and next step
- OWASP Top-10 self-review: documentation and audit data only; no new executable input path, secret, credential, network call, or access-control bypass. Explicit scope and preview caveats prevent permission overclaim. Independent Tech Lead semantic/source review and QA hash rebind remain required before current pages return to PASS. Time spent: 0.5 h in subtask field.
