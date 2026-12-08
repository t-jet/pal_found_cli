Subject: Scoped Ruff fix committed and locally verified
Created: 2026-12-05T11:04:14
Updated: 2026-12-05T11:04:14
---
## Scoped fix and verification

- Isolated worktree `.ept/tmp/bug104_ruff_candidate` starts at exact skills main `bb6bbf5d546d7fe6093e5c3e7f48573f931b94cc`. Commit `d9eb94ebe250fe2440d7b925c6865bee1d8ed945` changes only `pyproject.toml`: F821 per-file ignore for exact frozen P04 and V5 reader-output paths. Branch `codex/feature015-bug104-ruff-archive` remains local; no push, PR or merge.
- Before fix, `python -m ruff check tests` exited 1: five P04 F821 and nine V5 F821. After fix, command exits 0. Stdin filename controls confirm unrelated `tests/test_bug104_f821_probe.py` still fails F821; adjacent archived `other.py` still fails F821; frozen V5 path still fails F401. `git diff --check` passes. Focused `tests/test_production_operations_examples.py`: 3 passed. Existing environment emitted RequestsDependencyWarning and pytest-asyncio loop-scope warning; no warning suppression.
- Exact Git-byte comparison against `bb6bbf5` passed for P04 reader SHA-256 `b94d103e8611ac6f6d2a98e02dc02fb65952aaeda2fb8518af531efb34865538`, V5 reader SHA-256 `d5bdfeba47a505bb3c817792f59ec3f10c87b182e4b2d4aebf2417bf42c88a96`, and archive manifest SHA-256 `7bd105e482250e3a1788a8b08f0776c9c5e69609858d25fb29d9df3d7f096ac1`. Whole archived subtree diff against parent exits 0; clean worktree after commit.
- OWASP review: config reads no secrets, adds no network or executable path, and preserves lint checks outside two exact evidence files. Narrow F821 exception prevents archived host-provided names from failing CI while other Ruff rules remain active.
- Independent Tech Lead review and QA exact-main CI retest remain required before BUG-SUB-104 closure; TESTEXEC-073 scoped verdict remains held.
