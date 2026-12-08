Subject: 2026-12-04 staged REST runner isolation candidate
Created: 2026-12-04T18:14:34
Updated: 2026-12-04T18:14:34
---
## Scoped candidate
- Commit `ab8ce52aabcef1b0944547323b35c7d4c2c30b15` on `codex/dev065-adapter-dec4`, based on si10 `55926d6c752c3b69b7481946ca518991347f6028`. Clean isolated worktree.
- Modified only `tests/fixtures/offline/rest-acceptance/runner.py` and `tests/test_offline_rest_acceptance.py`. Both files verified by file search. No transport data, QA prompts, expected results, ledger, or distributed skills changed.
- Runner clears staged local helper modules after each example. This prevents a prior example from changing a later example through Python module cache. Optimized Python now fails on runner import before assertion guards can be removed.
## Verification
- `python -m py_compile` on both files: exit 0. `python -m ruff check` on both files: exit 0. `git diff --check`: exit 0.
- Focused staged runner tests: 3 passed, 16 deselected, exit 0. Acceptance suite excluding formal candidate: 18 passed, 1 deselected, exit 0; existing dependency warnings unsuppressed. No real network calls in tests.
- Formal verifier at si10: exit 1 after eight historical reports, on changed Query.md behavior asset. This is a valid fail-closed result. Formal acceptance remains pending for 164 operations, 46 changed historical bindings, Q205 isolated reader evidence, and one 425-operation immutable candidate. No release or full acceptance claim.
- OWASP review: no credentials or external endpoint added; network and child dispatch denial remain active.
## Review request
Tech Lead: please review this bounded two-file commit and runner isolation regression. DEV-065 remains In Progress.
