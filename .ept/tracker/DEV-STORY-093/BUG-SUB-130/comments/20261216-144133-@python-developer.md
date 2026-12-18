Subject: Candidate fix b8a41d6 and verification
Created: 2026-12-16T14:41:33
Updated: 2026-12-16T14:41:33
---
## Candidate fix

Commit b8a41d6 on 01eef3d changes only tests/fixtures/offline/rest-acceptance/formal_domains.py and tests/test_feature015_multi_packet.py. Verifier now passes each row's approved case ID, uses case-ID set for packet membership, and checks shared-file membership by case ID. Operation ID remains bound by changes and row/receipt fields. Original packet and approvals unchanged.

## Checks

- Focused real GroupMember F071-09/F071-11 two-row verifier: PASS.
- Multi-packet controls: 19 PASS, including integrated wrong-case-ID rejection.
- Release/REST guard focused suite before new test: 136 PASS under workspace .venv.
- CRLF-aware git diff --check: PASS.
- System Python could not collect REST guard tests because httpx missing; workspace .venv completed suite.

Independent Tech Lead code review and detached QA replay pending. Full 14-ID manifest and G7 remain pending.
