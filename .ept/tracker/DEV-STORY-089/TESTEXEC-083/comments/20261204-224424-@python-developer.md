Subject: REST089 v15 comparator candidate for independent review
Created: 2026-12-04T22:44:24
Updated: 2026-12-04T22:44:24
---
## 2026-12-04 20:44 UTC: isolated v15 candidate

- Candidate: `.ept/tmp/rest089_host_v15_collect/`; flow SHA-256 `6b684cf5ec27d333a36e7f7c9816c8163dd328c729827cd68c6eca81c0ee1116`; gate SHA-256 `f0aaba5f88d8fa16525e03c12ff8bcccd7a22c152c793aa3cf1556401133be5c`. Reader metadata remains frozen v14 SHA-256 `bad266712fb4b3dc4a903b10550d9805a08eb5d4d02050e5db41c177ac82927b`; original stage and all 90 submissions remain bound.
- Comparator change: A01-A06 enforce published top-level keys and object sections only. A09 compares exact 3,689 definition leaves from bound `references/rest/contracts/` (438) and `references/rest/models/` (3,251), excluding 31 Python examples and 12 guides. A07 guard and A08 source binding remain. Technical PASS does not score lifecycle meaning; absent independent semantics remain PENDING.
- Nonexecuting check: `python -B .ept/tmp/rest089_host_v15_collect/check_rest089_v15.py`, exit 0. Revision7 pre-import verification PASS, 90 submission files bound, eight frozen positive observations (A01-A07/A09), 85 rejection controls including missing keys, wrong section types, forged identity/guard, and all 43 invalid A09 paths. No v15 runtime directory or observation output.
- Historical v14 report SHA-256 `9be9adbd5ee29abc6ae185c5987eb5f040017aeccc1be3709e1b07317aa6df45` and A09 observation SHA-256 `782d1e34e43fea6d474e069cfe537da76897788cde81b1555804a8318ab8f821` remain intact. Historical 550/557 technical result remains FAIL overall.
- Request independent Architect and Tech Lead comparator and control review before QA guarded 49-case/557-probe rerun. No formal PASS or status transition.
