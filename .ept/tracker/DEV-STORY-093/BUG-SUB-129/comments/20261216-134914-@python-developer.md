Subject: Descendant fix and regression evidence
Created: 2026-12-16T13:49:14
Updated: 2026-12-16T13:49:14
---
## Root cause
4f82928 assumed list-shaped case_ids, treated public_file_set as a required subset, and accepted any nonempty shared answer. Approved Schedule uses an ID-to-operation map and candidate_revision; extra private paths and sibling PASS text were not rejected.
## Fix
Descendant 43e73c changes only 	ests/fixtures/offline/rest-acceptance/formal_domains.py and 	ests/test_feature015_multi_packet.py. Verified both files exist. Accepts approved list/map task shapes, enforces exact public paths including declared synthetic fixtures, and requires each per-ID semantic receipt to cite a unique original-answer excerpt naming its contract method. Preserves 4f82928 and legacy singular path.
## Checks and hold
Original GroupMember, MarkingMember, Schedule packet shape replay PASS: 4,376 candidate files each; 4,378/4,379/4,379 public paths. Thirteen focused controls PASS, 114 REST guards PASS, Ruff PASS, diff check PASS. OWASP review: no network or import side effect; input manifests fail closed on private or extra paths. Independent TL code review and QA negative replay still required. No formal/G7 credit.
