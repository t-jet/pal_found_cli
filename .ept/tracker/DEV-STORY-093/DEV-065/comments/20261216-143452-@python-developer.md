Subject: GroupMember per-ID rows staged; formal verifier mismatch
Created: 2026-12-16T14:34:52
Updated: 2026-12-16T14:34:52
---
## Candidate and focused result

Commit 01eef3d (parent reviewer approval 73f263c) adds only maintainer/evidence/rest-contract-supplements/groupmember-a7/row_F071-09.json SHA-256 a4c74d9553acc2596e34cdd9fab8f5bcb23cbcfbffdcdedcefd290907672e2af and ow_F071-11.json SHA-256 70d3654799d6e1426eb41992cfe9b85b071b1c4e87631df006b744543770d656. Approval artifacts are reviewer-owned. Original public packet and answer bytes remain unchanged.

Focused erify_v2_supplements exits 1 at ormal_domains.py:690: identity is operation ID 2.admin.GroupMember.add, while approved task case_ids are F071-09/F071-11; identity in approved cannot hold. Existing BUG-SUB-129 controls did not cover this caller mapping. Route narrow verifier correction and independent regression. No formal or G7 credit.
