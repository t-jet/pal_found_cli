Subject: Skills-main maintainer metadata reconciliation candidate
Created: 2026-12-20T15:28:11
Updated: 2026-12-20T15:28:11
---
## Scope and evidence
- Main-based merge worktree .ept/tmp/smr; author ledger staged blob 6aaf96af9b9e454c5076408987042cb7abb614be, audit staged blob 74aa213f0faf15cfccfaae2a26b87a4e2f7c2d09. No publication.
- Author ledger updates reviewed T03/T04/T05/T06/T15/T31/T33 rows; each SHA matches merged guide bytes. Other rows and main history unchanged.
- Audit retains main accepted rows; 12 changed/new page rows match reviewed release guide SHA. Inventory 196 pages: 153 PASS, 43 UNCERTAIN. Current URL contexts 221; source tree SHA 60dc81e51aa468428362301337152ddf127479186c2ab33c4455532106c934c3. Unrelated verdicts not promoted.
- Focused 	est_offline_skill_gate.py: 10 PASS. 	est_development_author_evidence.py plus 	est_offline_topic_acceptance.py: 9 PASS. Staged metadata diff-check PASS. Architect/QA independent review and full pinned CI remain.
