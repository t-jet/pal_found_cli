Subject: 2026-12-04 isolated parser candidate and controls
Created: 2026-12-04T17:52:24
Updated: 2026-12-04T17:52:24
---
## Candidate
Isolated `.ept/tmp/rest089_bug095_citation_v3/heading_scorer_v3.py` SHA-256 `8bccc770094b7f5c4778740d9adc091295efe87dbd1cd4d4ac42819fa10c5978`. It adds anchored spaced em-dash H2 syntax, retains colon/comma, rejects duplicate `.md`, malformed labels, unsafe paths and symlinked path components, and preserves pending-only structural verdicts. Reviewed v2 file and frozen reader/submissions were not edited.

## Verification
`python -m pytest .ept/tmp/rest089_bug095_citation_v3/test_heading_scorer_v3.py -q --basetemp .ept/tmp/rest089_bug095_citation_v3/pytest_tmp`: exit 0, 17 passed; external dependency warnings from requests and pytest-asyncio remain visible. Exact v8 replay report `.ept/tmp/rest089_bug095_citation_v3/v8_static_replay.json` SHA-256 `8421f637dc37ece2426543044238d08f4fdead6e549d9d71b59ba0ac3ca7e6c1`: 40 native cases, 9 annex, 41 native dimensions PENDING_REVIEW, 199 structural FAIL, 54 annex compile, all 294 semantic PENDING, formal_acceptance=false. Remaining grammar needs QUESTION-231 ruling before further parser change or QA handoff.
