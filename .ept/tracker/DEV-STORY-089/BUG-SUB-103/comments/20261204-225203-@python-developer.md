Subject: v15 bound controls align with public A01-A06 schema
Created: 2026-12-04T22:52:03
Updated: 2026-12-04T22:52:03
---
## 2026-12-04 20:51 UTC: A01-A06 bound-control correction

- Tech Lead `20261204-224858-@tech-lead` found v15 flow still bound stale v14 nested-value controls. Replaced only `.ept/tmp/rest089_host_v15_collect/adversarial_controls.py`; A01-A06 positives now use frozen v14 observations and reject missing published top-level keys and wrong section types. Altered nested meaning is accepted by the technical shape comparator and remains PENDING under semantic merge. Runner remains at Architect-approved SHA-256 `a1caaa19ec3a8386f06783eaee9153ca1b61a283a828df26a0d34c56f6e2254e`.
- Bound adverse script exit 0: 17 positives and 96 adverse controls. Separate `check_rest089_v15.py` exit 0: revision7 pre-import PASS, 90 bound submissions and 89 adverse controls. Flow SHA-256 `7130cd4652bc4543b2a3c44da6379b4b4f842e1801ae464d161d2ca0a6e7d289`; gate SHA-256 unchanged `f0aaba5f88d8fa16525e03c12ff8bcccd7a22c152c793aa3cf1556401133be5c`. No v15 guarded collect/runtime/output. Independent Tech Lead rereview and QA 557-probe retest pending; keep In Progress.
