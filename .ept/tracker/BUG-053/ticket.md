---
id: BUG-053
type: bug
title: Ontology object-set selectV2-only path rejected by released CLI and SDK
status: Closed
affected_version: pal_found_cli_tool-ef3c6cc_sdk-1.101.0
created: 2026-11-30
updated: 2026-11-30
priority: High
resolution: Done
assignee: python-developer
reporter: qa-engineer
component: ontologies
---

# BUG-053: Ontology object-set selectV2-only path rejected by released CLI and SDK

## Description

# Defect
Released Ontology object-set CLI cannot submit a selectV2-only request for load, load-multiple-object-types, or load-objects-or-interfaces. Frozen SDK 1.101.0 method/model signatures require select, while SDK docstrings and current official API snapshots say only select or selectV2 should be populated. FEATURE-015 local inputs guide follows API exclusivity; operation guide lists select required.

## Reproduce
Windows offline, CLI HEAD ef3c6cc, source SHA-256 12e887a044607b5426a07df4afe8789c666ec7ae32a3312b3797e50a6dc1998e, SDK foundry-platform-sdk 1.101.0. Run `.venv/Scripts/python.exe -B .ept/tmp/qa065_semantic_partitions/repro_select_v2.py`. Script exits 0 after confirming all three commands reject `--select-v2` without `--select` with `CLIInputError Invalid command input`. Adding `--select []` parses only; no tenant call validates it.

## Expected
A supported route permits selectV2 alone for each method, produces approved wire body without populated select, retains selection semantics and rejects dual populated selection. Exact route requires Architect decision because pinned SDK signature conflicts with API.

## Actual
Installed CLI and SDK require select, blocking documented selectV2-only path before transport. No live API result or workaround is claimed.

## Evidence and scope
TESTCASE-065 comments 20261130-194249-@qa-engineer and 20261130-195415-@tech-lead. Official API snapshot SHA-256 values: 72a1b1d8ba2c318e97f76ad1a287b4aa4120ad1a82bc857efdef4f16aa8f835a, 6b41c3df2060be3f73b5230a41d6d80b6ab6940ac9f340cb8f60e5a6d1c5bd4e, 914e94b403bae40da20957c8c5dfd79f6bc45c8117e480587dd9a7737ebf03e4. FEATURE-012 CLI semantics and FEATURE-015 DEV-STORY-064 Ontology guidance depend on supported route. TESTEXEC-066 remains separate blocked isolated-reader QA.

## Acceptance
Architect selects supported SDK/transport route and exact wire contract. Developer adds mocked-transport positive and dual-selection negative controls for all three methods. QA retests parser, request body, exit/error behavior and local guidance on reviewed candidate. No tenant call or pin change is authorized by this ticket.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
