Subject: 2026-12-04 reproduction and scoped fix plan
Created: 2026-12-04T16:22:20
Updated: 2026-12-04T16:22:20
---
## Reproduction
- Windows PowerShell, Python 3.11.9, SDK 1.101.0; TESTEXEC-083 20261204-155551-@tech-lead pins prompt, rubric and v6 answers. Current aggregate requires local_heading in private path-qualified candidates, while public prompt requests an exact reader heading. OP01 Purpose and parameter meaning is an H2 on its case contract page but fails the private candidate test. Aggregate reports 0/240 literal matches; 239/240 headings exist on their case pages. OP23 cites an absent heading.
## Plan
- Build isolated versioned scorer under .ept/tmp that binds the existing case manifest, public prompt, frozen answer inventory and staged page SHA-256. Accept a short exact H2 only on the case-specific contract page, require unambiguous title and page attribution, and preserve independent semantic PASS/FAIL/PENDING review. Never rewrite reader answers or QA manifests.
- Run positive and adverse controls for wrong page, absent heading, ambiguous title, path traversal and fabricated citation. Record candidate hashes and send for independent Tech Lead review; QA controls formal scoring.
