Subject: Restored developer status and scorer root cause
Created: 2026-12-05T10:50:34
Updated: 2026-12-05T10:50:34
---
## Developer status and root cause

- QUESTION-242 Closed; `Blocks` link removed. Restored BUG-SUB-092 from Blocked to prior In Progress. No incoming blockers remain.
- Root cause: private A09 `success_checks` phrase `Verify each reader hash` demands digest output absent from frozen public task schema. Reader hashes 4,371 files internally and returns count. QUESTION-241 assigns full path/SHA comparison and G1 link checks to assessor, with reader traversal verified from bound code and trace. Count alone cannot prove equality.
- QA owns versioned expected A09 clause under TESTEXEC-083. Developer will implement scorer mechanics only after QA freezes clause/hash. Public packet, V17 observations and earlier scores remain immutable. Tech Lead reviews correction before QA rescore.
