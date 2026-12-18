Subject: Local 062 URL release candidate on Compute chain
Created: 2026-12-16T15:41:07
Updated: 2026-12-16T15:41:07
---
## Scoped local candidate (2026-12-16)

- Base `becf1e0e5443281adc3c97da5972c5d77082a911`; guide commit `b7db666b3283f21a7ef6ca240a24ba11ff3133fb`; audit commit `bc7a1749ddbbc8453651e659722eec2a6749756e`. Local worktree `.ept/tmp/s062`; no remote change.
- `pipelines.md` changed only the optional URL at line 73 to `/pipeline-types`. Page SHA-256 `f5a922b4ad6c7db6aec1a1e375458aaa1c7b8727884053709745b8bef39148a3` matches reviewed BUG-SUB-121 bytes.
- Audit SHA-256 `0d05cdb6c2673e6f94f2a56faee309081ce8802c2451dc469e8a4bd752107181`. Updated pipeline file row and current URL row; retained prior file row as review history, prior tree digest, all other rows and verdicts. Current tree digest `51381977241f825628baff1a056a28f5b8b3e6c85511d88fd3213b4f08a731dc`. Raw scan found 216 current URLs against 202 registered rows; 14 pre-existing omissions are generated REST pages. They remain unaccepted and are recorded as a residual.
- Four focused structural, URL and navigation tests passed. `git diff --check` passed; changed paths are only `pipelines.md` and `offline-knowledge-audit.json`. Independent current-candidate QA/Architect review remains pending. T05 `testing.md` source claim remains with QA. Historical TESTEXEC-062 scores and global release gates remain unchanged.
