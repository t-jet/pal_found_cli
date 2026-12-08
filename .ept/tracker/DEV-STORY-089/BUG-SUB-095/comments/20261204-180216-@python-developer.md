Subject: 2026-12-04 v4 review correction root cause
Created: 2026-12-04T18:02:16
Updated: 2026-12-04T18:02:16
---
## Root cause and correction
Independent Tech Lead HOLD 20261204-180110 reproduced a colon citation `.md: ## Wrong H2: quote` accepted by v4. The colon branch treats all text after `.md:` as prose and never checks the explicit Markdown H2 marker. QUESTION-231 requires an explicit nonexistent H2 claim to fail. Version scorer v5 in an isolated `.ept/tmp` folder, parse explicit `##` labels for colon/comma/em-dash, verify each against one exact bound-page H2, and keep unlabeled prose pending. Add reviewer reproducer and adverse controls; rerun exact frozen v8. No frozen inputs or QA files change.
