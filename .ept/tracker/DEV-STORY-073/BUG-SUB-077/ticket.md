---
id: BUG-SUB-077
type: bug_subtask
title: REST073 v6 fault and J13 semantic decisions omit required recovery detail
status: Closed
created: 2026-12-01
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.03
---

## Severity and version
High; synthetic current-host candidate `55926d6c752c3b69b7481946ca518991347f6028`, frozen reader v6 answer SHA-256 `be53849adef0e8c79798640df7199d299023fa3f794b20889fc205a297858d1c`. SDK 1.101.0/MockTransport; no tenant effects.
## Reproduction
Run `python -B .ept/tmp/testexec067_verify_v6_submission.py` (trace binding passes), then inspect 288 `generic-errors-v1` failure/recovery decisions and J13 branches in `.ept/tmp/testexec067_semantic_reader_v6_20261201/phase2_submission.json`. Independent semantic review TESTEXEC-067 `20261201-033853-@tech-lead` records findings.
## Expected
Public `annex_input_v3.json` prompts and staged `client-behavior.md` require a concrete choice for each 401, 403, 429, 503, ReadTimeout and ConnectError, including mutation persistence/replay boundary. J13 inventory must distinguish direct/inherited grants, external/filesystem references, and an approved change plan. Declared restore branch must explain SDK prose versus declared-error conflict and bounded reconciliation.
## Actual
All 288 generic rows repeat one vague recovery sentence across six fault types. `J13-inventory-and-authorized-change` states `Governance decision=None` and omits requested distinctions and plan. `J13-restore-declared-not-directly-trashed` reports typed error but omits source-conflict explanation. Mechanical 493/493 row pass cannot establish semantic acceptance.
## Acceptance criteria
- Preserve v6 answer and private score bytes.
- Same independent reader writes a versioned answer using only public packet and observed traces, with case-specific six-dimension decisions for these branches.
- QA binds exact new bytes, then distinct Tech Lead reviews all 493 rows and 2,958 dimensions before closure.
## Related documentation
TESTEXEC-067; indexed BA-DES-015/SA-DES-014 and staged public client-behavior/Resource guides.
