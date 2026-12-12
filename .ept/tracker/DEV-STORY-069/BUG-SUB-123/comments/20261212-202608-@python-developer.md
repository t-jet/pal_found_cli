Subject: Six-pointer candidate and verifier dependency
Created: 2026-12-12T20:26:08
Updated: 2026-12-12T20:26:08
---
## Candidate
- Isolated skills commit 320eb61fcbd897ca3be3e33490082911b3c2a039, parent 98c8bc6289009b0353753af6f8a8ebe33f36765c; maintainer/rest-domain-authoring-register.json SHA-256 91332e4a9df373d6e9b6d2e36ad895d96c4fbb33e8d5b48a0ae943cf40919112.
- Diff changes exactly behavior_sha256 for Build.cancel, create, get, get_batch, jobs and search to current Build.md SHA-256 9857d2e15003fa3fed512b64a382ad9b5c3fc265eb2de466500ad441e916fcd4. All 419 other rows and other fields, including candidate_sha, match parent. CRLF preserved; diff --check passes.
## Verification and remaining dependency
- Workspace .venv: tests/test_offline_rest_acceptance_guards.py, 59 passed. Exact six-field JSON comparison and current guide hash check passed.
- Full v1 formal adapter at candidate exits 1 in REST075: v2.orchestration.Build.cancel: changed case behavior. It compares frozen historical case asset hash ad26f97 with current ledger pointer 9857d2. Historical case evidence remains unchanged. DEV-065 verifier owner is assessing historical provenance versus current candidate asset separation under reviewed SA v2. This candidate is ready for scoped source/code review, but BUG-SUB-123 remains In Progress until targeted adapter and QA readback pass.
- OWASP review: data-only digest update; no executable, authentication, network, secret, parser or access-control behavior changed. No historical acceptance or G7 credit.
