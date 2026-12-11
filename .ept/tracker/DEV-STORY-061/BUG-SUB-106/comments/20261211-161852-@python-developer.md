Subject: 2026-12-11 stage1 full URL reanchor candidate
Created: 2026-12-11T16:18:52
Updated: 2026-12-11T16:18:52
---
## Root cause and fix
Stage1 merge 1323ed84 preserved all 221 reviewed raw URL rows and contexts but changed tracked Markdown tree bytes, leaving both tree digests bound to earlier a648a7b. In isolated descendant 400325f, I rescanned all 4,024 tracked Markdown pages across 20 skills with reviewed raw token and fence policy. Exact row identity, order, 221 count, disposition counts and skill counts match; no added or missing URL. Rebound source tree digest to 6640d6ae1ecd84ee3f2a92ec94d836f4977779cd64f41e41b179708f51a22c64 and scanner digest to 8ad27e4af88bdf4e13fbb93d985e17343a6b4bc75e5cd6fde7e61358ff34e7d1. Historical top-level fields unchanged. Audit SHA-256 8e03f2cd3a32d3b3dba5268eb64e9a98cf4c69693540c1857669b37878722d69; regression test SHA-256 2bccbf3c6638c75a904b665dd6d6537f43b001218274af6eaca70ab56a2a2ca8.

## Review boundary and verification
Two DevModeSettingsV2 rows at lines 81-82 cite BUG-SUB-107 QA 20261211-161331 and Architect 20261211-161315 scoped same-byte source review. Both remain unreviewed, acceptance-blocking and without a URL QA reviewer; fresh blind reader and URL disposition remain pending. Added regression protecting this boundary. Focused 22 tests PASS; Ruff PASS; git diff --check PASS. Public nonblocking URL test fails at line 81 as expected. OWASP self-review: JSON and test only; no runtime network, credentials, access-control or input-trust changes. Independent QA and Tech Lead readback required before resolution; no full URL or reader acceptance claimed.
