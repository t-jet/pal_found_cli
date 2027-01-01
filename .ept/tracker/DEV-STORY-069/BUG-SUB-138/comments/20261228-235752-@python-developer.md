Subject: Qualified alias successor and review handoff
Created: 2026-12-28T23:57:52
Updated: 2026-12-28T23:57:52
---
## Review correction
Tech Lead HOLD 20261228-235528 and QA HOLD 235617 found list[models.Missing] silently dropped when models aliases the model module. Successor c9551145b874e1f612a623b8b172e3246f8a85a0 adds a strict named diagnostic for unresolved capitalized targets through a known model-module alias. Qualified Known remains a positive edge; an external core.RID alias remains permitted. Literal subtree stays excluded. Earlier four C063-05 controls remain unchanged.

## Exact checks
- Focused catalog/restore/guard suite: 27 PASS, exit 0. New focused references tests: 9 PASS, exit 0. Ruff and CRLF-aware diff check pass.
- SDK1.101.0 corpus remains 4,300 discovered symbols/7,545 edges with digest 7275b1fa23d2c047721ef75ea08a921023d73f98363ac2e67878f8915a8a4555; 425 operations/4,037 seeds digest 4bfabb6027fc9da14f8750d45ba603ca971b1b454c23c001a4b511ccdf9be06e. These match 2db baseline. Historical ledgers untouched.
- Clean isolated worktree .ept/tmp/bug138_catalog_fix. Source SHA-256 cd29bfe76a5e1404f8e53d38ee8b0dd7ed734086fd0bd3b8fea a6b9b050e3cb6; test SHA-256 c1785a340fe84f9d3bd2f14b1343954b3861065ad7798f0ebc2c63e3693ec3d2.

## Limits
Independent exact-SHA Tech Lead and QA rereview pending; no TESTEXEC-063 formal credit. No network, credential, access-control or persistence change. Measured time unavailable; BUG-SUB remains In Progress.
