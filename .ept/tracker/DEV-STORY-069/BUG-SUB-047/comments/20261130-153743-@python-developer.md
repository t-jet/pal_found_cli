Subject: Reproduced renderer source-silence defect
Created: 2026-11-30T15:37:43
Updated: 2026-11-30T15:37:43
---
## Reproduction and root cause
- Exact a5a5d4b six v2 Admin contract pages have `## Purpose and parameter meaning` followed immediately by the next heading. QA reproduction log SHA-256 d0fe0ea61d5cfd6881e63b04ccf17c6dff0ef49781f524a67d6fe673e18b8191.
- `scripts/offline_rest_catalog.py::render` inserts only `doc_sections(node)` description into this section. The six frozen SDK method docstrings supply no purpose text, so the renderer creates empty reader sections. The adjacent domain-authored guides contain bounded capability guidance, but do not fill the core contract section.
- Six pages are bound by prior F071/F072 formal rows. Preserve those reports unchanged; any changed page SHA needs scoped independent domain review and supplemental acceptance evidence before historical count transfer.
