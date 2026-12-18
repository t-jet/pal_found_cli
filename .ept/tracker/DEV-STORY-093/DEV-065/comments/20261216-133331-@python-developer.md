Subject: Schedule technical receipts superseded with HTTP denial
Created: 2026-12-16T13:33:31
Updated: 2026-12-16T13:33:31
---
## Corrected synthetic run
Prior 19fadd6 is preserved as an incomplete draft: it lacked an explicit public HTTP denial probe. Descendant bf33232 adds a bounded httpx denied-public-request control and reruns the pinned SDK fixture. Exit 0, stdout 1933 bytes, stderr empty; six DNS and socket denials each, one public HTTP denial, outbound HTTP 0. New per-ID receipts: F075-23 09a68311, F075-25 1a601d55, F075-27 b4579cf3. Exact packet, contract, source and role bindings retained; QA files untouched. Independent technical review must use bf33232. No formal or G7 credit.
