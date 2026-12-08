Subject: 2026-12-04 v5 correction and independent rereview handoff
Created: 2026-12-04T18:04:14
Updated: 2026-12-04T18:04:14
---
## Correction
Tech Lead v4 HOLD at 20261204-180110 reproduced `.md: ## Wrong H2: quote` passing direct extraction. Isolated v5 scorer `.ept/tmp/rest089_bug095_citation_v5/heading_scorer_v5.py` SHA-256 `8cc0adebdf00a20fde5a63eadc50dc88b3fdb89f2753d87804a5affbb61f32b7` detects explicit Markdown H2 labels in colon, comma and em-dash forms and validates each as one exact H2 on the bound case page. Direct path extraction without bound page text now rejects page citations, so the reviewer reproducer cannot bypass H2 validation. QA callers should pass the bound page text or call validate_dimension. Unlabeled same-page prose and cross-H2 evidence remain structurally PENDING, with independent semantic support required.

## Verification
Controls `.ept/tmp/rest089_bug095_citation_v5/test_heading_scorer_v5.py` SHA-256 `925449ffa689b1ff7e901934ec7b60f24c2a20ff979b4da35d7f006d6ea82fb2`: pytest exit 0, 22 passed, including direct and full-validation negatives for the exact reviewer colon claim, plus wrong-page, unbound, traversal, absolute, backslash, malformed, duplicate `.md`, symlink and hash-change controls. Ruff and mypy exit 0. Frozen v8 replay script SHA-256 `f3aea6fa626ea333a85c4daa7ef2d8d4ad0fe984b4e8bd033d3ce0065f4daaf5`; report `.ept/tmp/rest089_bug095_citation_v5/v8_static_replay_final.json` SHA-256 `875336b903f031e1cd74c11e761f74f0a954566a75b6a5b7f04b52aea45b76d8`: 40 native cases, all 240 structural PENDING_REVIEW and zero structural FAIL; 9 annex cases, 54 compile; 294 semantic PENDING; formal_acceptance=false. Public prompt and v8 metadata hashes remain `83ebc743e79e015c61391f145922e83e7859f2a1ff95b3779e982ebe94e47ad2` and `aed3165cfaa3543258968670aad7879c5325597ab273c033ed0e6e34740feca5`. Prior v2–v4 and reports preserved.

## Security and time
OWASP self-review: canonical path, case-page equality, symlink, SHA-256 and duplicate-token guards remain active; no credentials, network dispatch or write side effects on scorer import; no automatic semantic PASS. Added measured 18:01–18:04 Europe/Sofia correction interval, 0.04 h; ticket cumulative time is 0.15 h. Independent Tech Lead rereview and QA retest remain required; no formal or tenant acceptance.
