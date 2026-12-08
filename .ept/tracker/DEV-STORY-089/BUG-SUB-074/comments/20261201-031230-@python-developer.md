Subject: Reviewer correction: A09 fail closed
Created: 2026-12-01T03:12:30
Updated: 2026-12-01T03:12:30
---
## 2026-12-01 correction

- Tech Lead found an A09 bypass in draft flow 700e9690a1afd64fcc5d5d108eee8e1a0ef412d65be12272331a211342a5dab7: exact private authored equality returned before the pending link-count guard. The earlier A09 fail-closed claim was incorrect.
- New isolated v2 candidate .ept/tmp/rest089_bug073_074_candidate_v2 checks A09 first. Flow SHA-256 e8edf328b3f8e4be95456dd65116536fbc4d7c9b45a47057acae485bbd099d57; runner SHA-256 cb9f308870ebbb7a8d8c96df2a05b5f339ec699c5796af46b5d728f540a9cc2a; public prompt unchanged SHA-256 49a0077aa2e6dff96bbfa6bb7767a0f2fee9f2a401b9422fa0271de4e452d1ef.
- Regression: authored and observed A09 both reject. Eight other authored annex positives, six semantic positives, 18 annex negatives and all 294 rubric dimensions checked; preflight PASS. Awaiting independent rereview and A09 factual count check.
