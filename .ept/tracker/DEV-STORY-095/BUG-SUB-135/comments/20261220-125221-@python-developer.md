Subject: Scoped property-form correction plan
Created: 2026-12-20T12:52:21
Updated: 2026-12-20T12:52:21
---
## Source and reproduction
At exact skills 46aa9b9, supplied T39 guide names output.path_for_write_table but its only DataFusion code writes an Arrow table. Fresh N03-A answer SHA A52341B2 calls esult.path_for_write_table() and would call the path value. Official Advanced compute page shows my_output.write_table(my_output.path_for_write_table) and requires Parquet files under that folder. Pinned Platform SDK 1.101.0 does not contain 	ransforms.api; official transform documentation governs this shape.

## Plan
Add one bounded raw Parquet alternative to T39 guide in isolated successor from exact 46aa9b9. Show Path(result.path_for_write_table) with no call, Parquet write within that folder, then esult.write_table(result.path_for_write_table). Preserve Arrow alternative and other guide bytes. Test extracted snippet with fake path/output, verify source/link/hygiene gates, request independent code and QA source review, then QA alone runs fresh N03-A. Historical answer/score remain. Reporter correcting body TODO and escaped property text separately.
