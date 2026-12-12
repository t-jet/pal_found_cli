Subject: Build pointers integrated with Widget candidate
Created: 2026-12-12T21:55:20
Updated: 2026-12-12T21:55:20
---
## Candidate
- Commit 17c7f1de0c4dd6da10de47015d2c8ef642895cc7, parent reviewed BUG-SUB-126 commit 8268c327b07f90c549602f81adefb06ce3e17ec7. Register SHA-256 7F26BD5BDC9A66B34DB5596BC84E97297AA67D2724295FF119A813EB36D83630.
- Only six Build current behavior_sha256 values changed from parent. Against common 98c8bc6 ancestor, exactly eight current pointer deltas: six Build, two Widget. All 425 row identities and other fields, historical nested evidence, examples, source/doc hashes, and global 60ff700e anchor preserved.
## Verification
- Eight current operation rows: 10 Git behavior/example assets hash-match HEAD. Stale 8268 Build and 98c Widget pointers each rejected by unchanged asset verifier.
- Focused guard suite: 59 passed. CRLF-aware git diff --check passed; one-file six-line-pair diff.
- OWASP review: data-only digest pointers; no executable, network, access-control or secret changes.
- Request independent Tech Lead and QA readback of exact commit. Scoped pointer fix only; no formal acceptance or G7 credit.
