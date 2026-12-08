---
id: BUG-SUB-056
type: bug_subtask
title: FEATURE-015 release verifier omits formal REST contract hash validation
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.12
---

# BUG-SUB-056: FEATURE-015 release verifier omits formal REST contract hash validation

## Description

## Defect and scope
At `pal_found_cli_skills` commit `cee3d98eaff3ebed503afc4cf3bbbd17a9be37cb`, `scripts/verify_feature015_release.py::verify` calls `check_operations` but never invokes `tests/fixtures/offline/rest-acceptance/formal_domains.py`. `check_operations` validates 425 IDs, source hashes, accepted flags, current behavior/example hashes, candidate SHA and a mutable input-bundle digest. It does not compare the 261 historically accepted formal contract hashes to current contract bytes or require approved per-ID supplements for changed contracts. DEV-065 expressly owns the adapter and its test, not this release script; this defect belongs to DEV-STORY-070 release verification. Severity High: G3/G7 release evidence can omit a required fail-closed continuity check.

## Reproduction and observed result
1. Inspect `scripts/verify_feature015_release.py` at this commit: `check_operations` starts at line 87, `verify` calls it at line 287, and no `formal_domains` call occurs in the script. The only known adapter caller is `tests/test_offline_rest_acceptance.py::test_published_formal_domain_evidence_matches_candidate` in isolated DEV-065 commit `c5345041c1fe42ec735c65152a8dc880cab9f8c7`. Its adapter directly checks 261 historical contract bindings and rejects changed bytes without approved supplements.
2. Run `python .ept/tmp/qa063/release_formal_wiring_probe.py` (script SHA-256 `d12009fcc86d2b80d93433e00b544260e5f063dfe17dff4c8df40d61f8cec658`). Exit 0: `baseline PASS; changed contract with refreshed bundle PASS; formal adapter not invoked`. This local 425-row synthetic probe isolates `check_operations`; it does not claim the full release verifier currently passes all other gates.
3. In the probe, alter one contract page while leaving the formal review identity/hash unchanged and refresh only the domain input-bundle digest. `check_operations` reports no failure before or after. Existing `tests/test_feature015_release_gate.py::test_operation_gate_rejects_changed_asset_and_missing_candidate` mutates an example, but has no changed-contract guard.

## Expected and actual
Expected: the release verifier calls the reviewed formal-domain adapter for the exact candidate Git SHA, or equivalent fail-closed logic, and binds all 261 accepted operation contract paths and hashes to immutable historical evidence. Changed contract bytes require one approved, Git-bound supplement per operation with source/behavior/example continuity, distinct QA/reviewer identities and observed logs; absent or invalid evidence blocks G3/G7. The release check itself must return nonzero on stale hash, wrong path/source, duplicate/missing supplement, changed behavior/example, missing observed log, role conflation, or a pending Governance operation presented as accepted.
Actual: the release verifier has no adapter call; its operation gate can pass the changed-contract fixture when the bundle digest is refreshed. Separate pytest invocation of the adapter is not a release-script call path.

## Negative controls and verification
Add a release-verifier regression that stages a candidate with one changed historical contract and an otherwise current bundle/register, then asserts nonzero without supplement. Add positive unchanged 261-binding case and negative stale current hash, wrong case/path/source, changed behavior/example, missing log, duplicate identity, same-agent review, and pending Governance row controls. Preserve the adapter's optimized-Python fail-closed guard. Record exact CLI output and exit codes in TESTEXEC-065 after its workflow prerequisites are met; no release status change is authorized by this report.

## Acceptance Criteria
- [ ] Release verifier invokes formal continuity validation on the exact candidate revision and fails closed on adapter errors.
- [ ] Unchanged historical contract hashes retain 261 bound rows; changed contracts require reviewed one-to-one supplements or remain pending.
- [ ] Focused release-gate tests prove the positive case and the listed adverse controls through the actual release command path.
- [ ] QA verifies the fix against the reviewed candidate in TESTEXEC-065 before release acceptance.

## Related Documentation
- DEV-STORY-070 acceptance and TESTEXEC-065 G3/G7 evidence integration.
- DEV-065 architect comment `20261130-160435-@architect` and developer checkpoint `20261130-162637-@python-developer`.
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md` measurable G3/G7 gates.

## Notes
No product code, formal report or release status was changed by QA triage. This is static readiness evidence, not formal TESTEXEC-065 execution.
