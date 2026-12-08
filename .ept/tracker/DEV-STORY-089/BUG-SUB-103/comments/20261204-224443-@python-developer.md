Subject: A01-A06 v15 public-schema comparator candidate
Created: 2026-12-04T22:44:43
Updated: 2026-12-04T22:44:43
---
## 2026-12-04 20:44 UTC: A01-A06 technical correction

- Architect ruling `20261204-223815-@architect` classifies v14 nested comparator names and literals as undisclosed. All six frozen reader observations meet published top-level key sets. Historical v14 550/557 technical result stays unchanged.
- Isolated `.ept/tmp/rest089_host_v15_collect/full_runner_v3.py` checks those six published key sets and object section types, then leaves nested lifecycle meaning to independent semantic scoring. A deliberately altered nested meaning passes only the technical shape check; aggregate with pending lifecycle review remains PENDING. No semantic PASS is implied.
- `python -B .ept/tmp/rest089_host_v15_collect/check_rest089_v15.py` exit 0: six frozen positives, missing-key and wrong-type negatives, plus existing A07 guard and A09 positive and adverse controls. Flow SHA-256 `6b684cf5ec27d333a36e7f7c9816c8163dd328c729827cd68c6eca81c0ee1116`; gate SHA-256 `f0aaba5f88d8fa16525e03c12ff8bcccd7a22c152c793aa3cf1556401133be5c`. No v15 guarded collect. Independent Architect and Tech Lead review and QA 49-case/557-probe retest remain required.
