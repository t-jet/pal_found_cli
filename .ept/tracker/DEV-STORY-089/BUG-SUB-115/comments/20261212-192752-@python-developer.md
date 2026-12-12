Subject: 2026-12-12 historical hold runtime root cause
Created: 2026-12-12T19:27:52
Updated: 2026-12-12T19:27:52
---
## Root cause and scoped correction
Current supervisor blocks both fresh preflight and reader whenever cleanup_hold.json exists. QA disposed only incident-based operational hold in comment 20261212-191050-@qa-engineer; historical file SHA 0150f82e remains required evidence. Thus approved new preflight would still fail before launch. Existing exception paths also overwrite cleanup_hold.json, which would destroy that historical evidence.
Implement a versioned, independently QA-acknowledged historical disposition checked against exact original bytes and tracker receipt, plus nonce-named new failure holds. Reject missing or tampered disposition and every new failure hold. Preserve old file and old approvals; no worker execution in developer verification.
