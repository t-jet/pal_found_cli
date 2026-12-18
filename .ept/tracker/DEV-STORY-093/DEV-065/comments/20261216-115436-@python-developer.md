Subject: a7 Build create/search technical receipt drafts
Created: 2026-12-16T11:54:36
Updated: 2026-12-16T11:54:36
---
## Evidence
- Commit ca81b13 adds F07511 and F07515 candidate-bound technical run copies and observation receipts on public archive e644be6. F07511 run SHA-256 34df7a12, request POST builds/create, typed Build RUNNING, CreateBuildPermissionDenied; F07515 run 606ef62b, POST builds/search, typed SearchBuildsResponse, SearchBuildsPermissionDenied. Both record same-process denial controls and exact a7/SDK 1.101.0 assets.
- Source review receipts remain pending operation-specific independent source attribution. F07515 reader whole snippet was not executed; technical run is independent SDK fixture. Semantic and approval receipts, full six-ID manifest, and formal credit remain pending. Independent receipt review required.
- Files created: F07511/F07515 technical-run.json and technical-observation.json under maintainer/evidence/rest-current-asset-deltas/build. Staged diff check passed.
