Subject: Reproduction, root cause, and correction plan
Created: 2026-11-30T22:00:19
Updated: 2026-11-30T22:00:19
---
## Reproduction and root cause

Clean skills si9 `8a54b33f443820e039294d6ad721ca3d12b55acf`; Windows PowerShell, project `.venv` Python. `pytest -q tests/test_offline_topic_acceptance.py` gave 1 failed, 7 passed. Failure: `pal-found-ontologies/references/inputs.md: stale offline audit hash`; direct row check finds second stale `ontology-object-set.md` hash. Current page bytes are inputs `5f9130ef3cd4ece82d033417790aa8dcbc1b2171bb1e3d6aecb091da5dedb8ab` / 50 lines and object set `aa5464100bdb936145345b34b319eac0ff86f8ece3dbad13aa16ef31a0f1057b` / 80 lines. Audit retained old hashes after approved page changes.

## Plan

In isolated si9 successor, change two top-level `files[].sha256` values and inputs `lines` 35 to 50 only. Preserve `review_evidence`, `UNCERTAIN`, URL audit and all history as historical claims. Run focused topic suite, direct 192-row hash/line check, URL and 351 inventory guards, Ruff and diff check; commit exact file. Independent Tech Lead review and QA retest required before closure.
