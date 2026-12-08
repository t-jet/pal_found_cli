---
id: QUESTION-221
type: question
title: Choose supported selectV2-only Ontology SDK and transport route
status: Closed
addressed_to: architect
created: 2026-11-30
updated: 2026-11-30
priority: High
assignee: architect
reporter: qa-engineer
time_spent_hours: 0.5
---

# QUESTION-221: Choose supported selectV2-only Ontology SDK and transport route

## Description

## Question
For BUG-053, what supported SDK or transport route can submit selectV2 alone for ontology_object_set.load, load_multiple_object_types and load_objects_or_interfaces while retaining approved wire shape and mutual exclusivity with select? Frozen SDK 1.101.0 method/model signatures require select, but its docstrings and current official API snapshots treat select and selectV2 as alternative optional selections. Should the CLI use a reviewed SDK compatibility adapter, an approved direct transport route, or another source-backed path? Specify exact request body, validation, errors, version/stability limits and owner. Do not assume `--select []` is server-safe or change pinned SDK without approval.

## Research done
Read indexed BA-DES-015 and SA-DES-014 topic/verification references, BUG-053, closed BUG-023/FEATURE-012, DEV-STORY-064, TESTCASE-065 comments 20261130-194249 and 20261130-195415, and TESTEXEC-066. Offline parser probe at CLI ef3c6cc rejects selectV2-only for all three methods before transport; SDK1.101 also requires select. API snapshot SHA-256 72a1b1d8ba2c318e97f76ad1a287b4aa4120ad1a82bc857efdef4f16aa8f835a, 6b41c3df2060be3f73b5230a41d6d80b6ab6940ac9f340cb8f60e5a6d1c5bd4e, 914e94b403bae40da20957c8c5dfd79f6bc45c8117e480587dd9a7737ebf03e4. Tracker searches found no duplicate question or bug on this exact conflict. No tenant request made.

## Requested decision and acceptance
Name approved route and accountable developer; define mocked-transport positive checks for selectV2-only across all three methods, absence of populated select, dual-selection rejection, and guide wording. If no route is supportable, state escalation owner and documentation/acceptance boundary. Existing TESTEXEC-066 isolation decision remains separate.

## Parent status
BUG-053 prior status Open. This question blocks implementation until Architect decision.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
