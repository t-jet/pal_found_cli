Subject: 2026-12-01 fix and developer verification
Created: 2026-12-01T00:53:41
Updated: 2026-12-01T00:53:41
---
## Fix
- Commit `1ec70c5b0d2a1820f4cef298e8f770a7afc27a1b` descends from exact `55926d6c752c3b69b7481946ca518991347f6028`. Only T30 `references/branching/integrations.md` and its `maintainer/offline-knowledge-audit.json` rows changed. Guide now states direct datasource-backed Ontology outputs cannot be used on branches, Beta enrollment remains conditional, and dataset-backed branch testing needs compatible semantics, resolved inputs, permissions and verified build/result. Source checked: https://www.palantir.com/docs/foundry/pipeline-builder/outputs-add-ontology-output and https://www.palantir.com/docs/foundry/pipeline-builder/branches-overview .
- New guide SHA-256 `4b2e4f5c6ee5a4cfe25eaeef0b555c3fade1808617b1cf32dbf756818969d1bd`, 140 lines; audit row matches and remains `UNCERTAIN` pending independent semantic review. Six unchanged optional URL contexts were re-anchored; prior independent review remains historical.
## Verification
- `python -m pytest -q tests/test_branch_security_examples.py tests/test_offline_topic_acceptance.py`: 17 passed. Existing environment emitted requests dependency and pytest-asyncio configuration warnings; no warnings suppressed. `git diff HEAD^ HEAD --check`: PASS. Worktree clean.
- OWASP Top-10 self-review: documentation and audit data only; no code execution, credentials, access-control bypass, network-on-import, or new public-reading dependency. The guide keeps authorization and branch verification explicit. No tenant action.
- Regression limit: developer checks establish local guidance and structural integrity. Fresh independent T30-PB-01 reader/scorer and Tech Lead review must bind this exact commit before QA closes defect or TESTEXEC-072.
