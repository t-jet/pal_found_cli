Subject: Exact 14-error reproduction and narrow config plan
Created: 2026-12-05T11:01:54
Updated: 2026-12-05T11:01:54
---
## Reproduction and fix plan

- At exact clean worktree `bb6bbf5d546d7fe6093e5c3e7f48573f931b94cc`, `python -m ruff check tests` exits 1 with 14 F821: five in frozen P04 `reader_p04.py`, nine in frozen V5 `reader.py`. CI run `47501418894` and job `145616079638` show same failure. QA job log SHA-256 `077193d5f2f1848451649fcfad68267f15b9172f430ca95ee18d217408af94c1`.
- Root cause: Ruff treats archived synthetic reader outputs, which receive host names at execution, as standalone source files. Config selects E and F with only E501 ignored.
- Plan: add `F821` per-file ignores for only those two exact archived reader-output paths in `pyproject.toml`; leave both archive files and manifest byte-identical. Verify `ruff check tests` passes, unrelated F821 still fails through a stdin filename probe, archive blob hashes match `bb6bbf5`, focused tests pass, then commit scoped config and request Tech Lead plus QA review. No push or merge from this ticket.
