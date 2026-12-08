Subject: Reproduced four missing AIP behavior anchors and fix plan
Created: 2026-11-30T16:40:13
Updated: 2026-11-30T16:40:13
---
## 2026-11-30 plan and reproduction
- Frozen a5 pages match ticket SHA-256 values: Session def28ab09... and ModelStudioConfigVersion 4622b5cd.... The QA route log SHA-256 5ae04482... is present. Heading scan finds no Session create/get/list or ModelStudioConfigVersion get heading; exact contract links exist.
- Parent Contains link LINK-02234 is registered. Approved REST authoring handoff requires stable operation anchors and <=300-line behavior leaves.
- Add four source-consistent headings on only these two pages, retaining existing procedures and contract links. Add a focused regression for unique slugs, missing headings, duplicate headings and local links. Compare old/new hashes for all 13 historical F087 operations on touched pages. Run REST087 tests, lint and diff checks. Request Tech Lead review and QA retest; old formal reports stay immutable.
