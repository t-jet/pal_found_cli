Subject: 2026-12-04 domain candidate verification and QA handoff
Created: 2026-12-04T15:20:08
Updated: 2026-12-04T15:20:08
---
## Developer verification
- Candidate: local si10 55926d6c752c3b69b7481946ca518991347f6028. Contract SHA-256 28f96f36a666bdd380f0d6313bfc6b6dd64782ff97698a7e52c2a7ed6e740428; byte-identical to reviewed BUG-SUB-059 contract at 7922def.
- Domain091 guide SHA-256 ea38b9e4dcdefbd4245cc907579e99c4da246370645d25fe8de397f4a9d3c46; example SHA-256 20b5711b15b115eb9f1e8609760bf113bbe648f03ca55122e1b0cc32738018d4. Guide states Private Beta preview, 	yping.Any validation, manifestVersion, devSettings.baseHref, widget entries and optional inputSpec, plus permission and verification limits. Example supplies these fields and checks request route/body. Published widget lifecycle remains separate.
- Root cause was generated contract attribution to published-widget lifecycle. Core BUG-SUB-059 corrected renderer and contract; no Domain091 file edit needed for this defect. python -m pytest -q tests/test_offline_rest_catalog.py::test_widget_manifest_source_points_to_dev_mode_guide at si10: 1 passed. Environment emitted existing requests/pytest-asyncio warnings. No tenant call.
- Independent QA: follow corrected contract link, inspect exact guide and example semantics, bind current hashes and reviewer decision. Historical TESTEXEC-084 predates corrected contract. Keep BUG-SUB-057 open until this retest and review; no new implementation commit claimed. DEV-STORY-091 currently Deployment while this BUG-SUB Blocks it. Valid Deployment transition is Blocked; responsible story owner should record prior Deployment and restore after defect closure.
