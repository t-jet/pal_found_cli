Subject: Release formal adapter wired at af1678a; independent review requested
Created: 2026-11-30T16:59:21
Updated: 2026-11-30T16:59:21
---
## Implementation
- Commit af1678a on isolated branch codex/feature015-bug056-release-formal, parent c5345041. Modified scripts/verify_feature015_release.py and tests/test_feature015_release_gate.py only. Clean worktree; no formal report or skill page edits.
- Default release verify now runs committed formal_domains.py with committed partitions.json at exact HEAD. Nonzero exit, missing/tampered adapter input, optimized Python, invalid summary, or incomplete 425 accounting records operation_formal_evidence failure. Adapter owns 261 historical contract hashes and one-to-one supplement validation.
## Verification
- Focused release plus formal adapter tests: 51 passed, 0 failed. Real adapter accepts unchanged 261/164 baseline; local Git clone with one changed accepted contract and no supplement fails with Missing formal contract supplements.
- Ruff, scoped mypy, compileall and git diff --check pass. Full release command exits 1 as expected: candidate anchor changed, 164 operation QA/provenance pending, 40 skill reviews pending; no operation_formal_evidence error.
## OWASP self-review
- No network or credentials added. Git and adapter calls use argument arrays, fixed paths, exact SHA, bounded timeouts and committed blob hashes. Untrusted adapter failure remains blocking.
## Review request
- Tech Lead: review af1678a wiring and adverse controls before QA retest. TESTEXEC-065 owns final release candidate check; no acceptance or bug closure claimed.
