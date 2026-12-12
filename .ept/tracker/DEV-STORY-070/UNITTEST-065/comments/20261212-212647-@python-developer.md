Subject: Reader packet isolation controls
Created: 2026-12-12T21:26:47
Updated: 2026-12-12T21:26:47
---
## Test evidence
- Candidate `eb3dbccd117df0de651e66574ab76e47db2eaf19` adds packet seal and private fixture negative controls in `tests/test_offline_topic_acceptance.py`. Selected public case excludes `then` and recorded result fields; explicit prepared JSON with nested `expected` is rejected before task creation. Unsafe fixture name, added file and prefilled answer are rejected.
- `pytest tests/test_offline_topic_acceptance.py -q`: 25 passed. `pytest tests/test_offline_topic_acceptance_guards.py -q`: 22 passed. After final directory inventory check, `pytest tests/test_offline_topic_acceptance.py -q -k reader_packet`: 3 passed. Ruff passed. These are local synthetic fixture tests, no network or reader score. Independent review remains required; no status transition.
