Subject: Committed guide guard and exact checks
Created: 2026-12-20T13:56:14
Updated: 2026-12-20T13:56:14
---
## Frozen result
- Candidate e9a57e86 adds public tests/test_functions_tsv1_unit_guide.py (40 lines), sourced from guide commit 66df877. Two scoped tests pass. Existing leaf-length, distribution-prose and forbidden-example guards pass: 5/5 focused. Ruff check passes.
- Prepared Jest 29.7.0/TypeScript 5.9.3/ts-jest 29.4.5/@types/jest 29.5.14 runs exact guide source/test with inert Foundry decorator stub: tsc --noEmit pass, Jest pass, altered expected result fail, missing executable detected, restored pass. No external connection during tests. Documentation behavior coverage: example/source, template location, Test/Checks distinction, missing runtime, negative assertion. No Python production line-coverage percentage applies to Markdown.
- Temporary runtime and private scoring stay outside Git. Central audit SHA/URL metadata still needs shared integrator; scoped test result is complete. Time spent 1.0h.
