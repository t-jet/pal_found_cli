Subject: Fix plan and reproduction
Created: 2026-12-16T13:46:46
Updated: 2026-12-16T13:46:46
---
## Reproduction
At 4f82928, approved Schedule task case_ids is an ID-to-operation map and verifier rejects it. Adding private/rubric.json or private/expected.json to GroupMember public_file_set passes. Shared answer has no per-ID cited span. QA exact HOLD: BUG-SUB-129 20261216-134431, TESTEXEC-063 134440, DEV-065 134446.
## Fix plan
Preserve 4f82928. In descendant, accept list or map case IDs, require exact public file set with only declared synthetic fixtures, and bind each per-ID semantic receipt to a distinct original-answer excerpt naming its operation. Retain single-case path. Add controls for Schedule map, private paths, and copied sibling evidence. Replay original three packets, focused tests and REST guards; request independent TL/QA review. No formal credit.
