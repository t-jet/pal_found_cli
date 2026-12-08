Subject: 2026-12-04 developer reproduction and plan
Created: 2026-12-04T18:45:21
Updated: 2026-12-04T18:45:21
---
## Reproduction and root cause

Remote skills main 0377ced and integration c82c4a4 carry integrations.md SHA-256 65854e4e747403cc56833fb6d80e5aee80ffd0d0f17c789166e0e272ac19bead. Reviewed BUG065 correction 4e6824c carries SHA-256 4b2e4f5c6ee5a4cfe25eaeef0b555c3fade1808617b1cf32dbf756818969d1bd and is outside main ancestry. Current page omits direct datasource branch restriction and dataset-backed recovery. Static Git comparison reproduces defect; no tenant call occurred. Official Pipeline Builder output guide states direct datasources cannot be used on branches.

## Fix plan

Create isolated worktree from exact current main. Apply only reviewed T30 restriction, supported dataset-backed path and bounded verification to current page. Rebind current T30 audit row while retaining old independent review as history and UNCERTAIN until fresh QA. Run focused branch/policy tests and hash checks, commit local candidate, then request independent Tech Lead review and fresh full twelve-case reader. Preserve all other files and QA artifacts.
