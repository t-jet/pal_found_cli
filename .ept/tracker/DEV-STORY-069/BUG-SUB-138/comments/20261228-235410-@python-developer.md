Subject: Compound reference fix and verification
Created: 2026-12-28T23:54:10
Updated: 2026-12-28T23:54:10
---
## Root cause and fix
Exact 2db extractor walked every AST Name, silently ignored unresolved forward targets, and traversed Literal values as model edges. Isolated commit 80e8ab0485cdf2050fde6a8a801eb7ad660a8287 changes only scripts/offline_rest_catalog.py and tests/test_offline_rest_catalog_references.py. Type-position walk skips Literal arguments; annotation and direct expression positions report unresolved model-like names. Ordinary prose strings do not raise diagnostics.

## Verification
- Seven focused new controls pass, including four C063-05 cases, nested quoted forward references, missing annotation target, and non-model string. Focused catalog/acceptance suite: 25 passed, exit 0. Ruff and CRLF-aware diff check pass.
- SDK 1.101.0 corpus: 4,300 discovered symbols, 7,545 edges and SHA-256 7275b1fa23d2c047721ef75ea08a921023d73f98363ac2e67878f8915a8a4555 match exact 2db baseline. All 425 operation seeds, 4,037 edges, SHA-256 4bfabb6027fc9da14f8750d45ba603ca971b1b454c23c001a4b511ccdf9be06e also match. Historical accepted ledgers unchanged.
- Source SHA-256 0da1973d3569b17e6eac348e82b2247dd96f6efe94d228d24d4fc0d6632848b2; new test SHA-256 d4ff6a671eabb391946bd37940ddd64c8d40228369a196201d70530df8e76e3e. Worktree .ept/tmp/bug138_catalog_fix clean.

## Security and limits
OWASP review: no network, credential, access-control or persistence change; parser uses AST, not code execution. No new sensitive logging. Imported external names remain permitted. Independent Tech Lead review and QA exact-case retest pending. Existing pytest runtime emitted requests and pytest-asyncio dependency warnings; none suppressed. Measured subtask time unavailable, so Resolved transition held.
