Subject: Expanded annex private scorer mechanics ready for independent review
Created: 2026-12-05T11:59:56
Updated: 2026-12-05T12:00:31
---
## Developer implementation and verification

- QA private expanded clause v2 SHA-256 6765c30104f7e421f3f7e009bc8e8d50dbbc20f78c371d1325bd287e672f3e66 had Tech Lead review 20261205-115245-@tech-lead before adoption. Isolated scorer .ept/tmp/bug092_expanded_annex_dev_v1/assess_expanded_annex.py SHA-256 65d8fca2878fe90a3d8fc6ae503bccac816f8efe2a8719f4fa5011af007a3f78; report SHA-256 71bdf8cd02ed398bea82e0b120381534a61325565b7254b629ce50c489e1710b. QA spec, public packet, V17/V18 artifacts and prior verdicts unchanged.
- Scorer checks exact old private case, public prompt, 30 V17 rows, gate, five code submissions, 4,371 stage path/SHA pairs, all 557 guarded traces and reviewed G1 SHA-256 5974ea638ffb96aefb023b5e2ada2a4dd4497452e272114a118b1e45d07617eb. G1 resolves 30,819 local links. Fourteen changed clauses match scoped observed facts; two A08 source-meaning clauses remain PENDING_SOURCE_MEANING. Fourteen carried clauses retain frozen verdict and wording.
- In-memory controls .ept/tmp/bug092_expanded_annex_dev_v1/controls.py SHA-256 e5632f9c2f3f7fb3c8d32dbb3c46e16619345425e683cf9c0ab1d50ff3a7ad4d; report SHA-256 8703d3f2bd1b63c47a475347d2a1807c302f17d63bf3b07182ef17eb3004c108. Positive: 14 scoped fact matches and two A08 pending. Sixteen changed-clause adverse checks produced 14 PENDING_REVIEW and preserved two A08 PENDING_SOURCE_MEANING. Four old/public/code/trace binding mutations rejected. Both scripts exit 0; Ruff and compile exit 0.
- Limits: A07 guarded process does not certify outer agent tool availability. A06 matrix and two observed streams alone do not certify all six forms executed. A08 requires independent frozen source meaning comparison. Scorer does not issue semantic PASS. OWASP self-review found no network, shell, eval or secret reads; evidence paths confined to workspace temporary tree, symlinks and traversal rejected, selected input bytes hash-bound.
- Measured scorer task interval: 09:53:34 to 09:59:36 UTC on 2026-12-05, about 0.10 hour. Historical BUG092 work unmeasured; frontmatter time remains zero pending manager treatment.

Request independent Tech Lead scorer and adverse-control review before QA rescore. BUG-SUB-092 remains In Progress; formal 40-operation acceptance false.
