Subject: Grouped-page fixture prerequisite
Created: 2026-12-11T19:07:02
Updated: 2026-12-11T19:07:02
---
## SDK behavior and fixture handoff (2026-12-11)
Pinned SDK 1.101.0 ResourceIterator builds PageIterator, which fetches page one during list construction. Each item iteration may fetch the next page through the same iterator. Frozen OP12 and OP18 fixtures instead invoke list separately for page-token null, qa-p2 and qa-p3. Materializing first returned iterator would consume the next two queued HTTP responses before the second callback, breaking the frozen one-response-per-invocation assertions. OP18 adds a distinct synthetic 403 invocation after those pages.
A safe successor needs QA-owned grouped-page fixture: one list invocation with three ordered response frames and bounded page/item counts, plus the separate OP18 error invocation. It must pin expected request path/body/status/closure for each wire call and expected normalized page token/item content. Keep frozen V19 task and observation bytes. Host implementation remains pending this exact fixture contract and independent review; no code or reader dispatch claimed here. Parent manager will route QA ownership.
