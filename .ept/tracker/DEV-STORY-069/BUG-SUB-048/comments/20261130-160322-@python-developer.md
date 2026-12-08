Subject: Renderer source-silence root cause and regression
Created: 2026-11-30T16:03:22
Updated: 2026-11-30T16:03:22
---
## Root cause and regression
Reviewed BUG-SUB-047 renderer at 1aca688 still had eleven source-silent methods outside Admin. `render` used only the frozen SDK docstring purpose, which is empty for these methods; their primary contract Purpose sections were blank. QA independently reproduced each ID, source hash, signature, RequestInfo fields, errors and local links in comment 20261130-154141. The domain behavior guides contain bounded operation guidance, but the core contract requires its own purpose.
I added explicit per-operation notes from pinned signatures, response types and existing resource guides. No SDK route or domain guide changed. The 425-register test now requires zero blank primary Purpose sections. Full renderer returned 425 operations and 3,251 symbols; targeted catalog/audit/Governance/orchestration/language-model suites passed 2,227 tests. No live tenant execution.
