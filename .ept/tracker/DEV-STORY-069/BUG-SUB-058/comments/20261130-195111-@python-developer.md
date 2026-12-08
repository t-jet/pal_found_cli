Subject: Scoped fix committed and verified
Created: 2026-11-30T19:51:11
Updated: 2026-11-30T19:51:11
---
## Implementation
Commit de85febe59ae88e41f64748c5b201eb2c0313e90, parent 06a1303d013015a9c714f144bb76870a0577c24f, in isolated .ept/tmp/bugsub058_compute. Changed four files: scripts/offline_rest_catalog.py ComputeSeconds renderer note; distributed ComputeSeconds model page; maintainer/rest-model-semantic-matrix.json current page/prose hashes and pending local-meaning status; maintainer/rest-model-register.json single symbol status unreviewed. SDK alias, license, six consumer operation IDs and all other reviewed pages remain unchanged. No QA fixture changed.
## Verification
Two complete seeded renders from SDK 1.101.0 source commit 168d51910570b6966afa2320333ab36f6a3f7ccf returned 425 operations and 3,251 symbols; all 5,420 tracked files matched across renders. Generated ComputeSeconds content matches committed page after Windows CRLF normalization. Committed page SHA-256 da4ccf0b9e310cf25cae21155fbc84af9e01bbc717637a7f20671f7a4d1ab23c matches matrix. Fifteen catalog tests passed; Ruff, py_compile and git diff --check passed. System pytest emitted existing RequestsDependencyWarning and pytest-asyncio loop-scope warning; no warning suppression.
## Security and review boundary
OWASP Top-10 self-review: this change alters a fixed prose string and review metadata only. No inputs, authentication, network call, logging, secrets, or dependency behavior changed. The prior independent semantic PASS was not carried to changed bytes. Independent Tech Lead review and QA source/consumer retest remain required before closure or release.
