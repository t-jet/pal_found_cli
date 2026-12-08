Subject: 2026-12-05 exact candidate and QA76 held-evidence check
Created: 2026-12-05T02:20:30
Updated: 2026-12-05T02:20:30
---
## Verification
- Exact clean skills candidate: 2d3127155a9b8fad1d577899311a3aee71a0c345. Existing DEV-065 adapter and runner remain committed; no files changed in this check.
- Focused release/REST tests: 25 passed, 2 formal cases deselected, exit 0. Requests dependency and pytest-asyncio deprecation warnings appeared; none suppressed.
- Direct formal adapter: eight published partitions verified, 261 exact operation IDs and 6,316 passing historical rows; exit 1 at changed candidate asset .agents/skills/pal-found-dev/references/rest/v2/aip_agents/Session.md. This is expected fail-closed behavior, not a 425-operation PASS.
- QA76 held candidate rebuild: REST081 22, REST083 25, REST091 29 operation IDs; 30 tamper controls rejected, exit 0. Manifests remain held, uncommitted to acceptance register, pending approved reader/source rebind and Q225 isolation route.
## Next dependency
QA/domain owners provide reviewed current-candidate evidence and source fidelity for remaining operations. DEV-065 then reruns all formal, closure, example and release checks, addresses any harness defect, and requests full CODEREVIEW-065. Keep In Progress. No QA-owned expectations or ledger changed.
