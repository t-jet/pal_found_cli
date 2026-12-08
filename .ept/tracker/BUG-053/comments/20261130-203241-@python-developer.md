Subject: Root cause, scoped fix, and developer verification
Created: 2026-11-30T20:32:41
Updated: 2026-11-30T20:32:41
---
## Root cause and fix
- Released parser required `select` for three object-set load operations. Pinned SDK 1.101.0 also requires it in method and request-model signatures; sending `selectV2` alone fails before HTTP. Official API and Architect QUESTION-221 allow exclusive selectV2.
- Commit `409eb895548e2c50a2b93fef682d0f358fa3878c` in isolated `pal_found_cli_tool/.ept/tmp/bug053_selectv2` adds one SDK1.101-only authenticated RequestInfo adapter for selectV2-only. Native SDK remains for select-only. Three exact paths and typed responses, optional field aliases, explicit beta preview, SDK annotation validation, empty/dual/missing/malformed rejection and pin-drift failure are implemented. No tenant call, dependency pin change, skill or QA-fixture edit, or remote push.
- Files: `_object_set_select_v2.py` SHA-256 C97A8D12DBA2757BEB195B6AB1A9AE6B5F57BA005AB2BB1BE578407354BD14BF; `pal_found_ontologies_cli.py` E56A2B33AA517397D94B44FF5405406D3D047BA1C2990B953052A29B4F486F98; `test_ontology_select_v2_wire.py` F9C0A398D11232E47616574B8FA974591E98309B64C8DACCCCBFB4F035F115AE; `test_pal_found_ontologies_cli.py` FB1B3585E46DA8EA6F064C4EBFF8DB80FD06F5CE4D49F25C87A1B614782A2A1F.
## Verification
- SDK 1.101.0 overlay: 94 Ontologies parser/wire/console tests PASS. MockTransport covers all three exact selectV2 and native paths, body without select, preview, zero transport on invalid selections, pin drift, and 401/403/429/500 propagation. Ruff PASS; mypy PASS on both source files; staged diff --check PASS; worktree clean.
- OWASP review: validation precedes transport; no URL construction from untrusted method names, credentials logged, hardcoded secrets, import-time network, access-control bypass, or new persistence. Existing CLI access guard runs before invocation; SDK transport handles auth and errors. Private SDK interface is confined and version checked.
- Independent Tech Lead review and QA frozen-oracle retest requested; ticket remains In Progress pending those verdicts. No live tenant acceptance claimed.
