Subject: Reproduce missing anchors and plan scoped fix
Created: 2026-11-30T16:41:07
Updated: 2026-11-30T16:41:07
---
## Reproduction and fix plan
- Frozen skills revision a5a5d4b, SDK 1.101.0. All 40 owned operations have exact contract links in eight behavior pages. None has an operation-specific heading; page tables or prose contain method names only.
- Root cause: domain behavior pages group method prose in tables or inline paragraphs. Markdown has no unique fragment for those operation rows.
- Add a focused regression against the frozen 40-ID register subset. Prove baseline failure, then convert each table row or inline call to a Resource.method heading with its original contract, fixture, and guidance. Keep source meaning and page length.
- Rerun 40-anchor test, local links, REST089 suite, Ruff and diff check. Record before/after page hashes. No historical formal accepted operation in this partition, but QA source review and pending reader evidence need current hashes.
- OWASP scope: Markdown and offline tests only. Do not add secrets, external network calls, executable shell setup, or permission claims.
