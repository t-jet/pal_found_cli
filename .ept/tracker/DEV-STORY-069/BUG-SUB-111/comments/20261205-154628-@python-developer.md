Subject: QA feedback: restore uncertainty guard retained
Created: 2026-12-05T15:46:28
Updated: 2026-12-05T15:46:28
---
## QA feedback: restore uncertainty guard retained
QA held 8dbeb2c because its test stopped checking current Source disagreement limits. Test-only descendant 6f1cf241058c2b41c0c6df6376a557eccf931c9c restores assertions for Live server policy is unverified and no active-resource no-op within that section. Renderer and all four contract bytes unchanged. The earlier subset/fallback correction remains. Targeted and adjacent pytest: 36 passed; Ruff and diff check passed. Requested independent QA and Tech Lead rereview; Q234 revised design may later require reviewed wording/test update.
