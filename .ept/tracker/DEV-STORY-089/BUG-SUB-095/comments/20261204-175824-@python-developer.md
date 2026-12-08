Subject: 2026-12-04 v4 fix, regression, security review and handoff
Created: 2026-12-04T17:58:24
Updated: 2026-12-04T17:58:24
---
## Fix and provenance
QUESTION-231 Closed after Tech Lead ruling 20261204-175406. Scorer v4 `.ept/tmp/rest089_bug095_citation_v4/heading_scorer_v4.py` SHA-256 `9cc36ef771555bd87a18013d1ff90ba6871b476c33cdb2f5aa94201129e0f35a` accepts the frozen public em-dash page citation with unlabeled prose or a different exact H2 on the same bound case page. It verifies unique local_heading separately and keeps colon/comma forms. Explicit comma/Markdown H2 labels must exist uniquely. Ambiguous colon-bearing prose remains for semantic review. Canonical path, manifest hash, case-page equality, symlink and duplicate-token checks fail closed. Reviewed v2 SHA-256 `c35f0efe1fe898125b8c18cddf3d78b8fcb0a676db25afaf2a3d8c89d165f5cd` and v8 metadata SHA-256 `aed3165cfaa3543258968670aad7879c5325597ab273c033ed0e6e34740feca5` are unchanged.

## Regression evidence
Controls `.ept/tmp/rest089_bug095_citation_v4/test_heading_scorer_v4.py` SHA-256 `ea191316c3f5731372588d57d859d0a695e686754b84d0256aa51d08b5224b87`: pytest exit 0, 20 passed. Positive OP01 and colon/comma forms; adverse wrong page, unbound page, absent H2, changed hash, malformed delimiter, duplicate `.md`, traversal, absolute/backslash path and parent symlink. `py_compile` exit 0; Ruff exit 0; mypy exit 0 on scorer/replay. Existing requests and pytest-asyncio environment warnings were visible, not suppressed. Exact v8 replay `.ept/tmp/rest089_bug095_citation_v4/v8_static_replay.json` SHA-256 `cd0a11e21e9dd7bb15a60e7082e4df53830c19928a1d5ddf5b7b551ceffdd5e5`: 40 native cases, all 240 structural PENDING_REVIEW, zero structural FAIL; 9 annex cases, 54 code compiles; all 294 semantic PENDING; formal_acceptance=false. Replay script SHA-256 `adf74054dd8d99d52ad21578222afef3457792e01e3c4c8ebe9626e36fb9ca47`.

## OWASP self-review and limits
No network calls, credentials, subprocess dispatch or writes on scorer import; path traversal and symlink escape are rejected before file read; frozen SHA-256 guards prevent changed case-page bytes from scoring. No parser value can award semantic PASS without a separate independent review object. This is structural evidence only; QA and independent Tech Lead review remain required. No tenant effect or 40-operation acceptance claimed.

## Time and handoff
Measured active intervals 17:48–17:52 and 17:55–17:58 Europe/Sofia, rounded total 0.11 h in ticket field; unknown prior effort excluded. Parent DEV-STORY-089 Contains and TESTEXEC-083 RelatesTo links remain. Developer fix ready for independent Tech Lead parser review and QA v8 structural retest.
