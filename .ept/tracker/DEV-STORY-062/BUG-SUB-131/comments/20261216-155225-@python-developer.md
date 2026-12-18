Subject: T05 guide and metadata correction ready for independent review
Created: 2026-12-16T15:52:25
Updated: 2026-12-16T15:52:25
---
## Exact candidate
`c0e592f204da57eb64b0e49ce8f6343403338996` on isolated `.ept/tmp/b131t`, descendant of reviewed guide-only `b227e222` and base `becf1e0e`. Three changed paths only: testing.md, `maintainer/development-author-source-evidence.json`, `maintainer/offline-knowledge-audit.json`. Testing guide remains SHA-256 `5c6b7296ddc53674229eb68065ff204a3b38166624433a0130710629b1b942b3`, 120 lines. Author T05 row points to new exact hash/URL and scoped QA/TL comments. Audit T05 page row points to exact guide review; existing three URL rows moved to lines 117–119 and new approved source URL row added at line 120. Other audit rows and historical reader manifests unchanged.

## Checks and boundaries
`python -B examples/pipelines/fixture_run.py` PASS. `python -B -m pytest -q tests/test_development_author_evidence.py tests/test_offline_topic_acceptance.py`: 9 passed. `D:/app/Python/python.exe -B -m pytest -q tests/test_offline_topic_acceptance_guards.py`: 17 passed, with preexisting RequestsDependencyWarning and pytest-asyncio config warning; default Python lacked httpx for that suite. `git -c core.whitespace=cr-at-eol diff --check` PASS; worktree clean. Documentation-only OWASP review: no executable code, credentials, private oracle or network path added.

Request independent Tech Lead metadata/source scope review and QA exact candidate readback. QA-owned expected.json remains old and needs separate versioned review. T05.procedure.C05, tenant build and full release stay PENDING. No push.
