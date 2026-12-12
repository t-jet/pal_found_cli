Subject: Root cause and scoped fix plan
Created: 2026-12-12T23:06:13
Updated: 2026-12-12T23:06:13
---
## Root cause and plan

At candidate 26489cd6, Attachment guide calls decoded response sizeBytes a string. AttachmentV2.size_bytes uses SizeBytes alias of Long, whose Python value is integer and whose JSON serialization is string. QA guarded frozen-reader diagnostic exited 1 on string comparison, report SHA-256 b227f4497e61a064049bff5c8f250f9c48a7f8a01dd56638b7b0ee055953352f.

Fix only this guide paragraph in an isolated worktree from exact 26489cd6. Rehash four Attachment behavior pointers in current authoring register. Preserve frozen reader, historical reports, contracts, linked model pages, examples and unrelated Build/Widget rows. Run focused content/register checks, then request independent technical review and QA readback. Historical failed attempt remains failed.
