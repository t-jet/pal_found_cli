Subject: Reviewed source-scope guard candidate 97ac24b
Created: 2026-12-16T13:55:22
Updated: 2026-12-16T13:55:22
---
## Scope and evidence
- Exact parent: d937fef64b14bb7f87c997e4f7d7de08c4d84b14; commit: 97ac24bb91b9fc4588ca75fa484c715cacb3cfa6; tree: d098d7672b66e72d1b15fd42911675c39e90a68f.
- Modified only tests/test_offline_topic_acceptance.py. QA expected.json unchanged, SHA-256 C25652C37393D0CF5D3FC286F9F497114577A9855475613561FC8F15653520D5. No files created or deleted.
- Root cause: source guard required old source-only scope for every claim, rejecting independently reviewed a7 source-only and T07 reader-design states. Guard now binds three approved scopes, their verdict limits, a7 source/reader evidence, and exact nine reviewed T07 claim IDs. Seven negative controls reject unknown or mismatched scope/evidence. No tenant or Spark execution credit added.
## Verification
- Project .venv: five-file DEV066 focused suite 53 passed on committed SHA. Ruff passed; py_compile passed; git diff --check passed; clean worktree. Initial system Python suite had 51 passed/1 failed because httpx absent; rerun in approved .venv passed.
- OWASP Top-10 self-review: test guard performs local evidence validation only; no request, secret, deserialization execution or new permission path. Unknown scope fails closed. Candidate still requires independent code review and QA readback; DEV066 remains In Progress.
