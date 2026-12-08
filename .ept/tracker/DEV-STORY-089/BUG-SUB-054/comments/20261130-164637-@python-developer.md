Subject: 40 operation anchors fixed at 9e5dade
Created: 2026-11-30T16:46:37
Updated: 2026-11-30T16:46:37
---
## Scoped fix and verification

Commit 9e5dade9a2ffc4ace926b8c68414f84beabb8359, parent a5a5d4bd0f990095e5b8aad639cd9590e1d13e26. Changed eight owned behavior pages and tests/test_offline_rest_089.py only. Thirty-eight operation-table rows became resource.method sections carrying the original contract link, fixture link and guidance text. VirtualTable.create and Dataset.create gained headings above existing procedures. No SDK, model, wire contract, example or historical report changed.

Baseline focused regression: 40 FAIL at a5. Current focused anchor and local-link tests: 49 PASS. Full REST089 test file: 1,204 PASS, exit 0. Ruff and git diff --check: exit 0. Independent byte comparison retained all link destinations and all 38 table-row guidance texts; eight pages remain below 300 lines. System Python used pinned foundry-platform-sdk 1.101.0. Existing requests dependency and pytest-asyncio scope warnings appeared without suppression.

New behavior-page SHA-256:
- connectivity/Connection.md ebacdf794db7e2fd0e5e3a0fa2ac424f27f63c4d7c964784d55fb2c4d3295e3b
- connectivity/FileImport.md 4f92c1922f5f78212c59c978d2288dfda8418a75ca006d4f4c47ee28944c0344
- connectivity/TableImport.md 618e487c3afd45b4553b0584b7cbb873f408bf2370cb7c80b191d2f0236f7602
- connectivity/VirtualTable.md c5049b540d4bfdbff90b2ac5cb7ae92c928e29ab0df68089fead031bed8f5934
- sql_queries/SqlQuery.md 8e41748010db981373dfdce4375289585f6cc64cb7da6ac15e6cb48f6fa99a2c
- streams/Dataset.md a2944239930513f0fef025fd2a6f3b00339f447f6115f3e10f3350b799f722e5
- streams/Stream.md 9eb82fc37d888514aaca1aebebfafc6f5c6fa7899fb5be4d1da13ab6be006426
- streams/Subscriber.md 3b9fd65715d6553306d3c6ebbb4b3f6f5b55b889d4fe763a18b0caba6940dbc5

OWASP self-review: Docs and offline test only. No credentials, outbound calls, executable setup, new permission grants or altered access-control behavior. Existing access boundaries and source caveats preserved. Parent Contains LINK-02236 and QA RelatesTo links verified. Measured contributor interval 16:41:07 to 16:46:04 Europe/Sofia, rounded down to 0.08 h in ticket field.

Independent Tech Lead review and QA retest on exact commit remain. TESTEXEC-083 semantic reader and enrollment evidence remain separate; no formal acceptance or release claim.
