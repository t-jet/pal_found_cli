Subject: Deterministic ZIP fixture fix and verification
Created: 2026-12-25T17:24:16
Updated: 2026-12-25T17:24:16
---
## Fix
- Isolated exact main a1ba9514 descendant 12d0b04c4bd92eb8df296e8f0d6e09e8fdee8770 changes only Version.upload fixture and REST073 test module. ZipInfo pins valid index.html entry time to 2020-01-01 00:00:00. Existing SDK request body, ZIP content, named-error, raw/async and denial checks remain.
- Regression patches two localtime values across a two-second DOS boundary, asserts identical ZIP bytes, fixed metadata and exact HTML content.
## Checks
- Controlled pre-fix reproduction: unequal ZIP bytes first differ at offset 10, identical HTML.
- Focused named-error/upload group: 864 passed, 1003 deselected, exit 0. Full REST073 module: 1867 passed, exit 0. Ruff two changed files: PASS. CRLF-aware diff-check: PASS. Existing dependency and pytest warnings remain.
## OWASP review
- Synthetic local fixture only. No new input parser, network path, credential, privilege or live upload. Existing denied-network fixture and typed error checks still run. Exact guide-example hash change needs independent source/register continuity review before release. Tech Lead and QA review pending; no publication claim.
