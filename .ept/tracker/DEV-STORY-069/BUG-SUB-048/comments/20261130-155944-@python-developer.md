Subject: Eleven-page renderer fix plan
Created: 2026-11-30T15:59:44
Updated: 2026-11-30T15:59:44
---
## Fix plan
- Use reviewed 1aca688 renderer as base. Reproduce 11 remaining empty primary Purpose sections against the pinned 425-operation register and SDK 1.101.0 source.
- Add bounded, source-backed per-operation notes for the 11 IDs without changing signatures, wire, models, errors, stages, existing behavior guides or formal reports. Full renderer must leave zero empty primary sections.
- Replace the temporary 11-ID debt allowance with an empty-set guard. Run catalog and affected domain suites, Ruff, exact file diff and CRLF-aware whitespace check. Record old/new hashes, OWASP review and request Tech Lead plus domain QA supplement for the eight previously accepted F075/F087 rows. Governance three remain pending formal QA.
