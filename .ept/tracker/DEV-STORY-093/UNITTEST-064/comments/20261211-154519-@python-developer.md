Subject: Dec 11 formal guard rerun
Created: 2026-12-11T15:45:19
Updated: 2026-12-11T15:45:19
---
# Dec 11 formal guard rerun

- At c534504 with pinned SDK 1.101.0, focused formal and supplement tests: 26 passed, 32 deselected in 19.09 seconds. The tests use isolated synthetic Git repositories and do not call live services.
- Direct verifier against 06c7a7da5ee857960d67e7873f21f080080637d7 exits 1 after validating 261 historical IDs, 6,316 PASS rows and 337 current assets. Exact failure is missing reviewed supplements for 14 BUG-SUB-112 contract bytes.
- This is expected rejection, not a test failure to suppress. Current guards cover exact supplement inventory, role separation, candidate/content ancestry and tampered observations. UNITTEST-064 remains In Progress until complete 425-operation evidence and project coverage threshold can be assessed.
