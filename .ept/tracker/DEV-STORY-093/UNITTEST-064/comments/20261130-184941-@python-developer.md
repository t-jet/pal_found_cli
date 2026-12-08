Subject: Literal model closure negative regression
Created: 2026-11-30T18:49:41
Updated: 2026-11-30T18:49:41
---
## New regression
- Commit e19bd47585da18b532873709d6099d5475d83a29 adds test_literal_value_matching_model_name_is_not_a_dependency in tests/test_offline_rest_acceptance_guards.py. Baseline b9beea7 failed this exact case because Literal string value pulled unrelated model into closure. Corrected walker passes; existing compound forward-union test still checks true edges.
- Pinned SDK 1.101.0: 58 focused acceptance/guard tests passed, 1 known pending formal candidate test deselected. Ruff, py_compile and diff check passed. No real external connection.
- UNITTEST-064 remains In Progress because full candidate formal QA and remaining ticket scenarios are not complete.
