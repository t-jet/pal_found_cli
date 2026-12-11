Subject: REST073 archived case-binding comparison on current candidate
Created: 2026-12-11T18:30:15
Updated: 2026-12-11T18:30:15
---
## Scoped binding comparison, 2026-12-11

Read public case_bindings in current maintainer/evidence/rest073/archive-index.json on clean skills 938780e. For each of 48 operation IDs, rehashed behavior, contract, example and every explicitly cited local path against its frozen TESTEXEC-067 byte digest. Result: 45 IDs have exact match on these listed paths. Three IDs each differ on one Core069 contract only: v2.audit.LogFile.content 80501933 to 4f211443, v2.filesystem.ResourceRole.add ecf70d90 to e2592cc5, and v2.filesystem.ResourceRole.remove cf1617fb to 0d23f0f. No domain-owned path differs.

This comparison covers archive-listed direct assets, not complete transitive model/error or shared navigation dependencies. QUESTION-233 still requires Architect and QA classification of all 32 originally affected IDs, 16 unchanged-ID continuity, and fresh final-candidate 48-operation reader checks. The three changed contracts need their own current-byte review under Core069 BUG-SUB-111 history. No archived PASS transferred or register status changed.
