Subject: Reproduction and fix plan
Created: 2026-12-16T11:12:09
Updated: 2026-12-16T11:12:09
---
### Reproduction and root cause
At skills commit ab459c8459367b802c53bcf6ef4eebc5307fda57, both Widget V2 source links end before the fields used by adjacent guide claims. Transient GET of pinned raw sources returned HTTP 200; SHA-256 values match QA: 293d5870... (3,038 bytes) and 9cf5fcb8... (4,576 bytes). First source lines 76-80 select and return only read/requiredRead. Second lines 150-162 define optional write and CNF string[][] constraints. Guide text is sound; fragment ranges are the defect. No raw source retained.
### Plan
In isolated ab459c8 worktree, extend only first source fragment through L80 and second through L162. Rehash guide and both current operation behavior bindings in authoring register; leave QA audit ledger and historical evidence untouched. Run focused fixture/register checks and diff review. Hand exact commit and hashes to independent Tech Lead source review and QA audit recheck before acceptance.
