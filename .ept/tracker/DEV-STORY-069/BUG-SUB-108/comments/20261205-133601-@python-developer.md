Subject: Scoped renderer correction and verification
Created: 2026-12-05T13:36:01
Updated: 2026-12-05T13:36:01
---
## Change
- Isolated commit 41fcceab9c6b132601c299e00c03db911aa021ac on cc1cb73 changes only scripts/offline_rest_catalog.py, tests/test_offline_rest_catalog.py, and generated DevModeSettingsV2/set_widget_set_manifest.md. Worktree clean; no push. File SHA-256 values: renderer f178bc46a11a5c239dbc21563f3a6702050725560979b22885e453477e6b72ef; test d5416384410e65b3865f1c0f0465b2988386cb8242d62f06f2aded62deaee3ca; contract 28f96f36a666bdd380f0d6313bfc6b6dd64782ff97698a7e52c2a7ed6e740428. Renderer now routes osdk-ts dev-manifest source context and both generated citations to the local DevModeSettingsV2 guide. Private Beta and manifest: typing.Any remain.
## Verification
- Pre-fix focused regression failed against wrong contract; after fix, focused test plus adjacent catalog restore test passed 2/2. Ruff passed, AST parsed both Python files, staged diff check passed. Existing environment emitted RequestsDependencyWarning and pytest-asyncio fixture-scope warning; no warning suppressed.
- Two independent seeded renders from SDK 1.101.0 source commit 168d51910570b6966afa2320333ab36f6a3f7ccf each returned 425 operations and 3251 symbols; all 4379 output files matched byte-for-byte. Generated widget contract matched committed contract after LF normalization. Baseline renderer versus corrected renderer generated-contract sets differ only in this widget contract; 425-operation register bytes match. Current hand-maintained Admin Marking.parse_classifications contract differs from both baseline and corrected renders, so that unrelated preexisting drift is outside this three-file correction.
## Security and limits
- OWASP Top-10 self-review: change substitutes a fixed, internal Markdown link from a controlled source-context mapping. It adds no input parser, network request, credential, privilege check, executable output, or dependency. Existing missing-local-target check remains. No tenant call. BUG-SUB-107 guide source and BUG-SUB-106 audit reanchor still need current-candidate integration and independent QA and Tech Lead review before closure.
