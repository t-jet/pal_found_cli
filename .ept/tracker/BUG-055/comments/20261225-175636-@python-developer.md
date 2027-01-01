Subject: Missing-prior CLI end-to-end correction
Created: 2026-12-25T17:56:36
Updated: 2026-12-25T17:56:36
---
## Successor candidate
- Exact b32483a successor 1494a5d85af8179dd163cc335319e9444eb8af19 in .ept/tmp/bug055_missing_prior. No live DEV-STORY-099 or QUESTION-256 mutation.
- Recovery writer now counts every prior_status line before insertion and rejects a duplicate empty plus populated field.
- Real isolated CLI subprocess test covers populated, absent and empty prior variants. Missing-prior variants create fixed historical evidence comments, reject a second active blocker, run recover-stage --missing-prior, read back Blocked with pending Deployment, check ATTEMPT audit, reject repeat, resolve/close QUESTION-256 through normal CLI and read back Deployment. Unit fault controls show failed replace leaves original plus ATTEMPT and lost response leaves pending Deployment with retry rejected.
- Tests: recovery module 35 passed; full tracker suite 479 passed; Ruff and CRLF-aware diff-check PASS. Existing dependency/pytest warnings remain. Prior Tech Lead scoped approval of b324 remains historical; independent QA, Architect and Tech Lead rereview needed on successor before publication/use.
