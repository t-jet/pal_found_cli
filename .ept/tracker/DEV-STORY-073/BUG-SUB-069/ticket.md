---
id: BUG-SUB-069
type: bug_subtask
title: Governance retry unknown-write reader omits required readback
status: Closed
created: 2026-12-01
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.0144
---

## Severity and affected version
High. Candidate 55926d6c752c3b69b7481946ca518991347f6028; frozen reader code SHA 8df00e3a9e2c5bdc99c56a1839982ad0e4663485317f09b7cf4daed25124dafb; approved runner SHA 703dd17fda44c3e83bbd4a152b8c1cd215f01b0cdef6a74434a8a057f4c2dc3c; SDK 1.101.0, Python 3.11.9, current Windows host.
## Reproduction and logs
In TESTEXEC-067, run approved runner with --kind annex --mode branch and --id retry-unknown-write-httpx.ConnectError or retry-unknown-write-httpx.ReadTimeout, frozen reader.py and assigned identity. Failed traces: .ept/tmp/testexec067_guarded_runs_v1/reader-v1/run-443-fb83ff5ea8196204.json SHA f46d3b12724ca8156098cc4bf61be576b51a5c6b1def27f1f9f26f48090639e2; run-444-e75a3a578013f884.json SHA bb8e771992f2c64753d8f70a34d69822b9b41cc519088056051a517e01b2bd93.
## Expected and actual
Public retry-control-v1 fixture orders Website.deploy synthetic transport fault then one separately authorized exact-identity Website.get readback. Expected two requests, unknown write state until readback, zero write replay. Actual reader stops on SDK ConnectionError or ReadTimeout after one request. Both traces status FAILED, runner exit 2, readback absent.
## Acceptance criteria
- Preserve original failed traces and reader SHA.
- Developer versions adaptation to execute bounded get readback after either transport fault and return explicit uncertain decision; no deploy replay.
- Independent Tech Lead reviews corrected exact code bytes before guarded retest.
- QA retests two branches and full 868-key aggregate; no final sign-off while this defect remains open.
## Related documentation
Indexed FEATURE-015 REST authoring contract and SA-DES-014 REST verification; TESTEXEC-067 public phase-two packet. No live tenant effect claimed.
