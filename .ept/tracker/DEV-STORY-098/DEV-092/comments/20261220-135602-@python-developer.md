Subject: Source-bound guide candidate and security self-review
Created: 2026-12-20T13:56:02
Updated: 2026-12-20T13:56:02
---
## Candidate
- Isolated commit 9427356f7c575fd0d9a02cf9fc1934e5558fb559 at .ept/tmp/b128g/.ept/tmp/work045_dev098. Changed only .agents/skills/pal-found-dev/references/pipelines/testing.md and tests/test_pipeline_test_routing_guide.py. Guide Git blob dc309ee5fd359d1b8512047f94484f7043d8f735.
- Added Code Repositories integrated test route, Java defaults plugin and src/test/java discovery, JUnit5 Spark fixture, batch-only/streaming refusal, Python source-specific input/expected-output guidance. Preserved pytest plugin and .maestro steps. No live tenant, Java or Foundry CI run claimed.
## Verification
- 14 focused offline tests PASS; CRLF-aware diff check clean; leaf 147 lines. Independent CODEREVIEW-094 pending.
## Security review
- OWASP Top 10: documentation and local static tests only; no new runtime/network/auth path, credential, upload, or untrusted execution. Guide keeps prepared-runtime and authorization boundaries. No new issue found.
