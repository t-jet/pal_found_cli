Subject: 2026-12-05 developer root cause and fix plan
Created: 2026-12-05T12:48:57
Updated: 2026-12-05T12:48:57
---
## Root cause and plan

Local Branching port f2c9964 changed five guide blobs without updating hand-maintained audit rows. All five current rows still claim accepted/PASS for historical hashes; 14 URL line positions are stale and one new optional URL is absent. QA exact reproduction is comment 20261205-124817.

In an isolated descendant of f2c9964, rebind only five current page rows to exact hashes and line counts, move old PASS evidence into review_history, set current verdict UNCERTAIN, reanchor 15 URL contexts and derived counts, and bind current tree hash to exact tracked Markdown bytes. Preserve unrelated rows and historical top-level inventory. Run exact row, URL, count and negative checks; request independent review. Source and reader acceptance stay pending.
