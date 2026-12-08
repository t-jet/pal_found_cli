Subject: Baseline 40 anchor failures and root cause
Created: 2026-11-30T16:42:39
Updated: 2026-11-30T16:42:39
---
## Baseline reproduction
- Frozen skills a5a5d4b with SDK 1.101.0. New focused C063-02 domain regression enumerates the 40 DEV-STORY-089 IDs from the authoring register and checks one unique method heading, fragment and existing contract link.
- Command: python -B -m pytest -p no:cacheprovider tests/test_offline_rest_089.py::test_owned_behavior_has_unique_operation_anchor_and_contract_link -q --tb=no. Exit 1: 40 failed, 0 passed. Every failure is missing operation heading; contract files and links already exist.
- Root cause: eight resource behavior pages express methods in tables or inline prose; tables have no per-row Markdown fragment. Fix will convert each row to a heading with the existing link and meaning, and add headings to two inline procedures.
- Parent Contains link LINK-02236 registered; TESTCASE-063 and TESTEXEC-063 RelatesTo links retained. No historical formal accepted operations for this domain.
