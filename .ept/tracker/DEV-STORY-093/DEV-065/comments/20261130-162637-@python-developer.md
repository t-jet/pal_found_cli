Subject: Contract continuity implementation and review handoff
Created: 2026-11-30T16:26:37
Updated: 2026-11-30T16:26:37
---
## Implementation checkpoint
- Commit `224cb6949b82e77e5e91f87dfb9d66e7d9193d13` in isolated skills worktree `pal_found_cli_skills/.ept/tmp/dev065_contract_continuity`; two files: formal domain adapter and guard tests. No formal reports, guide pages, or contract pages changed.
- Adapter binds all 261 historical operation contract paths and hashes to immutable a21a3be evidence, historical Git blobs, current register, and candidate Git blobs. Changed pages require one exact, Git-bound supplement per operation with reviewed content ancestry, separate technical/reader/approval logs, distinct QA identities, and PASS bindings. Pending Governance IDs cannot count as historical rows.
- Historical a21a3be run passes 261 IDs, 6,316 checks, 337 behavior/example blobs, and 261 contract bindings. Corrected candidate 13e5638 fails as intended for the exact 14 changed historical contract IDs without supplements. No real supplements or fresh reader approval claimed.
- Focused pytest: 57 passed. Adapter coverage: 99% after direct CLI run; Ruff, scoped mypy, compile, and git diff --check pass. Synthetic local Git controls cover missing, duplicate, wrong contract/candidate/source/reader/reviewer, tampered evidence, and changed wire. No network in tests.
- OWASP review: subprocess uses argument arrays; revision is full SHA; artifact paths are constrained; Git hashes and role separation are checked. No credentials, imports with network effects, or outbound calls added. Git blob and log checks provide integrity, not operating-system sandbox proof.
- Release wiring gap: `scripts/verify_feature015_release.py::check_operations` does not call `formal_domains.py`; only `tests/test_offline_rest_acceptance.py::test_published_formal_domain_evidence_matches_candidate` invokes it. This commit hardens adapter/test only. Independent release verifier wiring remains required before claiming G1-G7 protection. Tech Lead review requested via CODEREVIEW-065.
