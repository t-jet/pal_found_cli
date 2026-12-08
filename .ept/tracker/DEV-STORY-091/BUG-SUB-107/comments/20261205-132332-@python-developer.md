Subject: Architect source review correction
Created: 2026-12-05T13:23:32
Updated: 2026-12-05T13:23:32
---
## Scoped guide correction
Architect provisional review found two missing source shapes and one wrong key claim. Commit `270358f` follows `cff3c64`, guide only. The Vite dev builder keys widgets by widget config `id`; other producers require target verification. Manifest `objectTypeRids` has `[] | [string]` shape. Optional `read`, `requiredRead` and `write` authorization constraints have `string[][]` marking CNF shape. Guide SHA-256 `9ac543bc0a6e2f3bd8e6f39b211cae34c4088fd9115bae6178b9cb8a5951b539`, 85 lines. Pinned official sources and transient raw-byte hashes remain in prior comment `20261205-131940-@python-developer`; no raw response retained. `pytest tests/test_offline_rest_091.py -q`: 930 passed. `git diff --check`: passed. No generated contract, audit or example edits. Independent Architect/Tech Lead rereview and QA reader pending; formal source PASS awaits Q227 design approval. BUG057/059 reviewed Core069 fix `7922def` must be ported separately to current candidate.
