Subject: 2026-12-12 candidate-bound claim harness
Created: 2026-12-12T18:20:46
Updated: 2026-12-12T18:20:46
---
## Scoped implementation
- Candidate: isolated `.ept/tmp/feature015_a10_a11_current_audit`, base `6ef87bb6eeb48f81163da648f70b320e3e6887d0`; owned commit `ea4fcad`.
- Modified only `tests/test_offline_topic_acceptance.py` SHA-256 `94d5384ce8a7dac10132099ca8dcc3f8c3ddaad9cc470080967b3858b1823c0f` and `tests/test_offline_topic_acceptance_guards.py` SHA-256 `dcf21e77d81e42cc1c4e54874f603a6a6d6d2b73df3e826c23366d07a5d5f847`. No files created or deleted; no distributed skill or document edits.
- Added fail-closed checks for exact 48 topic-dimension source records, >=248 unique claim IDs with declared count, candidate ancestry, every record/claim local page anchor and SHA-256, and T24/T30 stale hash controls. Existing 37-topic, 20-skill and 351 CLI gates retained. QA owns adopted `expected.json` SHA-256 `fa8deb12e3bc2515cd9fbcdfd1d91f3c61067e15ee2b5ae300784a711a8d9055`; DEV did not edit it.
- Verification: focused 45 passed in 91.92s, `py_compile` exit 0, scoped `git diff --check` exit 0. Full diff whitespace check reports preserved CRLF in QA JSON; no DEV file warning. Public transport is denied by existing fixture guard.
- Source and reader verdicts remain PENDING. TESTCASE-065 approval and G2/G5/G7 are outside this result. Request independent CODEREVIEW-066 on exact owned commit after QA fixture commit and review gate.
