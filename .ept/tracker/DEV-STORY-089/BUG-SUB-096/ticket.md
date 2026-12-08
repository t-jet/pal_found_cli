---
id: BUG-SUB-096
type: bug_subtask
title: REST089 A09 reader code accesses denied private stage path
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.004
---

# BUG-SUB-096: REST089 A09 reader code accesses denied private stage path

## Description

## Defect
Guarded v8 TESTEXEC-083 full collect returned one technical FAIL in REST089-A09. V8 reader code hardcodes `_READER = Path(".ept/tmp/rest089_exec083_stage_20261123/reader_only/reader")` at line 11. The reviewed reader guard denies this private workspace path.

## Affected version and reproduction
Same blind reader v8 metadata SHA-256 `aed3165cfaa3543258968670aad7879c5325597ab273c033ed0e6e34740feca5`; reviewed collect flow SHA-256 `a0dc7b1c7b588927d541c9fdcf78d4424a6d050dc8818841ba8fafd7b8ac28d3`; gate SHA-256 `e4d315fe6e6c554722fb5cdbe6a5130720a96f0385a146f38bdb3cee9fbf03ad`. Run `python -B .ept/tmp/rest089_host_v8_collect_v2/observe_results.py --approved-flow-sha256 a0dc7b1c7b588927d541c9fdcf78d4424a6d050dc8818841ba8fafd7b8ac28d3 collect --gate .ept/tmp/rest089_host_v8_collect_v2/qa_gate_v8.json --submissions .ept/tmp/rest089_exec083_fresh_reader_20261204_v8/submissions --output .ept/tmp/rest089_host_v8_collect_v2/qa_observations_v8_dec4.json` in a fresh QA runtime. Existing frozen output SHA-256 `40c1ab720cc2924443c78beeedcae3aec64b8246130f2c69b359a18ac44c28c5` records 49 cases/557 probes: 556 PASS, A09 FAIL with `PermissionError: reader process private file denied`. Preserve that run; use a new versioned output for retest.

## Expected
A09 reads only the public standalone reader tree exposed by the guarded host, computes case identities/local navigation/source attribution/partition checks, and returns bounded observations without private workspace access. Guard denial remains enforced for private paths.

## Actual
A09 attempts `.ept/tmp/...` private stage path and fails before returning observations. Reader self-reported A09 4371 files and 30819 links outside guarded host, but that is not formal evidence.

## Validation plan
Prepare public-safe path feedback, get independent Tech Lead disclosure review, ask original reader for one-file versioned A09 correction. Preserve v8 bytes. Rebind exact code/metadata in reviewed guarded host, retest A09 and full manifest continuity with wrong-path denial control. Do not mark semantic or 40-operation PASS.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
