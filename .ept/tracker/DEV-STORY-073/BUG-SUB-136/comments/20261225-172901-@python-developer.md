Subject: Test-only candidate preserves accepted upload bytes
Created: 2026-12-25T17:29:01
Updated: 2026-12-25T17:29:01
---
## Alternative candidate
- Exact a1ba9514 descendant d5712c6408852226ab24975cd897b26196fa82da in .ept/tmp/bug136_zip_semantic changes only tests/test_offline_rest_073.py. Accepted Version.upload.py Git blob remains 0f0e9cfa21ffa7f28cddeb736a4c298dbf002cc6, identical to a1ba. Earlier two-file candidate 12d0b04 remains historical and is superseded for review.
- Test loader caches only Version.upload example so source_contract, inputs and exercise share one synthetic ZIP body. check_wire still requires exact request.content == source body; existing ZIP content, named-error, ordinary/raw/async and denial checks remain. New regression patches localtime across two-second boundary, exercises actual upload wire, and reads exact index.html. Cache reset after test.
## Verification
- Focused upload and named-error selection: 864 passed, 1003 deselected, exit 0. Full REST073 module: 1867 passed, exit 0. Ruff changed test: PASS. CRLF-aware diff-check: PASS. Existing dependency/pytest warnings remain. No production guide, ledger, index, parent pin or remote change. Independent Tech Lead and QA review pending.
