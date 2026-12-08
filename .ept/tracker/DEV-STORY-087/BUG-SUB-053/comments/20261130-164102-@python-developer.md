Subject: Root cause: procedure and table without operation headings
Created: 2026-11-30T16:41:02
Updated: 2026-11-30T16:41:02
---
## Root cause
- Session behavior page puts create/get/list in a procedure and operation table without per-method headings. ModelStudioConfigVersion page explains get in its title and workaround section, but likewise lacks a get heading. The C063-02 revision 3 route check therefore cannot produce a unique behavior fragment for four exact IDs.
- Contract pages and links are present; no SDK route or example change is needed. Fix will add operation sections within the existing domain-owned pages, preserving established semantics and the historical F087 formal reports.
