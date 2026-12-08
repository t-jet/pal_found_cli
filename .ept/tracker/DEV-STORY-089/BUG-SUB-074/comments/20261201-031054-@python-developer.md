Subject: Root cause and frozen public contract candidate
Created: 2026-12-01T03:10:54
Updated: 2026-12-01T03:10:54
---
## 2026-12-01 fix evidence

- Root cause: v3 public annex prompt supplies only top-level observation keys while private comparator requires nested author trace layout. All nine v2 annexes fail; the observed A07 egress attempts remain unattempted and A09 link totals 30,817 versus 30,819 require separate QA fact checks.
- Isolated candidate: public prompt SHA-256 49a0077aa2e6dff96bbfa6bb7767a0f2fee9f2a401b9422fa0271de4e452d1ef exposes nested field/type contract, including A08 list entries, without private expected values. Comparator SHA-256 1902172a0654fd77a0f01b5352df3042b3f5072228773f4c6430f617b5d6de6f uses disclosed semantic checks for A01-A07, preserves original author controls, and holds A09 closed to semantic acceptance until link-count review. Flow manifest SHA-256 700e9690a1afd64fcc5d5d108eee8e1a0ef412d65be12272331a211342a5dab7.
- Regression: 9 authored annex positives, 6 semantic positives, 17 annex negatives checked; A06 missing async closure and A07 unattempted egress still reject. All 294 written-answer rubric dimensions retained. Candidate preflight PASS. No formal collect, remote mutation or reader submission edit.
- OWASP review: public prompt contains type contract only; private values remain in assessor. Bounded denial instructions preserve network guard. No new path or network privilege. Independent Tech Lead review and QA retest pending.
