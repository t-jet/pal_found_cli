Subject: Seeded regeneration loses five reviewed corrections
Created: 2026-11-30T17:49:10
Updated: 2026-11-30T17:49:10
---
## 2026-11-30 root cause and correction plan

At clean integrated skills `b9beea7`, two seeded renders from pinned SDK 1.101.0 commit `168d519` each produced 425 operations and 3,251 symbols. The generated 3,692 contract/model/register files match each other byte for byte. Comparing those files with the candidate found five reader-page regressions:

- `contracts/v2/admin/Marking/parse_classifications.md`: candidate `7b93c4d8`, render `d5d1e462`. Render loses the reviewed 1–1000 request limit, duplicate-count rule, API boundary errors and source link from `68d569c`.
- `models/v2/filesystem/models/FolderType.md`: `d37beab0` to `c7b557d4`; loses exact literal values.
- `models/v2/filesystem/models/Organization.md`: `b29a2d23` to `a7fe6924`; loses reviewed membership, guest and inheritance detail.
- `models/v2/filesystem/models/ProjectResourceReferenceUnion.md`: `1ab3dc76` to `5d93cc35`; loses exact alternatives and discriminator.
- `models/v2/ontologies/models/QueryAggregationValueType.md`: `9f85a1ba` to `e33b9955`; loses corrected value-type meaning. These four corrections came from `3683c21` and `0f6638e`.

Cause: renderer templates still hold earlier prose, while reviewed corrections were applied only to generated pages. Contract register rerenders identically. Model matrix and model register reset 3,251 review dispositions to pending by design; four page/prose hashes also change. I will update templates and focused regression without editing candidate pages or QA evidence. DEV-064 stays In Progress.
