Subject: Independent findings fixed in successor candidate
Created: 2026-11-30T20:37:49
Updated: 2026-11-30T20:37:49
---
## Review response, 2026-11-30
- Tech Lead 20261130-203428 and QA frozen oracle found missing trace headers on all three selectV2 paths. Successor `bfbaa98e2b4c244eb6ba88174e1500c552780c45` maps validated `trace_parent`/`trace_state` to RequestInfo `traceParent`/`traceState`; three-route MockTransport regression asserts both headers.
- Tech Lead found direct adapter could omit `object_set`. Adapter now rejects missing object_set before transport; three-route zero-request regression added. Malformed identifier discriminator also rejected.
- Replaced broad error assertions with exact SDK exception and ErrorSerializer code checks for ObjectsExceededLimit/400, 401, 403, 429 and 500 on all routes, plus actual CLI exit/envelope checks for all five. Optional body/query fields and RequestInfo timeout parity asserted for each route.
- Exact SDK 1.101.0 overlay: 114 focused Ontologies tests PASS, Ruff PASS, mypy PASS on both source files, staged diff --check PASS. Worktree clean. `_object_set_select_v2.py` SHA-256 55ADC169BC9E432E07193D0D0F042DB4E9BBC409BD5EB102A6CBCDA7580FD099; `test_ontology_select_v2_wire.py` SHA-256 401B0FED23B01D11E8AEAEF8FDA121A6A38357C7E3E7F7DB942F59ED5EF54630. No tenant call or push. Independent rereview and QA rerun requested; status remains In Progress.
