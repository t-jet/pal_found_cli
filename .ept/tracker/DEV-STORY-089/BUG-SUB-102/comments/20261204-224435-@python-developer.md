Subject: A09 v15 definition-leaf correction candidate
Created: 2026-12-04T22:44:35
Updated: 2026-12-04T22:44:35
---
## 2026-12-04 20:44 UTC: A09 technical correction

- Architect ruling `20261204-223757-@architect` confirms 3,689 definition leaves and identifies 43 non-definition paths in v14 comparator. Frozen v14 A09 observation SHA-256 `782d1e34e43fea6d474e069cfe537da76897788cde81b1555804a8318ab8f821`; historical technical FAIL retained.
- Isolated `.ept/tmp/rest089_host_v15_collect/full_runner_v3.py` compares A09 leaves against bound manifest paths rooted at `references/rest/contracts/` and `references/rest/models/`: 438 plus 3,251. It rejects every one of the 43 example/guide paths as an added leaf; also rejects missing keys, wrong count/type, nonempty missing list, and wrong path category.
- Nonexecuting check `python -B .ept/tmp/rest089_host_v15_collect/check_rest089_v15.py` exit 0. Flow SHA-256 `6b684cf5ec27d333a36e7f7c9816c8163dd328c729827cd68c6eca81c0ee1116`; gate SHA-256 `f0aaba5f88d8fa16525e03c12ff8bcccd7a22c152c793aa3cf1556401133be5c`. No v15 guarded collect. Independent Architect and Tech Lead review, then QA retest and semantic scoring remain required.
