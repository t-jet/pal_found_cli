Subject: v15 bound adverse-control correction for independent rereview
Created: 2026-12-04T22:51:44
Updated: 2026-12-04T22:51:44
---
## 2026-12-04 20:51 UTC: v15 nonexecuting control correction

- Tech Lead HOLD `20261204-224858-@tech-lead` reproduced stale bound `adversarial_controls.py` failure. Replaced that v15-only script with controls against published A01-A06 top-level schema, A07 host denials, A08 source binding, A09 definition paths, and retained OP24 Arrow checks. Historical v14 and frozen reader bytes remain untouched.
- Revised flow `.ept/tmp/rest089_host_v15_collect/flow_manifest.json` SHA-256 `7130cd4652bc4543b2a3c44da6379b4b4f842e1801ae464d161d2ca0a6e7d289`; all 18 bound file hashes match. Bound `adversarial_controls.py` SHA-256 `d67ba857e9204ff3d53f8a134fb57ff906e5cd2c2008ebe758146f01079722ab`. Gate SHA-256 remains `f0aaba5f88d8fa16525e03c12ff8bcccd7a22c152c793aa3cf1556401133be5c`. Separate `check_rest089_v15.py` SHA-256 `f5233239cf907ec65fefcc3eb81ddf72f979b3b406de7aa87948894548047585`. Runner unchanged from Architect scoped PASS.
- `python -B .ept/tmp/rest089_host_v15_collect/check_rest089_v15.py` exit 0: revision7 pre-import PASS, 90 bound submissions, eight frozen annex positives, 89 adverse controls including 43 wrong-category A09 paths, omitted leaf, duplicate leaf, escaped path, and reader_hashes 4370.
- `python -B .ept/tmp/rest089_host_v15_collect/adversarial_controls.py` exit 0: 17 technical positives, 96 adverse controls, 43 wrong-category paths, 294 rubric dimensions retained. Altered nested meaning passes technical shape only; semantic review remains PENDING.
- V15 runtime and `qa_observations_v15.json` absent. V14 observation manifest SHA-256 remains `9be9adbd5ee29abc6ae185c5987eb5f040017aeccc1be3709e1b07317aa6df45` with 550/557 historical technical result. Request independent Tech Lead rereview before QA guarded rerun; formal acceptance false and TESTEXEC-083 stays In Progress.
