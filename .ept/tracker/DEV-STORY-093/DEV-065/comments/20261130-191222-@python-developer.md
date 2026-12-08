Subject: Correct fake-PASS staged fixture bypass
Created: 2026-11-30T19:12:22
Updated: 2026-11-30T19:12:22
---
## Tech Lead finding 20261130-190741
- Commit 2a52fed, parent 3774491, in clean isolated .ept/tmp/dev065_followup. Modified only tests/fixtures/offline/rest-acceptance/runner.py and tests/test_offline_rest_acceptance_guards.py. QA-owned JSON, distributed pages and formal reports unchanged.
- Runner reads one declared main entrypoint call and literal arguments, loads staged script without running its main branch, then directly invokes the resolved callable under socket/HTTP/child-dispatch denial. A printed fake PASS cannot replace actual verifier execution. Nonliteral or missing entrypoint declarations fail. Per-example sys.path restoration remains.
## Verification
- Exact unreachable verify() plus fake PASS and caught verifier failure plus fake PASS now raise the verifier error. All 421 distinct registered scripts passed for 425 operations. Pinned SDK 1.101.0 and PyArrow 23.0.0: 63 focused tests passed, 1 formal candidate test deselected pending QA. Ruff, py_compile, diff check passed. Existing dependency/pytest-asyncio warnings observed, not suppressed.
- OWASP review: ast.literal_eval accepts only literal arguments; no eval, shell dispatch, network allowance or credential path added. In-process denial remains a fixture boundary, not an OS sandbox. DEV-065 stays In Progress pending formal QA and Q205.
