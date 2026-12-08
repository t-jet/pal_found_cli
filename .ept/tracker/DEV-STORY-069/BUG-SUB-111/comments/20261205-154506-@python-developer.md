Subject: Tech Lead feedback: test coupling corrected
Created: 2026-12-05T15:45:06
Updated: 2026-12-05T15:45:06
---
## Tech Lead review feedback addressed
Tech Lead identified test coupling in f6353b6: exact note-key equality would reject BUG-SUB-112's 14 additional notes. Descendant 8dbeb2cdf20963ef5597a8af093fc37fe9357b6a changes only renderer helper and focused test. Guard now requires three scoped keys as subset, checks fallback for blank SDK purpose and precedence of nonblank source purpose, and keeps Resource.restore contradiction in its own section without asserting a final NOT_TRASHED outcome. Three contract bytes and Resource.restore remain unchanged. Pytest 36 passed; Ruff and staged diff check passed. Independent TL and QA rereview requested before Resolved.
