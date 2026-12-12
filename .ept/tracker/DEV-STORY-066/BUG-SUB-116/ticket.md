---
id: BUG-SUB-116
type: bug_subtask
title: Widget integration guide narrows supported runtime API inventory
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: architect
time_spent_hours: 0.016
---

# BUG-SUB-116: Widget integration guide narrows supported runtime API inventory

## Defect

At skills commit `938780e0703da48fc6dc0a2bb0ea4bc69df3fce1`, `references/widgets/integration.md` lists Ontologies, Functions, Upload Media, and Admin user lookups as the full set of supported runtime calls. This omits Admin group, marking, and CBAC operations and map tile requests.

## Reproduction and source

Read lines 87–89 of that file at SHA-256 `96c5f337d8d6263fa2d1d308e899ecfae1f36832c50d5dbf18e0990a9ff86f6e`. Compare the inventory with the Supported endpoints section of the [widget OSDK documentation](https://www.palantir.com/docs/foundry/custom-widgets/use-osdk#supported-endpoints).

The Architect retrieved the page with an unconditional GET. HTTP 200, no redirect, 224,505 decoded bytes, SHA-256 `8000af796eca0a10bff3ce9248682475110a6868ed647b54f28b2e552712c39c`, ETag `0761bb22c630a431a5234a6a923d9633`, and Last-Modified 2026-12-10 21:52:14 GMT. Developer retrieval matched those response bytes. Review used transient bytes.

## Expected

Document the supported Admin and map tile calls and the access condition for Ontologies, Functions, and Upload Media. Preserve the token-mode guidance and the object-set subscription limitation.

## Acceptance criteria

- [ ] Independent reviewers verify the corrected endpoint wording and exact guide bytes against the official Supported endpoints section.
- [ ] QA verifies the T24 whole-page expectations at the exact candidate and rechecks the affected audit entries. Keep earlier review evidence bound to its original bytes.
- [ ] Focused guide, URL inventory, and page inventory checks pass. Keep the two separate BUG-SUB-107 source URLs blocked pending their reader review.

## Related documentation

- DEV-STORY-066 owns the widget guide.
- TESTCASE-065 covers T24 source and reader evaluation. BUG-SUB-106 tracks the URL inventory.
- BUG-SUB-113 tracks the earlier token-mode clarification. BUG-SUB-107 tracks the separate widget manifest source URLs.
