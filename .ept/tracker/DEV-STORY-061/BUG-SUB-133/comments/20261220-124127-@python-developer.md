Subject: Reproduction and root cause
Created: 2026-12-20T12:41:27
Updated: 2026-12-20T12:41:27
---
## Reproduction
- At 46aa9b9, python -m pytest -q tests/test_offline_topic_acceptance.py::test_offline_knowledge_audit_tracks_current_local_pages tests/test_offline_topic_acceptance.py::test_all_public_url_contexts_have_nonblocking_local_disposition returned two failures.
- First: four new pipeline guide leaves absent from 192-row iles inventory. Second: first existing pipelines.md official URL still indexed at line 73 after navigation moved three URL rows to lines 77–79.
## Root cause
Phase 1 guide/navigation edits changed distributed Markdown without updating shared audit metadata. All four leaves carry 12 new unfenced official URLs requiring independent QA disposition. Historical URL decisions can be retained only for unchanged exact URL/context identities. Fix restricted to audit JSON; new semantic and release credit remain pending.
