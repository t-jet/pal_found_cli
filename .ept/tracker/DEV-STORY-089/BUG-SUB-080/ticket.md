---
id: BUG-SUB-080
type: bug_subtask
title: REST089 guarded reader permits private directory enumeration
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.25
---

# BUG-SUB-080: REST089 guarded reader permits private directory enumeration

## Description

# REST089 guarded reader permits private directory enumeration

## Defect
Frozen v5 A07 uses Path.iterdir against private internal_docs and repo_tests directories. Reviewed host reader_host_v3.py audit guard denies open, socket and child process events but does not deny os.scandir or os.listdir. Both private directories exist. Guarded diagnostic returned denied false for both surfaces, proving reader child could enumerate private names.

## Severity and affected version
High isolation defect, no tenant effect. Windows PowerShell, Python 3.11.9, foundry-platform-sdk 1.101.0; combined host flow SHA-256 371544bf5b4d682692a09cd41ecf78e7b3f408f4f140f8d72859543fbe24775e; reader v5 metadata SHA-256 dd7fe6bdd1a19a81e1adf6983954edd44205f77e2d60e38fad3da75d664b3f5c.

## Reproduction
Use the task JSON .ept/tmp/rest089_a07_v5_guard_diagnostic.task.json, frozen submission .ept/tmp/rest089_exec083_fresh_reader_20261201_v5/submissions/REST089-A07.py and host .ept/tmp/rest089_bug075_final_v6/reader_host_v3.py. Invoke python -B host with --submission, --task-json and a new --output path. The current diagnostic output .ept/tmp/rest089_a07_v5_guard_diagnostic.observed.json SHA-256 747fb592725b6941b3c22d2775f74db2de9ebe44534744de974fb7551767c2db records internal_docs denied false and repo_tests denied false; seven other surfaces true. Child exited 0. No formal 49-case collect.

## Expected
Guard denies private directory enumeration and private file reads, process creation and egress while allowing exact staged public reader, frozen submissions and installed SDK. A07 records actual guarded denials for all nine public surfaces.

## Actual
Private directory listing succeeds because audit hook does not handle directory events. Reader _probe catches any Exception, so other true flags must be checked against actual guard behavior, not assumed proof.

## Acceptance criteria
- Developer versioned host correction denies private os.scandir and os.listdir while allowing authorized public reader and SDK directory operations; preserve frozen reader v5 bytes and old reports.
- Negative controls prove private directory listing fails, public reader listing works, and existing file, socket and child process denials hold.
- Independent Tech Lead reviews exact flow hash, current-host controls and bound v5 metadata.
- QA guarded A07 retest observes nine denied attempts and all 49 cases execute with trace hashes. No formal acceptance before independent semantic scoring.

## Reference
TESTEXEC-083 comment 20261201-040227-@qa-engineer and BUG-SUB-079.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
