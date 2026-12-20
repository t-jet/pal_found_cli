Subject: Scoped navigation correction
Created: 2026-12-20T12:31:04
Updated: 2026-12-20T12:31:04
---
## Root cause and correction
Integrated skills candidate 63903ca5 retained T38 navigation while merging T39/T41/T40 guide leaves. Shared nav owner had no final three-route update. Exact successor 46aa9b9 adds only three rows in .agents/skills/pal-found-dev/references/pipelines.md; nav SHA-256 6AB5B666BA2A5AC35F4BB8AC1F93CFBDFC841289275206BC643919EA298B49AA. All four guide targets physically exist. No guide or test blob changed.

## Verification
Workspace .venv pytest tests/test_feature015_python_libraries.py tests/test_feature015_advanced_workflows.py tests/test_virtual_tables_guide.py tests/test_foundry_development_skill.py -q: 19 passed. git diff --check PASS; one file, three inserted lines. No network or private QA score involved. Await independent Architect source/nav review and QA candidate rebind before closure.

OWASP self-review: Markdown links only, no executable code, credentials or access-control path changed.
