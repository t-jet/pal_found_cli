Subject: T38 candidate and self-review
Created: 2026-12-20T12:15:31
Updated: 2026-12-20T12:15:31
---
## Candidate
Skills parent 6bb3a884; frozen successor d15946 (guide commit 4292529). Created eferences/pipelines/python-libraries.md and 	ests/test_feature015_python_libraries.py; modified only eferences/pipelines.md nav. Guide SHA-256 A65C6F1D961E35136DF832EC4FB00372AFD748D70B55B2E562E3B6CB28458FB5. No deletions.

Source claims: official Discover/use and Share Python libraries pages support search/version/meta.yaml, backing access, tagged Conda publication, checks, Viewer and consumer reference. Deprecated shared channel excluded. No live Foundry effect claimed.

Verification: workspace .venv pytest tests/test_feature015_python_libraries.py tests/test_foundry_development_skill.py -q 7/7 PASS; git diff --cached --check PASS. OWASP self-review: documentation and local structural tests add no network call, credential handling, input execution or access-control bypass. No secrets. CODEREVIEW-088 independent source review requested. Parent docs PR #16 merged at f59e4f2; skills candidate retains exact 6bb ancestry.
