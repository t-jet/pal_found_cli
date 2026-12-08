Subject: Five-path renderer candidate and OWASP self-review
Created: 2026-12-05T15:42:27
Updated: 2026-12-05T15:42:27
---
## Scoped correction ready for independent review
- Commit f6353b684fdf0765bac3f006961fe27a5a9b8048 on exact a648a7b base; five paths only: renderer, catalog test, LogFile.content and ResourceRole.add/remove contracts. Resource.restore remains byte-identical to reviewed 55926d6, SHA-256 937bc251854f753f89657b04f30c97bfe1479f7c1e7bda7a1ac162e7a88e3b7d. Its SDK disagreement and NOT_TRASHED uncertainty remain explicit; QUESTION-234 design pending.
- Current contract SHA-256: LogFile.content 4f2114436c4824443ec8e02ec81d60d3e89f082db812fbf17e54e46cb04e1462; ResourceRole.add e2592cc5c78c0b41c09b25c369798a9cbc3257523a21e7e05d35b10b357d838b; ResourceRole.remove 0d23f0f10ce4265284e46dd986bf6ceea222f421a557517aa74af486e559a4fc. Each has same text as reviewed stage after CRLF normalization of one inserted line; raw generated A/B byte hashes match before that Windows diff-check normalization.
- Two clean seeded SDK 1.101.0 renders A/B: 425 operations, 3,251 symbols, all 5,451 tracked bytes equal. Unchanged-renderer baseline C differs from corrected A only at three scoped contracts. Register SHA-256 a6144d4f0808bbb7cc6581f8638f44c7460099204a4857585c235993c2073cfe identical across A/B/C. Full generated tree also has eight preexisting drift paths, excluded from this commit.
- Focused and adjacent pytest: 36 passed; Ruff, AST import and staged diff check passed. Existing requests and pytest-asyncio environment warnings unsuppressed. No live tenant calls.
- OWASP Top-10 self-review: static reviewed prose mapping only; no authentication, authorization, input parsing, network invocation, dependency, logging, secret, deserialization or command construction change. No new trust boundary. Final source reviewer, Tech Lead and QA verdicts remain pending; no formal QA PASS or register promotion claimed.
