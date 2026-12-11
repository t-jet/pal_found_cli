Subject: 2026-12-11 exact candidate reconciliation
Created: 2026-12-11T16:08:43
Updated: 2026-12-11T16:08:43
---
## Developer readback
- Existing fix already complete at guide-only commit 270358f, carried byte-identically into integrated candidate a648a7b. Guide SHA-256 9ac543bc0a6e2f3bd8e6f39b211cae34c4088fd9115bae6178b9cb8a5951b539; 85 lines. Architect 20261205-132442, QA 132403 and Tech Lead 134251 scoped reviews cover local wording and renderer navigation. No new guide edit made.
- Exact merged skills main f61b9f5 still contains older 46-line guide with nested fields delegated to two GitHub URLs. The a648a7b fix remains local and needs final candidate integration.
- Replayed python -B -m pytest tests/test_offline_rest_091.py -q --maxfail=1 at clean a648a7b using .venv plus pinned SDK 1.101.0 PYTHONPATH overlay: 930 passed, exit 0. Unpinned .venv run failed 97 SDK-version-dependent tests; pinned rerun resolves that environment mismatch.
- Ticket body now has concrete acceptance criteria and references instead of generated TODO placeholders. Formal source method and new blind offline reader retest are still pending. BUG-SUB-106 must classify both URL rows at final candidate bytes. Keep BUG-SUB-107 In Progress.
