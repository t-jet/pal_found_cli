Subject: Integrated Branching guide audit reanchor plan
Created: 2026-12-12T17:04:37
Updated: 2026-12-12T17:04:37
---
## Exact input and observed drift
Reviewed BUG122 guide fix 875a4c02e329cc76e6165650d8ec262a10ee02e8 changes only branching/git.md, SHA-256 8f4dfd5b248374142461090df4f5987f90f287fb810bf7166491602070461da3, 72 lines. QA and Architect source reviews are BUG122 comments 20261212-165542 and 20261212-165742. I assembled a separate local candidate by applying reviewed Widget audit commit b974f746 on that guide commit; the guide file stayed byte-identical. Full reviewed-policy scan found 4,024 Markdown pages and 221 URL tokens. Exactly two existing Branching git.md URL rows moved from lines 66/67 to 71/72 with unchanged URL and context. New source-tree SHA-256 8245e561800eaed349b9d1dd768d50346bd391412f030cd5bcb9dec2fa49725b; scanner-tree SHA-256 3f1e5fdce42f8b37cca7ea0207536a1fbda0c674b735a1af30f3f54876b36903.

## Narrow fix
Reanchor only two Branching URL locations, the git.md page hash/length and its prior review history, two tree digests, candidate binding and derived whole-page review counts. Keep Widget row decisions from b974f746, all 221 URL identities, historical top-level inventory and pending independent acceptance. Prior git.md whole-page PASS belongs to old hash; current source/local meaning is scoped PASS, while T27 reader remains pending. I will run exact row replay, focused tests and independent QA/Tech Lead review before BUG106 scoped closure; no release freeze claim.
