Subject: Root cause
Created: 2026-12-04T16:50:54
Updated: 2026-12-04T16:50:54
---
## Root cause

source_evidence_paths matches only .md: at string start. An allowed free-text citation using .md, Heading: falls through with no error. alidate_dimension then iterates zero paths and returns PENDING_REVIEW after checking the answer's local heading on the case page. Thus a wrong cited page never reaches page identity or manifest hash validation. The parser must recognize the comma delimiter and reject any evidence lacking a valid bound Markdown page citation.
