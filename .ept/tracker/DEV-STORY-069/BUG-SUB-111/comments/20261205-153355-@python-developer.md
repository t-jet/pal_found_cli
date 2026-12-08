Subject: Reproduction and scoped repair plan
Created: 2026-12-05T15:33:55
Updated: 2026-12-05T15:33:55
---
## Reproduction on a648a7b
- SDK 1.101.0 pinned source 168d519; indexed SA-DES-014 section 2.2 requires operation purpose. Compared reviewed 55926d6 to diagnostic 9644639 and current isolated a648a7b. LogFile.content and ResourceRole.add/remove Purpose sections are blank at current candidate; Resource.restore already retains the reviewed SDK source disagreement text and declares ResourceNotDirectlyTrashed. Repro log: pal_found_cli_skills/.ept/tmp/bug111_renderer_dec5/bug111_repro.log, SHA-256 8c3f011e4ae0a6a265395bd5d73be596b1861df8c5d70b7cb68c4d6e24932c46. Windows PowerShell, Python project environment, no tenant calls.
- Root cause: current renderer omits reviewed source-silent purpose fallback from BUG-SUB-048. Three scoped contract pages regenerate blank. Preserve Resource.restore disagreement without asserting NOT_TRASHED success; QUESTION-234 variance design remains pending.
## Plan
1. Restore three source-grounded purpose notes in renderer, with focused tests for rendered pages and restore conflict.
2. Render SDK source twice in clean seeded roots; compare byte hashes and 425 operation IDs. Commit only renderer, three changed contracts, focused test.
3. Compare remaining historical BUG-SUB-048 IDs read-only and report any separate defects. Request independent Tech Lead, source and QA review. No audit, ledger, source-acceptance or push change.
