Subject: Navigation defect and fix plan
Created: 2026-12-20T12:29:06
Updated: 2026-12-20T12:29:06
---
## Reproduction
At skills 63903ca5dc3ecd51bfb6f141c6e6edaddafcf51, eferences/pipelines.md links only T38 python-libraries.md. Three reviewed leaves exist under eferences/pipelines/: dvanced-python-transforms.md, spark-output-metadata.md, irtual-tables.md. Architect FEATURE-015 comment 20261220-122717 independently confirmed missing inbound routes. Existing 14 focused checks pass because they validate existing links, not route completeness. No runtime application log applies to this Markdown navigation defect; Git tree and link inventory are evidence.

## Fix
Create isolated successor of a639. Add three table rows in sole-owned pipelines.md; preserve T38 and all old links. Run copied-skill link tests, exact four-route check and diff check. Commit only nav; request independent Architect and QA readback before resolving.
