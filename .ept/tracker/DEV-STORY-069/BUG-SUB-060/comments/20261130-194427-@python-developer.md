Subject: Root cause and scoped correction plan
Created: 2026-11-30T19:44:27
Updated: 2026-11-30T19:44:27
---
## Reproduction
At si5 `06a1303`, distributed S3 model page SHA-256 `e559bdc65fa5ffa6071934fe21bb795dc3d6dbc263206b3c65e5586223c0e2a5` says omitted timeout, connection and retry fields use source defaults shown in the table. The table shows Python `default None`. Frozen SDK source SHA-256 `b587c5d464af6aaf30cbc52be2bc2a6dacca06105f2ad414a5415e3b43faf59b` gives those fields `default=None`; `ModelBase.to_dict()` excludes None. Offline probe `S3ConnectionConfiguration(bucket_url="s3://example/").to_dict()` returned only `bucketUrl` and `type`.
## Root cause and fix
`_MODEL_OFFLINE_NOTES` in `scripts/offline_rest_catalog.py` conflates omitted Python fields with SDK-documented downstream AWS client defaults. Correct only its S3 top note and generated model paragraph. Keep field table, exact SDK definition, and unrelated pages intact. Add focused regeneration guard, verify source/serialization, then request independent review and QA retest. QUESTION-220 answer `20261130-193836-@tech-lead` supplies wording boundary. No tenant call.
