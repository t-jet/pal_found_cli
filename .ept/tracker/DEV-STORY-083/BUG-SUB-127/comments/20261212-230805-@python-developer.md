Subject: Scoped correction ready for independent review
Created: 2026-12-12T23:08:05
Updated: 2026-12-12T23:08:05
---
## Developer correction

Commit 5fa98c0554eeb980be76fa9d5598212b78c4ea66, parent 26489cd6f4ada4e4cdb2c7b8d64684b1bf250112. Two files changed: Attachment guide prose distinguishes JSON sizeBytes string from decoded Python integer, and exactly four current Attachment behavior_sha256 pointers now equal 72434810219293d18ff8d4d1561de9b473e9234c64bd802cc85d3e20d50078c0. Linked AttachmentV2, SizeBytes and Long source pages show the type and JSON serializer. Contracts, examples, historical manifests and frozen reader bytes unchanged.

Verification: D:/app/Python/python.exe -B -m pytest tests/test_offline_rest_083.py -q: 941 passed, exit 0. Focused JSON/guide check: exact four IDs and hashes PASS, exit 0. CRLF-aware git diff --check PASS; changed paths exactly two. Default python lacked httpx and collection failed; prepared D:/app/Python had required dependencies. Existing requests and pytest-asyncio warnings arose in prepared runtime; no warning suppression.

OWASP Top 10 self-review: prose and digest-only metadata changed. No executable code, credentials, network paths or access controls added; no security-sensitive behavior altered. Independent technical review and QA readback remain pending. Historical reader diagnostic remains failed and provides no formal credit.
