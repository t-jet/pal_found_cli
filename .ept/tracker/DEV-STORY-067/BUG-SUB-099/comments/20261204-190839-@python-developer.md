Subject: Developer reproduction and scoped fix plan
Created: 2026-12-04T19:08:39
Updated: 2026-12-04T19:08:39
---
### 2026-12-04 reproduction and plan
- Exact current candidate 0004281 has no tracked examples/branching files. QA tracked-only packet f5cf68b6c56f818f76c82cea318e65b8a561fa2f57d2acb3b7661053b132711e fails preflight before reader launch; report 3ef52d3dc157f18960c665495fdd3754b576f364be5ccd0d7122230230b64bc5 records missing verify_fixture.py. Historical 55926d6 has three asset files plus tests; current main never received that branch commit.
- Approved SA-DES-014 content architecture 1.3, DEV-072 and UNITTEST-072 require synthetic conflicting branch/access decisions, including unsafe fallback and missing grants. Historical assess.py and four scenario records implement that bounded contract. Current reference guidance keeps branch/access meanings but removed local example links; restoring asset bytes alone fixes required preflight without changing separately accepted guide/audit rows.
- Restore three exact historical asset bytes as descendant of 0004281; add focused regression for all four expected decisions, adverse branch/access controls and no-network execution. Recheck guide SHA and audit unchanged, run fixture and focused tests, freeze hashes and seek independent Tech Lead review. QA then restages exact tracked candidate and reruns preflight before fresh reader. No QA output or tenant mutation.
