---
id: BUG-SUB-116
type: bug_subtask
title: Widget integration guide narrows supported runtime API inventory
status: Open
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: architect
---

# BUG-SUB-116: Widget integration guide narrows supported runtime API inventory

## Description

## Defect
Current candidate 938780e0703da48fc6dc0a2bb0ea4bc69df3fce1, integration.md SHA-256 96c5f337d8d6263fa2d1d308e899ecfae1f36832c50d5dbf18e0990a9ff86f6e, lines 87-89 says allowed runtime APIs comprise Ontologies, Functions, Upload Media and Admin user lookups. The exhaustive phrasing omits documented Admin group and marking/CBAC endpoints and map tile requests.

## Reproduction and source
Read integration.md lines 87-89 at the candidate. Transient GET of https://www.palantir.com/docs/foundry/custom-widgets/use-osdk returned 200, no redirect, 224505 decoded bytes, SHA-256 8000af796eca0a10bff3ce9248682475110a6868ed647b54f28b2e552712c39c, ETag 0761bb22c630a431a5234a6a923d9633, Last-Modified 2026-12-10 21:52:14 GMT. Its Supported endpoints section lists Get/List Current Groups, Get/Batch Get Groups, marking categories, markings, CBAC restrictions/banner and map tile requests beyond the guide list.

## Expected
State supported endpoints accurately without implying the listed user lookups are exhaustive. Keep token-mode conditions and unsupported object-set subscriptions. Independently recheck exact final guide bytes against the official page, QA T24 whole-page semantics and URL inventory. This is separate from closed BUG-SUB-113 and BUG-SUB-107 URL dependency.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
