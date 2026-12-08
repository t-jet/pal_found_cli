Subject: 2026-12-05 developer root cause and scanner plan
Created: 2026-12-05T13:04:31
Updated: 2026-12-05T13:04:45
---
## Root cause and plan

BUG-SUB-105 corrected five changed guide rows but marked current_url_audit as a partial mix of 203 historical/reanchored URL tokens. Exact QA raw-token scanner replay on f009b708, 4024 tracked Markdown pages, finds 221 unfenced HTTP(S) occurrences: 203 current exact records and 18 new REST/widget/third-party tokens. The full current inventory was not rebuilt after those page changes.

Use QA-approved scanner policy in comment 20261205-130336: keep raw HTTP(S) tokens through whitespace or closing parenthesis/angle bracket, retain repeats, skip fenced code, and record exact path/line/stripped context. Preserve raw malformed illustrative tokens and punctuation. In isolated f009 descendant, rebuild 221 occurrence inventory; preserve 203 exact prior rows, add 18 pending QA rows with acceptance_blocking true, recompute derived counts and documented sorted path:SHA-256 tree digest. Keep historical top-level 255 inventory and prior tree digest. Run exact inventory and adverse controls. QA owns disposition of 18 new rows; no source/reader PASS.
