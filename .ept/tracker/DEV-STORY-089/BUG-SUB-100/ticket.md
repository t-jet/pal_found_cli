---
id: BUG-SUB-100
type: bug_subtask
title: REST089 v12 A08/A09 annex observation shape rejected
status: Closed
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.04
---

# BUG-SUB-100: REST089 v12 A08/A09 annex observation shape rejected

## Description

## Defect

Guarded TESTEXEC-083 v12 collect completed 49 cases and 557 probes: 555 PASS, A08 and A09 FAIL with approved comparator rejected observation. Public prompt names required keys, but exact comparator rejects extra evidence keys before semantic checks. A08 adds core_helpers, contract_parts, unresolved_links; A09 adds source_attribution. Whether extra keys are permitted needs independent review.

## Severity and affected version

High acceptance gate mismatch. Windows PowerShell, Python 3.11.9, SDK 1.101.0; flow SHA-256 86cc043b61fe0ced8653bf5b8a95bccf6ae2e9c3053b1d660acd677a4e4c190c, gate SHA-256 50776fa0d0c9cce287d38a0c324ebdf9b926a2309152e26eb8f0389290cc180d, reader metadata SHA-256 ac1e943ab616181ac9eaa1467018bd6ea592bdb1a3a6b3760804b6d9ab3f41e7.

## Reproduction

Inspect immutable .ept/tmp/rest089_host_v12_collect/qa_observations_v12.json SHA-256 0fcafd0206ccbdbdbbc481228daf732d749925a614bed190100eadeeed49dc7a and A08/A09 observed traces SHA-256 f9d8870138747518d96a7f9239134090d6d0f4bda0013441980c802cafae8797 / d1da7ffe2c2feb3685e51c4adc8d0083a7e34bee62a1b480101be6d2283cf5ad. QA 557-trace hash audit .ept/tmp/rest089_exec083_v12_qa_audit/qa_technical_audit_v12.json SHA-256 6a6dfbf1f697feda9db4f4c5316930770ab03ecc0522a2b3a244d70511e0ac8d.

## Expected

Reviewed public output schema and assessor comparator agree; valid observed source-attribution and closure evidence can be assessed without hidden output constraints.

## Actual

A08/A09 have return outcomes and requested core fields, yet comparator rejects extra fields before semantics. A08 source-union QA check has 385 models, 156 errors, seven core helpers, exact 548 IDs. A09 reports 4371 hashes, 30819 local links, zero missing; both await independent semantic review. Formal acceptance remains false.

## Acceptance criteria

Independently classify extra fields against public return schema; version reader or assessor correction accordingly, preserve frozen v12 bytes, approve exact gate/hash and negative controls, rerun targeted A08/A09 and full 49-case/557-probe continuity, then separate semantic review.

## Reference

TESTEXEC-083; regression context BUG-SUB-074 (Closed). No tenant effect.
