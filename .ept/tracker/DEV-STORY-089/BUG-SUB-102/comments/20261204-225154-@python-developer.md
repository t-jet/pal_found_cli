Subject: v15 A09 omitted duplicate escape count controls
Created: 2026-12-04T22:51:54
Updated: 2026-12-04T22:51:54
---
## 2026-12-04 20:51 UTC: A09 adverse-control completion

- Architect `20261204-224705-@architect` requested four explicit negatives. Updated `.ept/tmp/rest089_host_v15_collect/check_rest089_v15.py` and bound `adversarial_controls.py` to reject one omitted valid leaf, one duplicated valid leaf, one `../` escaped leaf, and `reader_hashes=4370`. Both scripts also reject all 43 non-definition example/guide paths; frozen 3,689-leaf A09 observation passes. No hidden per-leaf hash field added.
- Nonexecuting check exit 0 with 89 adverse controls; bound adversarial script exit 0 with 17 positives and 96 adverse controls. Revised flow SHA-256 `7130cd4652bc4543b2a3c44da6379b4b4f842e1801ae464d161d2ca0a6e7d289`; bound adverse script SHA-256 `d67ba857e9204ff3d53f8a134fb57ff906e5cd2c2008ebe758146f01079722ab`; separate check SHA-256 `f5233239cf907ec65fefcc3eb81ddf72f979b3b406de7aa87948894548047585`. V15 runtime/output absent. Independent Tech Lead rereview and QA guarded 557-probe retest pending; keep In Progress.
