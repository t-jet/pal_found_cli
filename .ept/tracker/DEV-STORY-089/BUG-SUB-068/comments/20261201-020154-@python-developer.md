Subject: Isolated correction and regression evidence
Created: 2026-12-01T02:01:54
Updated: 2026-12-01T02:01:54
---
## 2026-12-01 candidate
- Candidate: .ept/tmp/rest089_bug068_candidate; flow manifest SHA-256 051d3bf6e6c0cc37244bb25eadc2e01b2d51edf784cb3fba36eea74f8ce70291. Reviewed revision 7 manifest remains SHA-256 70f4ec4c1a32367bbe512ccb12f6a3a24d5fcaa76c9898db29ca2086300afa62. Frozen reader metadata remains SHA-256 7349f76fbfe61935c348e5c7d53249ad69c7c1ab822cdc355c7fd51664723fc6.
- Gate derives one safe shared-helper name from the exact 90-file hash inventory and checks metadata, all file hashes, no extra files, and no symlinked submissions. Name and hash reach annex and native host; both admit the bound helper only.
- Original revision 7 preflight exit 0. Read-only validation of actual frozen inventory exit 0. Synthetic gate controls exit 0: two positive and 228 malformed invocations rejected. Synthetic native and annex host controls exit 0: helper import, wrong SHA, private-file read, and network request. Five candidate Python files parsed by AST, exit 0. No formal collect, scoring, or reader-file mutation.
- OWASP review: no credentials or tenant calls; filename regex, exact SHA and inventory set restrict input; guards deny private workspace files, child processes and network through reviewed process-level hooks. These hooks are not an OS sandbox, so the existing host-boundary limitation remains. Independent review and QA verification are pending before Resolved.
