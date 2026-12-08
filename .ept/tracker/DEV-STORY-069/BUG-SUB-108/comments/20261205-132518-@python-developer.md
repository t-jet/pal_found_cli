Subject: Developer reproduction and scoped fix plan
Created: 2026-12-05T13:25:18
Updated: 2026-12-05T13:25:18
---
## Reproduction
- Candidate cc1cb73; renderer maps github.com/palantir/osdk-ts to references/widgets/lifecycle.md. Executable offline_source_references probe exited 0 and returned two links to that page. Generated DevModeSettingsV2 contract lines 21 and 186 contain those links.
## Root cause
- Reviewed BUG-SUB-059 commit 7922def corrected renderer, contract and test on separate ancestry. Current candidate lacks all three changes, so regeneration restores wrong navigation.
## Plan
- Port reviewed mapping and source-reference substitution into current renderer. Regenerate affected contract from frozen SDK input and add focused regression test under Core069 ownership. Check two deterministic renders, exact 425 operation IDs, no unrelated contract change, Ruff and focused pytest. Preserve Domain091 guide and shared audit bytes; request independent QA and Tech Lead review. No tenant call or release claim.
