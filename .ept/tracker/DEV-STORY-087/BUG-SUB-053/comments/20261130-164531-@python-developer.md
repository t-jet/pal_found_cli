Subject: AIP operation anchors committed; 151 REST087 tests pass
Created: 2026-11-30T16:45:31
Updated: 2026-11-30T16:45:31
---
## Fix and verification
- Local commit a21a0dcaed96564a655291235ba92300af8e0c8a descends from frozen a5a5d4b. Changed only Session.md, ModelStudioConfigVersion.md and REST087 tests.
- Added unique create/get/list headings on Session and get heading on ModelStudioConfigVersion. Each section links its exact contract and offline fixture. Existing procedures, SDK limitations and access boundaries remain intact. Pages are 194 and 128 lines.
- Session SHA-256 changed def28ab09... to f8704825fa5390022e61c05e4b1ce463c626660c89eed29d21d8fe27efd08d56. ModelStudioConfigVersion changed 4622b5cd... to 5b7e9f318b2341ec529da30abb25056208a1a14e9f5437a099bfb9faf944f3fe.
- Four positive anchor checks and twelve missing/duplicate/broken-link mutations passed. Full REST087 suite: 151 passed. Ruff passed. All 45 local links on changed pages resolve. Plain git diff --check passed; worktree clean. Existing requests and pytest-asyncio dependency warnings were not suppressed.
- OWASP review: documentation and offline tests only. No authentication, authorization, network call, token handling or executable SDK path changed. New links are local paths and targets exist. No secrets added.
- Historical F087-06 through F087-14 and F087-38 through F087-41 are 13 PASS rows bound to old behavior hashes. Reports stay unchanged. Independent QA must review and rebind all 13 current page hashes before formal acceptance transfers. No tenant or isolated reader claim. Time measured for this scoped fix: 0.1 hour.
