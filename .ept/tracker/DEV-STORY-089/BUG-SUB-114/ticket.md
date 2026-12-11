---
id: BUG-SUB-114
type: bug_subtask
title: REST089 V19 iterator probe hashes unconsumed ResourceIterator repr
status: Closed
created: 2026-12-11
updated: 2026-12-11
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.8
---

# REST089 V19 iterator probe hashes unconsumed ResourceIterator repr

## Defect

Severity: High. Affected QA host `.ept/tmp/rest089_host_v19_sequence_candidate/native_reader_host_v19.py` SHA-256 `ef9f5473f20595b4b35e3b1ea2739796288acf1d2fb32b1ba62d29586766d92f`; SDK 1.101.0, project Windows `.venv`. TESTEXEC-083 comment `20261211-185107-@qa-engineer` is the execution reference. Blocks TESTEXEC-083 (`LINK-02567`) and relates to BUG-SUB-090 (`LINK-02568`).

## Reproduce

Run `--qa-probe` in separate processes for frozen OP12 and OP18 case files from `.ept/tmp/rest089_exec083_v19_qa_selected_candidate/qa_probe_15_v19_frozen/` using pinned SDK overlay. Compare with first-pass observed files in `qa_probe_15_v19/`. OP12 s01 `value_sha256` changes `72db84a9...` to `9706cf5d...`; s02 `e807967d...` to `3aa04311...`; s03 `81d2ced3...` to `a1d521b4...`. OP18 s01 changes `57e034ef...` to `02a220f5...`; s02/s03 also change. Exact request method/path/body, HTTP status, closure and guard denial count agree.

## Expected and actual

Expected: finite pagination probe consumes and normalizes SDK `ResourceIterator` deterministically, recording page tokens/items and empty intermediate page before result hash. Actual: host hashes representation of unconsumed iterator, which includes process-specific identity; no materialized pagination result is proven. Earlier whole observed-file hashes bind one run only. The 39-step QA request/closure check remains scoped; OP12/18 semantic pagination proof is HOLD.

## Acceptance criteria

- [ ] Version a host that materializes OP12/OP18 iterators under explicit finite page and item budgets, including empty intermediate page and continuation.
- [ ] Preserve exact response queue, request/path/body/status/closure checks, guard denials and frozen V19 fixture/observed bytes.
- [ ] Two fresh-process runs on identical new fixtures produce equal normalized item/page-token hashes; any unstable object representation is excluded from evidence.
- [ ] QA independently verifies positive, empty-page and adverse bounds; Tech Lead or Architect reviews exact host/fixture hashes before reader use. No formal acceptance follows from this fix alone.

## Related documentation

- `.ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md`
- `.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md`
- `.ept/docs/deliverables/development/FEATURE-015-rest-operation-partitions.json`
