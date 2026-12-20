Subject: Scoped property-path fix candidate
Created: 2026-12-20T12:55:22
Updated: 2026-12-20T12:55:22
---
## Root cause and correction
The supplied T39 guide names path_for_write_table as a property but only shows the Arrow route. Frozen N03-A answer A52341B2 called that property; the official Advanced compute page shows my_output.write_table(my_output.path_for_write_table). Added one raw Parquet example that writes under Path(result.path_for_write_table) and commits the same output folder. Here esult is the Output parameter. Historical answer and three-dimension failure remain unchanged.

## Evidence
- Clean candidate c59bcf23e24d38da056272f7ac7531e7dd42b1a2, parent 46aa9b9d178a93b7250f4eefabcd852a88c4cd12; only T39 leaf and focused test changed.
- Official source: https://www.palantir.com/docs/foundry/transforms-python/advanced-compute/ .
- Focused regression 10/10 PASS; Ruff PASS; staged diff check PASS. Broader focused suite 27/28, sole inherited failure: python-libraries.md says install in parent 46, outside BUG135.
- OWASP review: no network call, credentials, subprocess or user-controlled path introduced; example uses only designated output folder, synthetic test uses fake modules. Runtime behavior remains for fresh independent QA.
- Independent Architect review and fresh QA packet/score requested; no acceptance credit claimed.
